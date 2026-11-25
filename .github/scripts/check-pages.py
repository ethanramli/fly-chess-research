"""Check the repository's Markdown page rules."""

import re
import subprocess
import sys
from pathlib import Path


CODE_LABEL = re.compile(r"\b[PGQ][0-9]{1,2}\b")
DATE = re.compile(r"\b\d{4}-\d{2}-\d{2}\b")
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")
HEADING = re.compile(r"^ {0,3}#{1,6}[ \t]+(.+?)(?:[ \t]+#+)?[ \t]*$")
VERSION_NAME = re.compile(r"(?:-v\d+|-r\d+|-(?:final|old))$", re.IGNORECASE)

CODE_LABEL_MESSAGE = "Write a plain name, such as 'Property 1', instead of the code."
LAUNCH_MESSAGE = "Say what was checked and what it showed, instead of a stamp."
HISTORY_MESSAGE = "Rewrite the facts in place, and add one line to documentation/history.md."
VERSION_MESSAGE = "Merge this page into the page it is a version of. Each version is a row in that page's Versions table."
CODE_BLOCK_MESSAGE = "Save this output as a .log file beside the page, and link to it."
STATUS_MESSAGE = "Cut the status page to 400 words and date it. Older facts belong in documentation/history.md."
REPORT_MESSAGE = "Start the report with '## Result': what was tested, the numbers, pass or fail, and what it means."


def git(*args, root):
    return subprocess.check_output(["git", *args], cwd=root)


def tracked_markdown(root):
    paths = git("ls-files", "--cached", "-z", root=root).decode("utf-8").split("\0")
    return [
        path
        for path in paths
        if path.endswith(".md")
        and path
        and not path.startswith("archive/")
        and not path.startswith(".agents/")
    ]


def read_page(root, path):
    disk_path = root / Path(*path.split("/"))
    if disk_path.is_file() and not disk_path.is_symlink():
        return disk_path.read_text(encoding="utf-8-sig")
    return git("show", f":{path}", root=root).decode("utf-8-sig")


def visible_lines(text):
    """Yield (line number, visible text, in-code-block) for page checks."""
    fence = None
    for number, line in enumerate(text.splitlines(), 1):
        match = FENCE.match(line)
        if fence is not None:
            if match and match.group(1)[0] == fence and len(match.group(1)) >= len(fence):
                fence = None
            yield number, "", True
            continue
        if match:
            fence = match.group(1)[0]
            yield number, "", True
            continue
        # Markdown code spans are ignored, including labels and stamps inside them.
        visible = re.sub(r"(?<!`)`+(?!`)(.+?)(?<!`)`+(?!`)", "", line)
        yield number, visible, False


def exceptions(root):
    result = set()
    path = root / ".github/scripts/allowed-exceptions.txt"
    if not path.is_file():
        return result
    for line in path.read_text(encoding="utf-8-sig").splitlines():
        item = line.split("#", 1)[0].strip()
        if item:
            result.add(item.replace("\\", "/"))
    return result


def check(root):
    allowed = exceptions(root)
    errors = []
    for path in sorted(tracked_markdown(root)):
        if path in allowed:
            continue
        text = read_page(root, path)
        lines = list(visible_lines(text))

        stem = path[:-3]
        if VERSION_NAME.search(stem):
            errors.append(f"{path}: {VERSION_MESSAGE}")

        for number, line, in_code in lines:
            if in_code:
                continue
            if CODE_LABEL.search(line):
                errors.append(f"{path}:{number}: {CODE_LABEL_MESSAGE}")
            if "LAUNCH OK" in line:
                errors.append(f"{path}:{number}: {LAUNCH_MESSAGE}")
            heading = HEADING.match(line)
            if heading and re.search(r"\b(?:Addendum|Update|Correction)\b", heading.group(1), re.IGNORECASE) and DATE.search(line):
                errors.append(f"{path}:{number}: {HISTORY_MESSAGE}")

        in_block = False
        block_start = 0
        block_lines = 0
        for number, raw in enumerate(text.splitlines(), 1):
            match = FENCE.match(raw)
            if in_block:
                if match and match.group(1)[0] == in_block and len(match.group(1)) >= len(in_block):
                    if block_lines > 30:
                        errors.append(f"{path}:{block_start}: {CODE_BLOCK_MESSAGE}")
                    in_block = False
                else:
                    block_lines += 1
            elif match:
                in_block = match.group(1)[0]
                block_start = number
                block_lines = 0
        if in_block and block_lines > 30:
            errors.append(f"{path}:{block_start}: {CODE_BLOCK_MESSAGE}")

        visible_text = "\n".join(line for _, line, in_code in lines if not in_code)
        if path == "documentation/current-status.md":
            first_three = "\n".join(line for number, line, _ in lines if number <= 3)
            if len(visible_text.split()) > 400 or not DATE.search(first_three):
                errors.append(f"{path}: {STATUS_MESSAGE}")

        if path.startswith("research/reports/") and path.count("/") >= 3 and path.endswith("/README.md"):
            first_h2 = next((line.strip() for _, line, in_code in lines if not in_code and re.match(r"^##[ \t]+", line)), None)
            if first_h2 != "## Result":
                errors.append(f"{path}: {REPORT_MESSAGE}")
    return errors


def main():
    root = Path(git("rev-parse", "--show-toplevel", root=Path.cwd()).decode().strip())
    errors = check(root)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"Checked {len(tracked_markdown(root))} tracked Markdown pages.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
