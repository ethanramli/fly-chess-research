"""Refuse literal imports of retired encoders in new source files."""
import argparse
import json
import posixpath
import re
import sys
from urllib.parse import unquote, urlsplit

from overnight_git import Tree, decode, git, paths

RETIREMENTS = ".github/scripts/retired-input-encoders.json"
COMMENT = r"(?://[^\n]*|/\*[\s\S]*?\*/)"
TRIVIA = rf"(?:\s|{COMMENT})*"
IMPORT = re.compile(
    rf"""{COMMENT}|"""
    rf"""\b(?:import{TRIVIA}(?:\({TRIVIA}|(?:(?!\b(?:import|export)\b)[^;'"\x60]){{1,400}}?\bfrom{TRIVIA})?|"""
    rf"""export{TRIVIA}(?:\*{TRIVIA}(?:as{TRIVIA}\w+{TRIVIA})?|\{{[^}}]*\}}{TRIVIA})from{TRIVIA}|"""
    rf"""require{TRIVIA}\({TRIVIA})"""
    r"""(?P<quote>['"\x60])(?P<target>[^'"\x60\n]+)(?P=quote)|"""
    r"""(?P<string>['"\x60])(?:\\[\s\S]|(?!(?P=string))[^\\])*(?P=string)"""
)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", required=True)
    parser.add_argument("--head", default="HEAD")
    args = parser.parse_args()
    tree = Tree(args.head)
    retired = json.loads(tree.read([RETIREMENTS])[RETIREMENTS])
    if not isinstance(retired, list) or any(
        not isinstance(path, str) or not path.startswith(".codebase/src/chess-input/")
        or path not in tree.entries for path in retired
    ):
        parser.error("retired encoders must list exact tracked chess-input paths")
    names = paths(git("diff", "--no-renames", "--diff-filter=A", "--name-only", "-z", args.base, args.head))
    source = [p for p in names if p.startswith((".codebase/src/", ".codebase/scripts/"))
              and p.endswith((".js", ".mjs", ".cjs"))]
    errors = []
    if retired:
        for path, data in tree.read(source).items():
            text = decode(data)
            for match in IMPORT.finditer(text):
                target = match.group("target")
                if not target:
                    continue
                if target.startswith("."):
                    target = posixpath.normpath(posixpath.join(posixpath.dirname(path), unquote(urlsplit(target).path)))
                if target in retired:
                    errors.append(f"{path}:{text.count(chr(10), 0, match.start()) + 1}: retired encoder {target}")
    if errors:
        print("\n".join(errors))
        return 1
    print(f"Retired encoder check passed ({len(retired)} retired, {len(source)} new source files).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
