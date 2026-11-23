"""Measure the overnight goal's baseline from one tracked Git tree."""
import argparse
import json
import re
from pathlib import Path

from overnight_git import Tree, counts, decode, git, since_restart


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--revision", default="HEAD")
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--runs", type=Path, default=Path("runs"), help="machine-local manifest directory")
    args = parser.parse_args()
    revision = decode(git("rev-parse", "--verify", f"{args.revision}^{{commit}}")).strip()
    tree = Tree(revision)
    results = counts(tree, since_restart(revision))
    status_path = "documentation/current-status.md"
    status = decode(tree.read([status_path]).get(status_path, b"")) if status_path in tree.entries else ""
    results["Status opening"] = next((line for line in status.splitlines() if line.strip() and not line.startswith("#")), "")
    results["Status dated headings"] = re.findall(r"^#+ .*?\b20\d\d-\d\d-\d\d\b.*$", status, re.MULTILINE)
    workflows = [name for name in tree.entries if name.startswith(".github/workflows/")]
    results["Workflow check commands"] = sorted({
        line.strip()[5:] for data in tree.read(workflows).values()
        for line in decode(data).splitlines() if line.strip().startswith("run: ")
    })
    manifests = sorted(args.runs.rglob("manifest.json"), key=lambda p: (p.stat().st_mtime_ns, str(p)))
    if manifests:
        latest = manifests[-1]
        manifest = json.loads(latest.read_text(encoding="utf-8-sig"))
        results["Newest local run manifest"] = {
            "path": latest.relative_to(args.runs).as_posix(),
            "status": manifest.get("status"),
        }
    else:
        results["Newest local run manifest"] = None
    if args.json:
        print(json.dumps({"revision": revision, "measurements": results}, indent=2))
    else:
        print(f"Tracked revision {revision}")
        for name, value in results.items():
            print(f"{name}: {value}")


if __name__ == "__main__":
    main()

