"""Temporary CPU window for memory runs (researcher, 2026-12-15 21:10-21:12).

The researcher allows the full CPU from 22:00 to 04:00 every day; outside that window
the memory runs may use 2 cores. Every 5 minutes this sets the core mask of every
running memory run (python with bound96.py on its command line): all 8 cores inside
the window, cores 0 and 1 outside it. Runs keep going; outside the window they share
2 cores and slow down. Changes are logged to cpu-window.log.

Run:  pythonw cpu_window.py          (loop)
      python  cpu_window.py --once   (one pass, prints what it set)
"""
import datetime as dt
import sys
import time

import psutil

LOG = r"C:\Users\ethan\fly-chess-backups\cpu-window.log"
CODE = "bound96.py"
ALL = list(range(psutil.cpu_count()))
TWO = [0, 1]


def wanted(now):
    return ALL if now.hour >= 22 or now.hour < 4 else TWO


def log(msg):
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(f"{dt.datetime.now():%Y-%m-%d %H:%M:%S} {msg}\n")


def runs():
    for p in psutil.process_iter(["name", "cmdline"]):
        try:
            if "python" in (p.info["name"] or "").lower() and any(CODE in a for a in p.info["cmdline"] or []):
                yield p
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            pass


def apply():
    cores = wanted(dt.datetime.now())
    changed = []
    for p in runs():
        try:
            if p.cpu_affinity() != cores:
                p.cpu_affinity(cores)
                changed.append(p.pid)
        except (psutil.NoSuchProcess, psutil.AccessDenied) as e:
            log(f"pid {p.pid}: {e}")
    if changed:
        log(f"cores {cores[0]}-{cores[-1]} for pids {changed}")
    return cores, changed


def main():
    if "--once" in sys.argv:
        print(apply())
        return
    log("cpu window started")
    while True:
        try:
            apply()
        except Exception as e:
            log(f"error {e}")
        time.sleep(300)


if __name__ == "__main__":
    main()
