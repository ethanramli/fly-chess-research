"""Temporary even-hour status push, 2026-12-10 to 2026-12-16, restarted 2026-12-19 with DAYS=103.

The researcher is away until 2026-12-16 and said: "you will write a temporary python
script in python actions to push to github every 2 hours with the status of the
research no matter what ... every even number oclock (10, 12, 2, 4) i expect to see
a github push."

Usage:
  python even_hour_push.py            one push now, then exit
  python even_hour_push.py --install  register the Windows task "FlyChess even-hour push" (DAYS, default 7)
  python even_hour_push.py --uninstall
  DRY=1 python even_hour_push.py      print the page, no commit or push
"""

import datetime as dt
import glob
import os
import subprocess
import sys
import time
import traceback

import heartbeat as hb

if os.name == "nt":  # run by pythonw from Task Scheduler: no console windows for git/powershell, no stdout
    class _NoWindow(subprocess.Popen):
        def __init__(self, *a, **k):
            k.setdefault("creationflags", subprocess.CREATE_NO_WINDOW)
            super().__init__(*a, **k)
    subprocess.Popen = _NoWindow
    if sys.stdout is None:
        sys.stdout = sys.stderr = open(os.devnull, "w")

HERE = os.path.dirname(os.path.abspath(__file__))
TASK = "FlyChess even-hour push"
NOTE = r"C:\Users\ethan\fly-chess-backups\now.md"
RUNS = os.path.join(hb.RESEARCH, "runs")
DRY = os.environ.get("DRY") == "1"
EXCLUDE = ("even_hour_push", "heartbeat", "stay_awake")


def compose_page(note_text, note_mtime, auto_lines, stamp):
    note = note_text.strip() or "(Claude has not written a note yet.)"
    edited = note_mtime.strftime("%Y-%m-%d %H:%M") if note_mtime else "never"
    lines = [
        "# Heartbeat",
        "",
        "A temporary script on the laptop rewrites this page and pushes it at every even hour "
        "(00:00, 02:00, ... 22:00) while the researcher is away (2026-12-10 to 12-16, then from 2026-12-19). "
        "Claude writes the first section; the script writes the rest. Results and verdicts stay "
        "in [current status](current-status.md).",
        "",
        "## What Claude is doing now",
        "",
        note,
        "",
        f"Note last edited: {edited}.",
        "",
        "## Automatic status",
        "",
        f"{stamp}, written by the even-hour script.",
        "",
        *auto_lines,
    ]
    return "\n".join(lines).rstrip("\n") + "\n"


def auto_status():
    out = hb.ps("Get-CimInstance Win32_Process | Where-Object { $_.Name -like 'python*' } "
                "| ForEach-Object { $_.CommandLine }")
    if out is None:
        procs = "unknown"
    else:
        # runs often start from their own folder with a relative script name, so list every python script
        names = [w for line in out.splitlines() if not any(x in line for x in EXCLUDE)
                 for w in line.split() if w.endswith('.py"') or w.endswith(".py")]
        procs = f"{len(names)} ({', '.join(os.path.basename(n.strip(chr(34))) for n in names)})" if names else "0"
    lines = [f"- Experiment processes running: {procs}", "", "Latest output lines:"]
    cutoff = time.time() - 24 * 3600
    outs = sorted((p for p in glob.glob(os.path.join(RUNS, "**", "*.out"), recursive=True)
                   if os.path.getmtime(p) >= cutoff), key=os.path.getmtime, reverse=True)[:6]
    for path in outs:
        rel = os.path.relpath(path, RUNS).replace("\\", "/")
        lines.append(f"- {rel}: {hb.last_line(path)}")
    if not outs:
        lines.append("- none in the last 24 hours")
    free = hb.ps("(Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory")
    try:
        lines.append(f"- Free memory: {int(free) / 1024 / 1024:.1f} GB")
    except (TypeError, ValueError):
        lines.append("- Free memory: unknown")
    battery = hb.ps("(Get-CimInstance Win32_Battery).EstimatedChargeRemaining")
    if battery and battery.strip().isdigit():
        lines.append(f"- Battery: {battery.strip()}%")
    log = hb.run(["git", "-C", hb.RESEARCH, "log", "-5", "--format=- %h %ad %s",
                  "--date=format:%Y-%m-%d %H:%M"]).stdout.strip()
    lines += ["", "Recent research commits:", log]
    return lines


def sync_clone():
    hb.git("reset", "-q", "--hard")
    for attempt in range(1, 11):
        r = hb.git("pull", "--rebase", "-q")
        if r.returncode == 0:
            return True
        hb.log(f"pull failed (attempt {attempt}/10): {r.stderr.strip()[-200:]}")
        if attempt < 10:
            time.sleep(60)
    return False


def push(msg):
    hb.git("add", hb.PAGE)
    if hb.git("diff", "--cached", "--quiet").returncode != 0:
        r = hb.git("commit", "-q", "-m", msg)
        if r.returncode != 0:
            raise RuntimeError("commit failed: " + r.stderr.strip()[-300:])
    # 2026-12-15: 18:00 push lost to DNS failures; keep trying ~100 min, reconnecting Wi-Fi.
    for attempt in range(1, 21):
        r = hb.git("push", "-q", "origin", "HEAD:main")
        if r.returncode == 0:
            hb.log(f"pushed '{msg}' (attempt {attempt})")
            return True
        hb.log(f"push failed (attempt {attempt}/20): {r.stderr.strip()[-200:]}")
        if attempt < 20:
            if "resolve host" in r.stderr or "unable to access" in r.stderr:
                reconnect_wifi()
            hb.git("pull", "--rebase", "-q")
            time.sleep(300)
    hb.log(f"push given up after 20 attempts: '{msg}'")
    return False


def reconnect_wifi():
    """Flush DNS and reconnect to the saved Wi-Fi profile; log the result."""
    for cmd in (["ipconfig", "/flushdns"],
                ["netsh", "wlan", "connect", "name=inbless7899"]):
        try:
            r = subprocess.run(cmd, capture_output=True, text=True, timeout=60,
                               creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
            hb.log(f"{' '.join(cmd[:2])}: {r.stdout.strip()[-120:]}")
        except Exception as e:
            hb.log(f"{' '.join(cmd[:2])} failed: {e}")


def cycle():
    hb.ensure_clone()
    sync_clone()
    stamp = dt.datetime.now().strftime("%Y-%m-%d %H:%M")
    note, mtime = "", None
    if os.path.exists(NOTE):
        with open(NOTE, encoding="utf-8") as f:
            note = f.read()
        mtime = dt.datetime.fromtimestamp(os.path.getmtime(NOTE))
    page = compose_page(note, mtime, auto_status(), stamp)
    if DRY:
        print(page, end="")
        return 0
    with open(hb.PAGE_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(page)
    return 0 if push(f"chore(status): even-hour status {stamp}") else 1


def next_even_hour(now):
    t = now.replace(minute=0, second=0, microsecond=0) + dt.timedelta(hours=1)
    if t.hour % 2:
        t += dt.timedelta(hours=1)
    return t


def powershell(cmd):
    r = subprocess.run(["powershell", "-NoProfile", "-Command", cmd],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    print(r.stdout, r.stderr, sep="")
    print("return code", r.returncode)
    return r.returncode


def install():
    when = next_even_hour(dt.datetime.now())
    pythonw = os.path.join(os.path.dirname(sys.executable), "pythonw.exe")
    script = os.path.abspath(__file__)
    cmd = (
        f"$a = New-ScheduledTaskAction -Execute '{pythonw}' -Argument '\"{script}\"' "
        f"-WorkingDirectory '{HERE}'; "
        f"$t = New-ScheduledTaskTrigger -Once -At '{when:%Y-%m-%dT%H:%M:%S}' "
        "-RepetitionInterval (New-TimeSpan -Hours 2) "
        f"-RepetitionDuration (New-TimeSpan -Days {os.environ.get('DAYS', '7')}); "
        "$s = New-ScheduledTaskSettingsSet -WakeToRun -StartWhenAvailable -AllowStartIfOnBatteries "
        "-DontStopIfGoingOnBatteries -ExecutionTimeLimit (New-TimeSpan -Minutes 30) "
        "-MultipleInstances IgnoreNew; "
        f"Register-ScheduledTask -TaskName '{TASK}' -Action $a -Trigger $t -Settings $s -Force"
    )
    return powershell(cmd)


def uninstall():
    return powershell(f"Unregister-ScheduledTask -TaskName '{TASK}' -Confirm:$false")


def main():
    if "--install" in sys.argv:
        return install()
    if "--uninstall" in sys.argv:
        return uninstall()
    try:
        return cycle()
    except Exception:
        hb.log("even-hour error: " + traceback.format_exc().strip().splitlines()[-1])
        return 1


if __name__ == "__main__":
    sys.exit(main())
