"""Keep Windows awake (no idle sleep) until a given time. Usage: python stay_awake.py [--until YYYY-MM-DDTHH:MM]"""
import argparse
import ctypes
import datetime
import sys
import time

ES_CONTINUOUS = 0x80000000
ES_SYSTEM_REQUIRED = 0x00000001


def set_state(flags):
    return ctypes.windll.kernel32.SetThreadExecutionState(flags)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--until", help="YYYY-MM-DDTHH:MM (default: now + 7 days)")
    args = parser.parse_args()
    if sys.platform != "win32":
        print("not windows, nothing to do")
        return 0
    until = (datetime.datetime.fromisoformat(args.until) if args.until
             else datetime.datetime.now() + datetime.timedelta(days=7))
    if set_state(ES_CONTINUOUS | ES_SYSTEM_REQUIRED) == 0:
        print("warning: SetThreadExecutionState failed", file=sys.stderr)
        return 1
    print(f"keeping system awake until {until:%Y-%m-%d %H:%M}", flush=True)
    try:
        while datetime.datetime.now() < until:
            time.sleep(60)
            set_state(ES_CONTINUOUS | ES_SYSTEM_REQUIRED)
    finally:
        set_state(ES_CONTINUOUS)
    return 0


if __name__ == "__main__":
    sys.exit(main())
