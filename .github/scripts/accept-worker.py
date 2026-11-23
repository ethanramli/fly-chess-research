"""Lint worker cards, check committed results, or audit their integration."""
import argparse
from collections import Counter
import hashlib
import json
import posixpath
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys

from overnight_git import Tree, counts, decode, git, paths, since_restart

LEDGER = Path("documentation/handoffs/fix-inputs-and-docs-ledger-2026-11-23.md")
JOBS = {"find", "link fix", "test", "measure"}
FROZEN = ("archive/", "research/reports/", "runs/", "python actions/")
HASH = re.compile(r"\b[a-fA-F0-9]{40}(?:[a-fA-F0-9]{24})?\b")
FACT = re.compile(
    r"""(?:\x60[^\x60]+\x60|"[^"]+"|“[^”]+”|‘[^’]+’|'[^'\n]+'|\]\([^)]+\)|\]\[[^\]]+\]|\b[\w.-]+\.(?:mjs|cjs|js|ts|jsonl?|py|md|txt|log|yaml|yml|csv|tsv)\b|"""
    r"""(?:https?://|(?:[.\w%-]+/)+)[^\s),;\x60]+|\b[0-9a-fA-F]{7,64}\b|"""
    r"""(?<![\w.])[-+]?(?:\d+(?:[.,]\d+)*|\.\d+)(?:%|\b))"""
)
RECEIPT = "Worker gate receipt "


def strings(value):
    if isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        yield from value
        for item in value.values():
            yield from strings(item)
    elif isinstance(value, list):
        for item in value:
            yield from strings(item)


def pinned(tree, affected):
    candidates = []
    for name in tree.entries:
        basename = PurePosixPath(name).name.lower()
        if basename.endswith(".json") and (
            "manifest" in basename or "registration" in basename
            or basename.endswith("-step.json") or name.startswith("python actions/")
        ):
            candidates.append(name)
    immutable = set()
    hashes = set()
    for name, data in tree.read(candidates).items():
        if not HASH.search(decode(data)):
            continue
        hashes.update(match.lower() for match in HASH.findall(decode(data)))
        record = json.loads(data)
        aliases = record.get("paths", {}) if isinstance(record, dict) else {}
        directory = PurePosixPath(name).parent
        for value in strings(record):
            if not re.search(r"[./\\{}]", value) or "\n" in value:
                continue
            if isinstance(aliases, dict) and value.startswith("{") and value.endswith("}"):
                value = aliases.get(value[1:-1], value)
            if not isinstance(value, str):
                continue
            value = value.replace("\\", "/").removeprefix("./")
            for path in (posixpath.normpath(value), posixpath.normpath((directory / value).as_posix())):
                if path in tree.entries:
                    immutable.add(path)
    for name, data in tree.read(set(affected) & tree.entries.keys()).items():
        if tree.entries[name][2] in hashes or hashlib.sha256(data).hexdigest() in hashes:
            immutable.add(name)
    return immutable


def protected(name, tree, immutable):
    folded = name.casefold()
    return (
        folded == "agents.md" or folded.startswith(FROZEN)
        or folded in {LEDGER.as_posix(), ".github/scripts/accept-worker.py", ".github/scripts/overnight_git.py"}
        or (folded.startswith(".codebase/src/") and name in tree.entries)
        or name in immutable
    )


def valid_path(name):
    return (
        isinstance(name, str) and bool(name)
        and "\\" not in name and ":" not in name and "\0" not in name
        and all(part not in ("", ".", "..") for part in name.split("/"))
        and not any(char in name for char in "*?[]")
    )


def lint(card, tree, immutable):
    if not isinstance(card, dict):
        return ["card must be a JSON object"]
    errors = []
    if not isinstance(card.get("id"), str) or not re.fullmatch(r"[a-z0-9][a-z0-9-]*", card["id"]):
        errors.append("invalid card id")
    if card.get("job") not in sorted(JOBS):
        errors.append("job is outside the allowed list")
    if card.get("preserve") not in ("unchanged-move", "facts-kept", "none"):
        errors.append("invalid preserve rule")
    for field in ("purpose", "instruction"):
        if not isinstance(card.get(field), str) or not card[field].strip():
            errors.append(f"missing {field}")
    limit = card.get("max_changed_lines")
    if type(limit) is not int or not 0 <= limit <= 150:
        errors.append("line cap must be an integer from 0 to 150")
    allowed = card.get("allowed_paths")
    if not isinstance(allowed, list) or not all(valid_path(path) for path in allowed):
        errors.append("allowed_paths must list exact repository paths")
    else:
        if len({path.casefold() for path in allowed}) != len(allowed):
            errors.append("duplicate allowed path")
        for path in allowed:
            if protected(path, tree, immutable):
                errors.append(f"protected path in card: {path}")
        if card.get("job") in ("find", "measure") and allowed:
            errors.append("read-only jobs cannot claim write paths")
    checks = card.get("checks")
    if not isinstance(checks, list) or not all(
        isinstance(argv, list) and argv and all(isinstance(arg, str) and arg for arg in argv)
        for argv in checks
    ):
        errors.append("checks must be a list of nonempty argument arrays")
    return errors


def diff_lines(base, commit):
    data = decode(git("diff", "--no-ext-diff", "--no-renames", "--no-textconv",
                      "--unified=0", base, commit, "--"))
    added, removed = [], []
    hunk = False
    for line in data.split("\n"):
        if line.startswith("diff --git "):
            hunk = False
        elif line.startswith("@@ "):
            hunk = True
        elif hunk and line.startswith("+"):
            added.append(line[1:])
        elif hunk and line.startswith("-"):
            removed.append(line[1:])
    return added, removed


def missing_facts(removed, added, tree):
    def facts(lines):
        tokens = Counter(match.group() for line in lines for match in FACT.finditer(line))
        spaced_paths = [path for path in tree.entries if " " in path]
        for line in lines:
            for path in spaced_paths:
                if path in line:
                    tokens[path] += line.count(path)
        return tokens
    return list((facts(removed) - facts(added)).elements())


def quote_errors(tree, report):
    if not isinstance(report, list):
        return ["find result must be a JSON array"]
    errors = []
    names = {item.get("path") for item in report if isinstance(item, dict) and valid_path(item.get("path"))}
    sources = tree.read(names & tree.entries.keys())
    for item in report:
        if not isinstance(item, dict):
            errors.append("invalid finding")
            continue
        name, number, quote = (item.get(key) for key in ("path", "line", "quote"))
        if not valid_path(name) or type(number) is not int or not isinstance(quote, str) or not quote:
            errors.append("finding needs path, positive line and exact quote")
            continue
        lines = decode(sources.get(name, b"")).splitlines()
        if not 1 <= number <= len(lines) or quote not in lines[number - 1]:
            errors.append(f"quote absent at {name}:{number}: {quote}")
    return errors


def complete_receipt(record):
    spec = record.get("spec", {})
    if not isinstance(spec, dict) or spec.get("id") != record.get("card"):
        return False
    required = ["card linter", "allowed paths", "protected paths", "commit provenance",
                "text-only diff", "line cap"]
    preserve = {"unchanged-move": "unchanged move", "facts-kept": "facts kept"}
    if spec.get("preserve") in preserve:
        required.append(preserve[spec["preserve"]])
    jobs = {"find": "exact quotes", "measure": "measure receipt"}
    if spec.get("job") in jobs:
        required.append(jobs[spec["job"]])
    required.append("slop counts")
    required.extend(spec.get("checks", []))
    checks = record.get("checks", [])
    return (record.get("verdict") == "pass" and [check["rule"] for check in checks] == required
            and all(check["verdict"] == "pass" for check in checks))


def audit(branch, start, ledger):
    receipts = {}
    for line in ledger.read_text(encoding="utf-8").splitlines():
        if line.startswith(RECEIPT):
            record = json.loads(line[len(RECEIPT):])
            if complete_receipt(record):
                receipts[(record["commit"], record["card"])] = record["base"]
    revision_range = f"{start}..{branch}"
    first_parent = set(decode(git("rev-list", "--first-parent", revision_range)).split())
    commits = decode(git("rev-list", revision_range)).split()
    checked = 0
    missing = []
    for commit in commits:
        message = decode(git("show", "-s", "--format=%B", commit))
        card_ids = re.findall(r"^Worker-card: ([a-z0-9][a-z0-9-]*)$", message, re.MULTILINE)
        if commit not in first_parent or card_ids:
            parents = decode(git("show", "-s", "--format=%P", commit)).split()
            if len(card_ids) != 1 or len(parents) != 1 or receipts.get((commit, card_ids[0])) != parents[0]:
                missing.append(commit)
            checked += 1
    if missing:
        print("Worker commits without a matching passing receipt: " + ", ".join(missing))
        return 1
    print(f"Ledger audit passed: {checked} worker commits have a matching passing receipt.")
    return 0


def check_result(args, base, card):
    head = Tree(args.commit)
    checks = []

    def record(name, errors=()):
        checks.append({"rule": name, "verdict": "reject" if errors else "pass", "output": list(errors)})

    changes = paths(git("diff", "--name-only", "--no-renames", "-z", base.revision, head.revision, "--"))
    allowed = card.get("allowed_paths")
    immutable = pinned(base, changes + ([p for p in allowed if valid_path(p)] if isinstance(allowed, list) else []))
    record("card linter", lint(card, base, immutable))
    record("allowed paths", [p for p in changes if not isinstance(allowed, list) or p not in allowed])
    record("protected paths", [p for p in changes if protected(p, base, immutable)])
    read_only = card.get("job") in ("find", "measure")
    parents = decode(git("show", "-s", "--format=%P", head.revision)).split()
    message = decode(git("show", "-s", "--format=%B", head.revision))
    trailers = re.findall(r"^Worker-card: (.+)$", message, re.MULTILINE)
    provenance_ok = (head.revision == base.revision) if read_only else (
        parents == [base.revision] and trailers == [card.get("id")]
    )
    record("commit provenance", [] if provenance_ok else ["use one commit from the reviewed base with its card trailer"])
    file_errors = []
    for name in changes:
        modes = [tree.entries[name][0] for tree in (base, head) if name in tree.entries]
        if not all(mode in ("100644", "100755") for mode in modes) or len(set(modes)) > 1:
            file_errors.append(name)
    numstat = paths(git("diff", "--numstat", "--no-renames", "-z", base.revision, head.revision, "--"))
    for row in numstat:
        added_count, removed_count, name = row.split("\t", 2)
        if "-" in (added_count, removed_count):
            file_errors.append(name)
    record("text-only diff", file_errors)
    added, removed = diff_lines(base.revision, head.revision)
    changed = len(added) + len(removed)
    limit = card.get("max_changed_lines")
    record("line cap", [f"{changed} > {limit}"] if type(limit) is not int or changed > limit else [])
    if card.get("preserve") == "unchanged-move":
        record("unchanged move", [] if Counter(added) == Counter(removed) else ["changed lines differ"])
    if card.get("preserve") == "facts-kept":
        record("facts kept", missing_facts(removed, added, base))
    if card.get("job") == "find":
        record("exact quotes", quote_errors(base, args.result) if args.result is not None else ["missing find result"])
    if card.get("job") == "measure":
        record("measure receipt", [] if isinstance(args.result, str) and args.result else ["missing measure output"])
    cohort = since_restart(base.revision) | set(changes)
    old, new = counts(base, cohort), counts(head, cohort)
    record("slop counts", [f"{name}: {old[name]} -> {new[name]}" for name in old if new[name] > old[name]])
    if all(item["verdict"] == "pass" for item in checks):
        for argv in card["checks"]:
            try:
                result = subprocess.run(argv, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, check=False)
                checks.append({"rule": argv, "verdict": "reject" if result.returncode else "pass",
                               "output": [f"exit {result.returncode}", decode(result.stdout)]})
            except OSError as error:
                record(argv, [str(error)])
    verdict = "pass" if all(item["verdict"] == "pass" for item in checks) else "reject"
    return {"card": card.get("id"), "base": base.revision, "commit": head.revision,
            "checks": checks, "verdict": verdict, "spec": card}


def load_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8-sig"))


def resolve(revision):
    return decode(git("rev-parse", "--verify", f"{revision}^{{commit}}")).strip()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group(required=True)
    modes.add_argument("--lint", nargs="+", metavar="CARD")
    modes.add_argument("--card", metavar="CARD")
    modes.add_argument("--audit-ledger", action="store_true")
    parser.add_argument("--base")
    parser.add_argument("--commit", default="HEAD")
    parser.add_argument("--branch", default="HEAD")
    parser.add_argument("--result", help="lead-provided JSON containing a find or measure result")
    parser.add_argument("--ledger", type=Path, default=LEDGER)
    args = parser.parse_args()
    if args.audit_ledger:
        return audit(args.branch, args.base or "main", args.ledger)
    args.commit = resolve(args.commit)
    if args.card and (resolve("HEAD") != args.commit or git("status", "--porcelain", "--untracked-files=all", "--ignored=matching")):
        parser.error("run the gate on the checked-out commit with no tracked edits")
    base = Tree(resolve(args.base or ("HEAD" if args.lint else "HEAD^")))
    if args.lint:
        errors, owners, ids = [], {}, set()
        if len(args.lint) > 20:
            errors.append("a wave may contain at most 20 cards")
        for file in args.lint:
            card = load_json(file)
            allowed = card.get("allowed_paths") if isinstance(card, dict) else None
            affected = [p for p in allowed if valid_path(p)] if isinstance(allowed, list) else []
            issues = lint(card, base, pinned(base, affected))
            errors.extend(f"{file}: {issue}" for issue in issues)
            if issues:
                continue
            if card["id"] in ids:
                errors.append(f"duplicate card id: {card['id']}")
            ids.add(card["id"])
            for path in card["allowed_paths"]:
                key = path.casefold()
                if key in owners:
                    errors.append(f"wave path overlap: {owners[key]} and {file}: {path}")
                owners[key] = file
        print("\n".join(errors) if errors else f"Card linter passed: {len(ids)} cards.")
        return bool(errors)
    card = load_json(args.card)
    if not isinstance(card, dict):
        parser.error("card must be a JSON object")
    args.result = load_json(args.result) if args.result else None
    entry = check_result(args, base, card)
    entry_line = RECEIPT + json.dumps(entry, ensure_ascii=True)
    with args.ledger.open("a", encoding="utf-8") as output:
        output.write("\n" + entry_line + "\n")
    print(entry_line)
    return entry["verdict"] != "pass"


if __name__ == "__main__":
    sys.exit(main())

