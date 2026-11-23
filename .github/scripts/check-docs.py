"""Check changed Markdown, the short status page, and new report log files."""
import argparse
from collections import Counter
import difflib
from pathlib import PurePosixPath
import subprocess
import sys

from overnight_git import LABEL, STAMP, Tree, decode, git, paths

STATUS = "documentation/current-status.md"
CHECKPOINT = "documentation/next-checkpoint.md"
# The work order already existed when the overnight branch introduced this check.
# Preserve its exact original wording on its first publication only.
WORK_ORDER = "documentation/handoffs/fix-inputs-and-docs-goal-2026-11-23.md"
ORIGINAL_WORK_ORDER = "4ae2ac4978252cc75c03595e4e2649b55e4b2e06"


def history_source(path):
    name = PurePosixPath(path).name
    if path.startswith("documentation/current-status-history-") and name.endswith(".md"):
        return STATUS
    if path.startswith("documentation/next-checkpoint-history-") and name.endswith(".md"):
        return CHECKPOINT
    return None


def line_changes(old, new):
    matcher = difflib.SequenceMatcher(None, old, new, autojunk=False)
    for tag, first, last, start, end in matcher.get_opcodes():
        if tag != "equal":
            yield old[first:last], start, new[start:end]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", required=True, help="last accepted commit, or the PR merge base")
    parser.add_argument("--head", default="HEAD")
    args = parser.parse_args()
    old, new = Tree(args.base), Tree(args.head)
    changed = paths(git("diff", "--name-only", "--no-renames", "-z", args.base, args.head, "--"))
    md = {p for p in changed if p.lower().endswith(".md")} | {STATUS, CHECKPOINT}
    old_pages = {p: decode(b).splitlines() for p, b in old.read(md & old.entries.keys()).items()}
    new_pages = {p: decode(b).splitlines() for p, b in new.read(md & new.entries.keys()).items()}
    moved = {}
    for path in (STATUS, CHECKPOINT):
        moved[path] = Counter(
            line for removed, _, _ in line_changes(old_pages.get(path, []), new_pages.get(path, []))
            for line in removed
        )
    errors = []
    for path in changed:
        if path not in new.entries:
            continue
        if path.startswith("research/reports/") and path.lower().endswith(".log") and path not in old.entries:
            errors.append(f"{path}: new report log")
        if path not in new_pages:
            continue
        if path == WORK_ORDER and path not in old.entries and new.entries[path][2] == ORIGINAL_WORK_ORDER:
            continue
        history = history_source(path) if path not in old.entries else None
        for _, start, added in line_changes(old_pages.get(path, []), new_pages[path]):
            for offset, line in enumerate(added, start + 1):
                if history and moved[history][line]:
                    moved[history][line] -= 1
                    continue
                matches = LABEL.findall(line) + STAMP.findall(line)
                if matches:
                    errors.append(f"{path}:{offset}: use plain words instead of {', '.join(matches)}")
    words = sum(len(line.split()) for line in new_pages.get(STATUS, []))
    if not words or words > 400:
        errors.append(f"{STATUS}: expected 1 to 400 words, found {words}")

    # Search history even when a registration was deleted before this push.
    latest_status = decode(git("log", "-1", "--format=%H", args.head, "--", STATUS)).strip()
    registration = decode(git(
        "log", "-1", "--format=%H", args.head, "--",
        ":(glob)**/*registration.json", ":(glob)**/*-step.json",
        ":(glob)python actions/**/*.json", ":(exclude,glob)archive/**",
    )).strip()
    if registration and latest_status and subprocess.run(
        ["git", "merge-base", "--is-ancestor", registration, latest_status]
    ).returncode:
        errors.append(f"{STATUS}: older than run registration commit {registration}")
    if errors:
        print("\n".join(errors))
        return 1
    print(f"Documentation check passed ({words} status words).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
