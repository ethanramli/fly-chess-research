#!/usr/bin/env python3
"""Check that result numbers in edited research pages remain documented."""

from __future__ import annotations

import argparse
from collections.abc import Iterator
import re
import subprocess
import sys
from pathlib import Path


ROOTS = ("research/", "documentation/")
INTEGER = r"(?:\d{1,3}(?:,\d{3})+|\d+)"
NUMBER = re.compile(
    # Accept a grouped number attached to a word in old notes, but never match its tail.
    r"(?<![\d.])(?<!\d,)(?:(?<!\w)|(?=\d{1,3},\d{3}))"
    rf"(?:{INTEGER}(?:\.\d+)+%?|{INTEGER}%|{INTEGER}/{INTEGER})(?!\w|[.,]\d)"
)


def git(*args: str) -> str:
    result = subprocess.run(
        ["git", *args],
        cwd=ROOT,
        check=False,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    if result.returncode:
        message = result.stderr.strip() or "git command failed"
        raise RuntimeError(message)
    return result.stdout


def in_scope(path: str) -> bool:
    path = path.replace("\\", "/")
    return path.endswith(".md") and path.startswith(ROOTS)


def without_code(text: str) -> str:
    """Return Markdown text with fenced blocks and inline code blanked out."""
    kept: list[str] = []
    fence: str | None = None
    for line in text.splitlines(keepends=True):
        match = re.match(r"^\s*(`{3,}|~{3,})", line)
        if fence is not None:
            if match and match.group(1)[0] == fence[0] and len(match.group(1)) >= len(fence):
                fence = None
            kept.append("\n" if line.endswith("\n") else "")
            continue
        if match:
            fence = match.group(1)
            kept.append("\n" if line.endswith("\n") else "")
            continue
        kept.append(re.sub(r"(`+)(?s:.*?)\1", " ", line))
    return "".join(kept)


def old_paths(base: str) -> list[str]:
    fields = git("diff", "--no-renames", "--name-status", "-z", base, "--", "research", "documentation").split("\0")
    paths: list[str] = []
    for status, path in zip(fields[::2], fields[1::2]):
        if status[:1] in {"C", "D", "M", "R", "T", "U", "X", "B"} and in_scope(path):
            paths.append(path)
    return paths


def tracked_markdown() -> list[str]:
    return [path for path in git("ls-files", "-z", "--", "research", "documentation").split("\0") if in_scope(path)]


def read_base(base: str, paths: list[str]) -> Iterator[tuple[str, str]]:
    batch_paths = [path for path in paths if "\n" not in path and "\r" not in path]
    if batch_paths:
        queries = "".join(f"{base}:{path}\n" for path in batch_paths).encode("utf-8")
        result = subprocess.run(
            ["git", "cat-file", "--batch"], cwd=ROOT, input=queries, capture_output=True
        )
        if result.returncode:
            raise RuntimeError(result.stderr.decode("utf-8", errors="replace").strip())
        offset = 0
        for path in batch_paths:
            end = result.stdout.index(b"\n", offset)
            header = result.stdout[offset:end].split()
            if len(header) != 3 or header[1] != b"blob":
                raise RuntimeError(f"Could not read {path} at {base}")
            start = end + 1
            offset = start + int(header[2]) + 1
            yield path, result.stdout[start : offset - 1].decode("utf-8", errors="replace")
    for path in paths:
        if "\n" in path or "\r" in path:
            yield path, git("show", f"{base}:{path}")


def read_current(path: str) -> str:
    try:
        return Path(ROOT, path).read_text(encoding="utf-8-sig")
    except FileNotFoundError:
        return git("show", f":{path}")


def exceptions() -> set[tuple[str, str]]:
    path = ROOT / ".github" / "scripts" / "dropped-numbers.txt"
    if not path.exists():
        return set()
    result: set[tuple[str, str]] = set()
    for line_number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        entry, marker, reason = stripped.partition("#")
        fields = entry.strip().split(None, 1)
        if not marker or len(fields) != 2 or not reason.strip():
            raise ValueError(f"{path}: line {line_number}: use NUMBER PATH # reason")
        result.add((fields[0], fields[1].strip()))
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", required=True, help="commit or tree to compare against")
    args = parser.parse_args()
    try:
        dropped = exceptions()
        current = {
            number
            for path in tracked_markdown()
            for number in NUMBER.findall(without_code(read_current(path)))
        }
        missing: list[tuple[str, str]] = []
        for path, old in read_base(args.base, old_paths(args.base)):
            for number in sorted(set(NUMBER.findall(without_code(old)))):
                if (number, path) in dropped:
                    continue
                if number not in current:
                    missing.append((number, path))
        for number, path in missing:
            print(f"{number} from {path} is gone. Put it back in the report that owns this result.", file=sys.stderr)
        return 1 if missing else 0
    except (OSError, RuntimeError, ValueError) as error:
        print(f"check-numbers-kept.py: {error}", file=sys.stderr)
        return 2


ROOT = Path(__file__).resolve().parents[2]


if __name__ == "__main__":
    raise SystemExit(main())
