"""Read repository snapshots without loading project code or run data."""
import fnmatch
import json
import re
import subprocess
from pathlib import Path


def git(*args):
    return subprocess.check_output(["git", *args])


def decode(data):
    return data.decode("utf-8", errors="replace")


def paths(data):
    return decode(data).strip("\0").split("\0") if data else []


class Tree:
    def __init__(self, revision):
        self.revision = revision
        self.entries = {}
        for record in paths(git("ls-tree", "-rz", revision)):
            info, name = record.split("\t", 1)
            mode, kind, oid = info.split()
            self.entries[name] = (mode, kind, oid)

    def read(self, names):
        names = list(names)
        if not names:
            return {}
        request = "".join(f"{self.entries[name][2]}\n" for name in names)
        result = subprocess.run(
            ["git", "cat-file", "--batch"], input=request.encode(),
            stdout=subprocess.PIPE, check=True,
        ).stdout
        offset = 0
        blobs = {}
        for name in names:
            end = result.index(b"\n", offset)
            size = int(result[offset:end].split()[2])
            start = end + 1
            blobs[name] = result[start:start + size]
            offset = start + size + 1
        return blobs


LABEL = re.compile(r"\b(?:[PGQ]\d+|[A-C]/[A-C](?:/[A-C])?)\b")
STAMP = re.compile(r"\b(?:LAUNCH OK|SOURCE NO-GO|BUILD ALLOWED)\b")
VERSION = re.compile(r"(?:^|[-_])v\d+(?=$|[-_.])", re.IGNORECASE)
REPEATED = re.compile(r"Properties 1\s*[-–—]\s*3 remain unmet", re.IGNORECASE)
RULE = re.compile(r"\b(?:must|never|do not|preserve|requires?|required)\b", re.IGNORECASE)


def report_text(tree):
    return {
        name for name in tree.entries
        if name.startswith("research/reports/") and name.lower().endswith((".log", ".txt"))
    }


def markdown(tree):
    return {name for name in tree.entries if name.lower().endswith(".md") and not name.startswith("archive/")}


def counts(tree, since):
    md = markdown(tree)
    raw = report_text(tree)
    status = "documentation/current-status.md"
    checkpoint = "documentation/next-checkpoint.md"
    agents = "AGENTS.md"
    named = {status, checkpoint, agents} & tree.entries.keys()
    texts = {name: decode(data) for name, data in tree.read(md | raw | named).items()}
    replay = {name for name in raw if name.startswith("research/reports/replay-diary-design-review-2026-11-17/")}
    package = tree.read({"package.json"} & tree.entries.keys()).get("package.json", b"{}")
    test = json.loads(package).get("scripts", {}).get("test", "")
    patterns = [item for item in test.split() if item.endswith("/*.test.mjs")]
    return {
        "Markdown words outside archive": sum(len(texts[p].split()) for p in md),
        "Raw report log and text words": sum(len(texts[p].split()) for p in raw),
        "Replay diary review raw files": len(replay),
        "Replay diary review raw words": sum(len(texts[p].split()) for p in replay),
        "Markdown files changed since restart and still present": len(md & since),
        "Banned labels in changed Markdown files": sum(len(LABEL.findall(texts[p])) for p in md & since),
        "Stamps in changed Markdown files": sum(len(STAMP.findall(texts[p])) for p in md & since),
        "Repeated property sentence outside archive": sum(len(REPEATED.findall(texts[p])) for p in md),
        "Status words": len(texts.get(status, "").split()),
        "Checkpoint words": len(texts.get(checkpoint, "").split()),
        "Checkpoint sections": len(re.findall(r"^#{1,6} ", texts.get(checkpoint, ""), re.MULTILINE)),
        "Agent instruction words": len(texts.get(agents, "").split()),
        "Agent instruction lines with rule words": sum(bool(RULE.search(line)) for line in texts.get(agents, "").splitlines()),
        "Test files": sum(any(fnmatch.fnmatchcase(p, g) and p.count("/") == g.count("/") for g in patterns) for p in tree.entries),
        "Input encoder modules": sum(p.startswith(".codebase/src/chess-input/") and p.endswith(".mjs") for p in tree.entries),
        "Version-named codebase files": sum(p.startswith(".codebase/") and bool(VERSION.search(Path(p).name)) for p in tree.entries),
    }


def since_restart(revision):
    names = git(
        "log", "--since-as-filter=2026-10-30T00:00:00+07:00", "--format=",
        "--name-only", "-z", revision, "--", "*.md",
    )
    return set(paths(names))

