"""Temporary (until the researcher returns 2026-12-16): keep Wi-Fi up for the even-hour pushes.

Every 2 minutes, check that github.com resolves and answers on port 443.
After 2 failed checks in a row, flush DNS and reconnect to the saved Wi-Fi profile;
after 5, restart the Wi-Fi adapter. Every action is logged to wifi-watch.log.

Run:  pythonw wifi_watch.py           (loop)
      python  wifi_watch.py --once    (one check, prints result)
"""
import datetime as dt
import socket
import subprocess
import sys
import time

LOG = r"C:\Users\ethan\fly-chess-backups\wifi-watch.log"
PROFILE = "inbless7899"
ADAPTER = "WiFi"
EVERY = 120


def log(msg):
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(f"{dt.datetime.now():%Y-%m-%d %H:%M:%S} {msg}\n")


def run(cmd):
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=90,
                           creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
        return (r.stdout + r.stderr).strip().replace("\n", " ")[-150:]
    except Exception as e:
        return f"error {e}"


def online():
    try:
        with socket.create_connection(("github.com", 443), timeout=10):
            return True
    except OSError:
        return False


def main():
    if "--once" in sys.argv:
        print("online" if online() else "offline")
        return
    log("wifi watch started")
    fails = 0
    while True:
        if online():
            if fails:
                log(f"back online after {fails} failed checks")
            fails = 0
        else:
            fails += 1
            log(f"offline (check {fails})")
            if fails >= 2:
                log("flushdns: " + run(["ipconfig", "/flushdns"]))
                log("connect: " + run(["netsh", "wlan", "connect", f"name={PROFILE}"]))
            if fails >= 5 and fails % 5 == 0:
                log("restart adapter: " + run(["powershell", "-NoProfile", "-Command",
                                                f"Restart-NetAdapter -Name '{ADAPTER}' -Confirm:$false"]))
        time.sleep(EVERY)


if __name__ == "__main__":
    main()
