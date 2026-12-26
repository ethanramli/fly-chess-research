"""Weekend status and check runner for the sparse-memory experiments.

Usage (from the repository root):
    python "python actions\\memory\\weekend_status.py" [status|checks]

status  (default) prints run outputs, queue logs, live processes, battery
        state and git state.
checks  runs the repository checks in order and stops at the first failure.

Set DRY=1 to print the checks command list without running anything.
Standard library only.
"""

import os
import re
import subprocess
import sys
import time
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
REVIEW_DIR = REPO / "runs" / "sparse-consolidating-memory-2026-11-28" / "reviews" / "problem-solving-v18"
BATTERY_DIR = Path(os.path.expanduser("~")) / "battery-watch"
RECENT_SECONDS = float(os.environ.get("HOURS", 8)) * 3600
PROCESS_MARKERS = ("bound7", "stageA78", "stageB78")
LESSON_RE = re.compile(r"^seed \d+ lesson \d+:")


def tail_lines(path, n):
    try:
        lines = Path(path).read_text(encoding="utf-8", errors="replace").splitlines()
    except OSError as exc:
        return [f"(cannot read {path.name}: {exc})"]
    return lines[-n:]


def nonempty_lines(path):
    try:
        text = Path(path).read_text(encoding="utf-8", errors="replace")
    except OSError:
        return []
    return [line for line in text.splitlines() if line.strip()]


def section_runs():
    print("== Runs (last HOURS, default 8) ==")
    if not REVIEW_DIR.is_dir():
        print(f"missing: {REVIEW_DIR}")
        return
    cutoff = time.time() - RECENT_SECONDS
    outs = sorted(
        (p for p in REVIEW_DIR.glob("*.out") if p.stat().st_mtime >= cutoff),
        key=lambda p: p.name,
    )
    if not outs:
        print("no recent .out files")
    for out in outs:
        lines = nonempty_lines(out)
        lessons = sum(1 for line in lines if LESSON_RE.search(line))
        last = lines[-1] if lines else ""
        if len(last) > 140:
            last = last[:137] + "..."
        print(f"{out.name}: {lessons} lessons; last: {last}")
        try:
            for line in Path(out).read_text(encoding="utf-8", errors="replace").splitlines():
                if line.startswith(("TEST1", "DELAY", "END")):
                    print(f"    {line}")
        except OSError:
            pass
        err = out.with_suffix(".err")
        if err.exists():
            err_lines = nonempty_lines(err)
            for line in err_lines[-2:]:
                print(f"    ERR {line}")


def section_queues():
    print("== Queues ==")
    if not REVIEW_DIR.is_dir():
        print(f"missing: {REVIEW_DIR}")
        return
    logs = sorted(REVIEW_DIR.glob("*queue*.log"))
    if not logs:
        print("no queue logs")
    for log in logs:
        print(f"-- {log.name}")
        for line in tail_lines(log, 3):
            print(f"    {line}")


def section_processes():
    print("== Processes ==")
    lines = []
    try:
        result = subprocess.run(
            ["wmic", "process", "where", "name='python.exe'", "get", "CommandLine"],
            capture_output=True, text=True, timeout=60,
        )
        if result.returncode != 0:
            raise RuntimeError(f"wmic exit {result.returncode}")
        lines = [l.strip() for l in result.stdout.splitlines() if l.strip()]
    except Exception:
        try:
            ps = ("Get-CimInstance Win32_Process -Filter \"name='python.exe'\" "
                  "| ForEach-Object { $_.CommandLine }")
            result = subprocess.run(
                ["powershell", "-NoProfile", "-Command", ps],
                capture_output=True, text=True, timeout=60,
            )
            lines = [l.strip() for l in result.stdout.splitlines() if l.strip()]
        except Exception as exc:
            print(f"process query failed: {exc}")
            return
    matches = [l for l in lines if any(m in l for m in PROCESS_MARKERS)]
    print(f"matching python.exe processes: {len(matches)}")
    for cmd in matches:
        parts = cmd.split()
        script = next((p for p in parts if p.endswith(".py")), parts[0] if parts else "?")
        last_arg = parts[-1] if len(parts) > 1 else ""
        print(f"    {Path(script).name} :: {last_arg}")


def section_battery():
    print("== Battery ==")
    hold = BATTERY_DIR / "hold60.log"
    if hold.exists():
        for line in tail_lines(hold, 3):
            print(f"    {line}")
    else:
        print(f"missing: {hold}")
    csv = BATTERY_DIR / "battery-log.csv"
    if csv.exists():
        last = tail_lines(csv, 1)
        print(f"    csv: {last[0] if last else '(empty)'}")
    else:
        print(f"missing: {csv}")


def section_git():
    print("== Git ==")
    for args in (["git", "status", "--short"], ["git", "log", "--oneline", "-1"]):
        try:
            result = subprocess.run(args, cwd=REPO, capture_output=True, text=True, timeout=60)
            out = result.stdout.splitlines()
            if args[1] == "status":
                out = out[:10]
            for line in out:
                print(f"    {line}")
            if result.returncode != 0 and result.stderr.strip():
                print(f"    (git error: {result.stderr.strip().splitlines()[-1]})")
        except Exception as exc:
            print(f"    git failed: {exc}")


def cmd_status():
    section_runs()
    section_queues()
    section_processes()
    section_battery()
    section_git()
    return 0


def python_exe():
    venv = Path(os.path.expanduser("~")) / ".venv-class" / "Scripts" / "python.exe"
    return str(venv) if venv.exists() else sys.executable


def check_commands():
    py = python_exe()
    npm = "npm.cmd" if os.name == "nt" else "npm"
    return [
        ([py, ".github/scripts/check-readme-navigation.py"], False),
        ([py, ".github/scripts/check-pages.py"], False),
        ([py, ".github/scripts/check-numbers-kept.py", "--base", "HEAD"], False),
        ([py, ".github/scripts/test_checks.py"], False),
        ([npm, "test"], False),
    ]


def cmd_checks():
    commands = check_commands()
    if os.environ.get("DRY") == "1":
        for argv, _ in commands:
            print(" ".join(argv))
        return 0
    for argv, _ in commands:
        label = " ".join(Path(a).name if a.startswith(".") or "/" in a else a for a in argv)
        print(f"$ {label}")
        result = subprocess.run(
            argv, cwd=REPO, capture_output=True, text=True,
            shell=(os.name == "nt" and argv[0].endswith("npm.cmd")),
        )
        output = (result.stdout + result.stderr).splitlines()
        for line in output[-3:]:
            print(f"    {line}")
        if result.returncode != 0:
            print(f"FAIL: {label} (exit {result.returncode})")
            return result.returncode
        print(f"PASS: {label}")
    return 0


def main(argv):
    mode = argv[1] if len(argv) > 1 else "status"
    if mode == "status":
        return cmd_status()
    if mode == "checks":
        return cmd_checks()
    print("usage: weekend_status.py [status|checks]", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
