"""Heartbeat for the fly-chess memory runs.

Works in a separate sparse clone (C:\\Users\\ethan\\fly-chess-heartbeat) so the main
working tree is never touched. Pushes a short status page to
documentation/heartbeat.md every BEAT seconds, and within one POLL of any change
to heyclaude.md pushes an acknowledgement. The researcher asked for this in
heyclaude.md (commit 2fdfd4e). Start it detached with pythonw, for example:
  Start-Process pythonw -ArgumentList 'heartbeat.py' -WorkingDirectory 'C:\\Users\\ethan\\Documents\\fly-chess-research\\python actions\\memory'
Env: POLL (seconds, default 300), BEAT (seconds, default 7200),
UNTIL (default 2027-02-01T00:00), DRY=1 (print the page, no commit or push).
Flag --once runs one cycle with a forced heartbeat, then exits.
"""

import argparse
import ctypes
import datetime as dt
import glob
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import time
import traceback

CLONE = r"C:\Users\ethan\fly-chess-heartbeat"
BACKUPS = r"C:\Users\ethan\fly-chess-backups"
RESEARCH = r"C:\Users\ethan\Documents\fly-chess-research"
RUN = os.path.join(RESEARCH, "runs", "sparse-consolidating-memory-2026-11-28", "reviews", "problem-solving-v18")
REPO_URL = "https://github.com/ethanramli/fly-chess-research.git"
STATE_PATH = os.path.join(BACKUPS, "heartbeat-state.json")
LOG_PATH = os.path.join(BACKUPS, "heartbeat.log")
FLAG_PATH = os.path.join(BACKUPS, "heyclaude-new.flag")
PAGE = os.path.join("documentation", "heartbeat.md")
PAGE_PATH = os.path.join(CLONE, PAGE)
HEYCLAUDE_PATH = os.path.join(CLONE, "heyclaude.md")
ACK_HEADING = "## Researcher instructions seen"
LAST_HEADING = "## Last heartbeat"
PROC_RE = re.compile(r"bound\d+\.py|stage[AB]\d+\.py|stage_b87_dense\.py|lesson_swap\.py|score_twin_pairs\.py|raw_learner\.py|runs[\\/][^\\/]+[\\/]run\.py")
ES_CONTINUOUS = 0x80000000
ES_SYSTEM_REQUIRED = 0x00000001  # no ES_DISPLAY_REQUIRED: the screen may turn off

DRY = os.environ.get("DRY") == "1"
POLL = int(os.environ.get("POLL", "300"))
BEAT = int(os.environ.get("BEAT", "7200"))
UNTIL = dt.datetime.fromisoformat(os.environ.get("UNTIL", "2027-02-01T00:00"))


def now():
    return dt.datetime.now()


def log(msg):
    os.makedirs(BACKUPS, exist_ok=True)
    line = f"{now():%Y-%m-%d %H:%M:%S} {msg}\n"
    with open(LOG_PATH, "a", encoding="utf-8") as f:
        f.write(line)
    sys.stderr.write(line)
    sys.stderr.flush()


GIT = shutil.which("git") or r"C:\Users\ethan\Tools\mingit\cmd\git.exe"  # git on PATH vanished 2026-12-14


def run(args, timeout=240):
    if args[0] == "git":
        args = [GIT, *args[1:]]
    try:
        # pythonw has no console, so each git or powershell child would open a visible window.
        return subprocess.run(args, capture_output=True, text=True, encoding="utf-8",
                              errors="replace", timeout=timeout, creationflags=subprocess.CREATE_NO_WINDOW)
    except subprocess.TimeoutExpired:
        # 2026-12-15 22:04: a slow pull raised here and skipped the 22:00 push; let callers retry.
        return subprocess.CompletedProcess(args, 124, "", f"unable to access: timed out after {timeout} s")


def git(*args):
    return run(["git", "-C", CLONE, *args])


def ps(command):
    r = run(["powershell", "-NoProfile", "-Command", command], timeout=60)
    return r.stdout.strip() if r.returncode == 0 else None


def ensure_clone():
    if os.path.isdir(os.path.join(CLONE, ".git")):
        return
    steps = [
        ["git", "clone", "--filter=blob:none", "--no-checkout", REPO_URL, CLONE],
        ["git", "-C", CLONE, "sparse-checkout", "set", "--no-cone", "/heyclaude.md", "/documentation/heartbeat.md"],
        ["git", "-C", CLONE, "checkout", "main"],
    ]
    for step in steps:
        r = run(step)
        if r.returncode != 0:
            shutil.rmtree(CLONE, ignore_errors=True)
            raise RuntimeError(f"clone setup failed at '{' '.join(step[:4])}': {r.stderr.strip()[-300:]}")
    log("created sparse clone at " + CLONE)


def load_state():
    if os.path.exists(STATE_PATH):
        with open(STATE_PATH, encoding="utf-8") as f:
            state = json.load(f)
    else:
        state = {}
    state.setdefault("heyclaude_hash", None)
    state.setdefault("last_beat", None)
    state.setdefault("pending", None)
    return state


def save_state(state):
    if DRY:
        return
    os.makedirs(BACKUPS, exist_ok=True)
    with open(STATE_PATH, "w", encoding="utf-8") as f:
        json.dump(state, f, indent=2)


def file_hash(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def insert_ack(text, bullet):
    if bullet in text:
        return text
    lines = text.split("\n") if text else []
    if ACK_HEADING not in lines:
        idx = lines.index(LAST_HEADING) if LAST_HEADING in lines else len(lines)
        return "\n".join(lines[:idx] + [ACK_HEADING, "", bullet, ""] + lines[idx:])
    i = lines.index(ACK_HEADING)
    j = i + 1
    while j < len(lines) and lines[j].strip() == "":
        j += 1
    rest = lines[j:]
    out = lines[:i + 1] + ["", bullet]
    if rest and rest[0].startswith("#"):
        out.append("")
    return "\n".join(out + rest)


def has_end_line(path):
    with open(path, encoding="utf-8", errors="replace") as f:
        return any(line.startswith("END") for line in f)


def manifest_lines(cutoff):
    lines = []
    for path in sorted(glob.glob(os.path.join(RUN, "*-manifest.json"))):
        if os.path.getmtime(path) < cutoff:
            continue
        name = os.path.basename(path)[:-len("-manifest.json")]
        try:
            with open(path, encoding="utf-8-sig") as f:
                manifest = json.load(f)
        except Exception as exc:
            lines.append(f"- queue {name}: manifest unreadable ({type(exc).__name__})")
            continue
        runs = manifest.get("runs") or []
        finished = errors = 0
        for entry in runs:
            out = entry.get("out") if isinstance(entry, dict) else str(entry)
            if not out:
                continue
            out_path = os.path.join(RUN, out)
            if os.path.exists(out_path) and has_end_line(out_path):
                finished += 1
            err_path = os.path.splitext(out_path)[0] + ".err"
            if os.path.exists(err_path) and os.path.getsize(err_path) > 0:
                errors += 1
        status = manifest.get("status", "unknown")
        lines.append(f"- queue {name}: status {status}, {len(runs)} runs launched, "
                     f"{finished} finished (END line), {errors} with error output")
    return lines


def run_lines(cutoff):
    paths = [p for p in glob.glob(os.path.join(RESEARCH, "runs", "*", "manifest.json"))
             if os.path.getmtime(p) >= cutoff]
    paths = sorted(paths, key=os.path.getmtime, reverse=True)[:6]
    lines = []
    for path in paths:
        folder = os.path.dirname(path)
        name = os.path.basename(folder)
        try:
            with open(path, encoding="utf-8-sig") as f:
                manifest = json.load(f)
        except Exception as exc:
            lines.append(f"- run {name}: manifest unreadable ({type(exc).__name__})")
            continue
        text = f"- run {name}: status {manifest.get('status', 'unknown')}"
        start = manifest.get("start") or manifest.get("started")
        if start:
            text += f" (started {start})"
        lines.append(text)
        logs = glob.glob(os.path.join(folder, "*.out")) + glob.glob(os.path.join(folder, "run.log"))
        if logs:
            lines.append(f"  last output: {last_line(max(logs, key=os.path.getmtime))}")
    return lines


def last_line(path):
    with open(path, "rb") as f:
        f.seek(0, os.SEEK_END)
        size = f.tell()
        f.seek(max(0, size - 65536))
        data = f.read().decode("utf-8", errors="replace")
    for line in reversed(data.splitlines()):
        if line.strip():
            return line.strip()[:160]
    return "(empty)"


def count_processes():
    out = ps("Get-CimInstance Win32_Process -Filter \"Name='python.exe'\" | ForEach-Object { $_.CommandLine }")
    if out is None:
        return "unknown"
    return str(sum(1 for line in out.splitlines() if PROC_RE.search(line)))


def build_block():
    stamp = now()
    lines = [f"{stamp:%Y-%m-%d %H:%M}, written by the heartbeat script.", ""]
    lines.append(f"- Experiment processes running: {count_processes()}")
    runs = run_lines(time.time() - 48 * 3600)
    lines += runs or ["- No run manifests changed in the last 48 hours."]
    manifests = manifest_lines(time.time() - 48 * 3600)
    lines += manifests or ["- No queue manifests changed in the last 48 hours."]
    lines += ["", "Latest output lines:"]
    outs = sorted(glob.glob(os.path.join(RUN, "*.out")), key=os.path.getmtime, reverse=True)[:5]
    for path in outs:
        lines.append(f"- {os.path.basename(path)}: {last_line(path)}")
    if not outs:
        lines.append("- none")
    free = ps("(Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory")
    try:
        lines.append(f"- Free memory: {int(free) / 1024 / 1024:.1f} GB")
    except (TypeError, ValueError):
        lines.append("- Free memory: unknown")
    battery = ps("(Get-CimInstance Win32_Battery).EstimatedChargeRemaining")
    if battery and battery.strip().isdigit():
        lines.append(f"- Battery: {battery.strip()}%")
    commit = run(["git", "-C", RESEARCH, "log", "-1", "--format=%h %s"]).stdout.strip()
    lines.append(f"- Last research commit: {commit}")
    lines += ["", "Verdicts and results: [current status](current-status.md)."]
    return lines


def compose_page(existing, block, ack_bullet):
    text = existing
    if ack_bullet:
        text = insert_ack(text, ack_bullet)
    lines = text.split("\n") if text else []
    if LAST_HEADING in lines:
        head = lines[:lines.index(LAST_HEADING) + 1]
    else:
        head = lines
        while head and head[-1].strip() == "":
            head = head[:-1]
        head = head + ["", LAST_HEADING]
    return "\n".join(head + [""] + block) + "\n"


def commit_and_push(msg):
    git("add", PAGE)
    if git("diff", "--cached", "--quiet").returncode != 0:
        r = git("commit", "-q", "-m", msg)
        if r.returncode != 0:
            raise RuntimeError("commit failed: " + r.stderr.strip()[-300:])
    for attempt in range(1, 4):
        r = git("push", "-q", "origin", "HEAD:main")
        if r.returncode == 0:
            log(f"pushed '{msg}' (attempt {attempt})")
            return True
        log(f"push rejected (attempt {attempt}): {r.stderr.strip()[-200:]}")
        pr = git("pull", "--rebase", "-q")
        if pr.returncode != 0:
            log("pull --rebase after rejected push failed: " + pr.stderr.strip()[-200:])
    return False


def heartbeat(state, msg, ack_bullet):
    existing = ""
    if os.path.exists(PAGE_PATH):
        with open(PAGE_PATH, encoding="utf-8") as f:
            existing = f.read()
    page = compose_page(existing, build_block(), ack_bullet)
    if DRY:
        print(page)
        log(f"DRY: would commit and push '{msg}'")
        return
    with open(PAGE_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(page)
    if commit_and_push(msg):
        state["last_beat"] = now().isoformat(timespec="seconds")
        state["pending"] = None
        save_state(state)


def cycle(state, force):
    git("reset", "-q", "--hard")  # dedicated clone; page is regenerated each beat; drop leftovers of a failed commit
    pull = git("pull", "--rebase", "-q")
    if pull.returncode != 0:
        raise RuntimeError("pull --rebase failed: " + pull.stderr.strip()[-300:])
    if os.path.exists(HEYCLAUDE_PATH):
        current = file_hash(HEYCLAUDE_PATH)
        if state["heyclaude_hash"] is None:
            state["heyclaude_hash"] = current
            save_state(state)
        elif current != state["heyclaude_hash"]:
            sha = git("log", "-1", "--format=%h", "--", "heyclaude.md").stdout.strip()
            stamp = now()
            bullet = (f"- {stamp:%Y-%m-%d %H:%M}: commit {sha} changed `heyclaude.md`. "
                      "Received automatically; Claude reads it at its next check and answers here.")
            state["pending"] = {"msg": f"docs(heartbeat): acknowledge heyclaude.md {sha}", "bullet": bullet}
            state["heyclaude_hash"] = current
            save_state(state)
            if not DRY:
                os.makedirs(BACKUPS, exist_ok=True)
                with open(FLAG_PATH, "w", encoding="utf-8") as f:
                    f.write(f"{sha} {stamp:%Y-%m-%d %H:%M}\n")
            log(f"heyclaude.md changed at commit {sha}")
    else:
        log("heyclaude.md missing in clone")
    pending = state.get("pending")
    last = state.get("last_beat")
    due = (force or pending is not None or last is None
           or (now() - dt.datetime.fromisoformat(last)).total_seconds() >= BEAT)
    if due:
        if pending:
            heartbeat(state, pending["msg"], pending["bullet"])
        else:
            heartbeat(state, f"chore(heartbeat): status {now():%Y-%m-%d %H:%M}", None)


def cycle_safe(state, force):
    try:
        ensure_clone()
        cycle(state, force)
    except Exception:
        last = traceback.format_exc().strip().splitlines()[-1]
        log("cycle error: " + last)


def main():
    parser = argparse.ArgumentParser(description="Fly-chess heartbeat")
    parser.add_argument("--once", action="store_true", help="run one cycle with a forced heartbeat, then exit")
    args = parser.parse_args()
    os.makedirs(BACKUPS, exist_ok=True)
    state = load_state()
    if args.once:
        cycle_safe(state, force=True)
        return
    awake = not DRY and sys.platform == "win32"
    if awake:
        if ctypes.windll.kernel32.SetThreadExecutionState(ES_CONTINUOUS | ES_SYSTEM_REQUIRED) == 0:
            log("warning: could not keep system awake (SetThreadExecutionState returned 0)")
        else:
            log(f"keeping system awake until {UNTIL:%Y-%m-%d %H:%M}")
    try:
        while now() < UNTIL:
            cycle_safe(state, force=False)
            time.sleep(POLL)
        log("reached UNTIL, exiting")
    finally:
        if awake:
            ctypes.windll.kernel32.SetThreadExecutionState(ES_CONTINUOUS)


if __name__ == "__main__":
    main()
