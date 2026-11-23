# Replay diary stage 1 detached chain: one run, then its audit, serially. Logs beside this file.
# Stops the run at 14 hours (protocol limit), rewrites its manifest as interrupted and writes forced-stop.json.
import json, os, subprocess, sys, time

LOG = os.path.dirname(os.path.abspath(__file__))
STEPS = json.load(open(os.path.join(LOG, "steps.json")))
NODE = ["C:/Users/ethan/AppData/Local/hermes/node/node.EXE", "--max-old-space-size=256"]
WALL = 14 * 3600


def step(name, argv, run_dir=None, wall=WALL):
    with open(os.path.join(LOG, name + ".stdout.txt"), "w") as o, open(os.path.join(LOG, name + ".stderr.txt"), "w") as e:
        o.write(f"start {time.strftime('%Y-%m-%d %H:%M:%S')}\n"); o.flush()
        p = subprocess.Popen(NODE + argv, stdout=o, stderr=e)
        try:
            code = p.wait(timeout=wall)
        except subprocess.TimeoutExpired:
            p.kill(); p.wait(); code = "forced-stop"
            stop = {"step": name, "reason": f"{wall} s limit", "at": time.strftime("%Y-%m-%dT%H:%M:%S")}
            json.dump(stop, open(os.path.join(LOG, "forced-stop.json"), "w"), indent=2)
            if run_dir and os.path.exists(os.path.join(run_dir, "manifest.json")):
                m = json.load(open(os.path.join(run_dir, "manifest.json")))
                m.update(status="interrupted", error=f"forced stop by launcher at {wall} s")
                json.dump(m, open(os.path.join(run_dir, "manifest.json"), "w"))
        o.write(f"exit {code} {time.strftime('%Y-%m-%d %H:%M:%S')}\n")
    return code


for s in STEPS:
    code = step(s["name"], s["argv"], s.get("run"), s.get("wallSeconds", WALL))
    if code != 0 and s.get("stopOnFailure", True):
        break
