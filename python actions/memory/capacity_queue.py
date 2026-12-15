"""Babysitter for the capacity runs (temporary, 2026-12-12 to 2026-12-16).

Every 300 s it reads the result files in the work folder, applies the fixed
rules, starts the next bound96.py runs, and rewrites the status block in the
note file. Rules source: capacity-results-2026-11-29.md, section
'2026-12-12 17:25 Rules before the runs'.

Usage:
  python capacity_queue.py          loop until the queue is done
  python capacity_queue.py --once   run one cycle and exit
  QDRY=1 ...                        never start or kill; log WOULD lines only
Env: QWD = work folder, QNOTE = status note path.

Known limit: the finished versions in VERSIONS keep only their logged lost
counts and max test-2 drop, so they count as passing the bars.
"""
import json
import os
import re
import subprocess
import sys
import time
import traceback
from datetime import datetime

DEFAULT_WD = r"C:\Users\ethan\Documents\fly-chess-research\runs\sparse-consolidating-memory-2026-11-28\reviews\problem-solving-v18"
DEFAULT_NOTE = r"C:\Users\ethan\fly-chess-backups\now.md"
LOG_NAME = "capacity-queue.log"
RESULTS_NAME = "capacity-results-2026-11-29.md"
PROBE_NAME = "probe-gen500-s1"
SEEDS = (4, 1)
FINAL_SEEDS = (51, 52, 53, 54, 55)
MAX_RUNNING = 4
MAX_FINALS_AT_ONCE = 2
MAX_RESTARTS = 2
LOOP_SECONDS = 300
CODE = "bound96.py"
BASE_ENV = {"MODE": "frozen", "NN": "20000", "MINPN": "200", "DELAY": "48000", "DOP": "lin",
            "DOPS": "all", "RB": "64", "OMP_NUM_THREADS": "1", "OPENBLAS_NUM_THREADS": "1",
            "MKL_NUM_THREADS": "1"}
STRIP_ENV = ("K", "LABW", "ONLINE", "LOBE")  # inherited tuning keys must not leak into a run
NOWIN_QUERY = getattr(subprocess, "CREATE_NO_WINDOW", 0)
NOWIN = NOWIN_QUERY | getattr(subprocess, "CREATE_NEW_PROCESS_GROUP", 0) | getattr(subprocess, "DETACHED_PROCESS", 0)
NOTE_BEGIN = "<!-- queue -->"
NOTE_END = "<!-- /queue -->"

# name -> seed 4 lost, seed 1 lost, max test-2 drop over both seeds
VERSIONS = {
    "alone": {4: 9, 1: 10, "t2": 1.0},
    "tuning": {4: 7, 1: 4, "t2": 0.087},
    "label": {4: 6, 1: 9, "t2": 0.105},
    "combo": {4: 2, 1: 3, "t2": 0.095},
    "k512": {4: 6, 1: 5, "t2": 0.071},
}
BEST_ENV = {
    "alone": {}, "tuning": {"ONLINE": "1"}, "label": {"LABW": "fast"},
    "combo": {"ONLINE": "1", "LABW": "fast"}, "k512": {"K": "512"},
    "k512tune": {"K": "512", "ONLINE": "1"}, "gate": {"ONLINE": "2"}, "lobe": {"LOBE": "1"},
}
# still-running versions: seed -> job base name (out file is base + ".out")
RUN_OUTS = {
    "k512tune": {4: "b95-k512online-ni100-s4", 1: "b95-k512online-ni100-s1"},
    "gate": {4: "b94-gate-ni100-s4", 1: "b94-gate-ni100-s1"},
    "lobe": {4: "b96-lobe-ni100-s4", 1: "b96-lobe-ni100-s1"},
}
VERSION_ORDER = list(VERSIONS) + ["k512tune", "gate", "lobe", "stack"]
PRETEND = []  # QDRY only: names that would have been started this cycle


def wd():
    return os.environ.get("QWD", DEFAULT_WD)


def dry():
    return os.environ.get("QDRY") == "1"


def js(d):
    return json.dumps(d, sort_keys=True)


def now_hm():
    return datetime.now().strftime("%Y-%m-%d %H:%M")


def log(msg, results=False):
    line = f"{datetime.now():%Y-%m-%d %H:%M:%S} {msg}"
    with open(os.path.join(wd(), LOG_NAME), "a", encoding="utf-8") as f:
        f.write(line + "\n")
    if results:
        with open(os.path.join(wd(), RESULTS_NAME), "a", encoding="utf-8") as f:
            f.write(f"- {line}\n")
    print(line)


def log_once(msg):
    """Log a decision once: skip it if the same text is already in the log."""
    try:
        with open(os.path.join(wd(), LOG_NAME), encoding="utf-8", errors="ignore") as f:
            seen = f.read()
    except OSError:
        seen = ""
    if msg not in seen:
        log(msg, results=True)


def read_text(path):
    try:
        with open(path, encoding="utf-8", errors="ignore") as f:
            return f.read()
    except OSError:
        return ""


def parse(name):
    """Parse WD/<name>.out. None if the END line is missing."""
    text = read_text(os.path.join(wd(), name + ".out"))
    end = re.search(r"^END .*$", text, re.M)
    if not end:
        return None
    line = end.group(0)
    lost = re.findall(r"<0\.90: (\d+)", line)
    m2 = re.search(r"test2 drop mean [+-]?[\d.]+ max ([+-]?[\d.]+) >0\.15: (\d+)", line)
    if len(lost) < 2 or not m2:
        return None
    m1 = re.search(r"TEST1 seed \d+\s*:[^\n]*>0\.10: (\d+)", text)
    return {"lost": int(lost[1]), "t2max": float(m2.group(1)), "t2over": int(m2.group(2)),
            "t1over": int(m1.group(1)) if m1 else 0}


def ok(r):
    return r is not None and r["t1over"] == 0 and r["t2over"] == 0


def fmt(r):
    return f"lost {r['lost']} t1over {r['t1over']} t2max {r['t2max']:+.3f} t2over {r['t2over']} ok {ok(r)}"


def run_names(v):
    if v == "stack":
        return {s: f"b97-stack-ni100-s{s}" for s in SEEDS}
    return RUN_OUTS[v]


def results(v):
    """{seed: parsed dict or None} for one version."""
    if v in VERSIONS:
        k = VERSIONS[v]
        return {s: {"lost": k[s], "t2max": k["t2"], "t1over": 0, "t2over": 0} for s in SEEDS}
    return {s: parse(n) for s, n in run_names(v).items()}


def done_both(res):
    return all(res[s] is not None for s in SEEDS)


def ok_both(res):
    return all(ok(res[s]) for s in SEEDS)


def lost_zero(res):
    return done_both(res) and all(res[s]["lost"] == 0 for s in SEEDS)


def lostof(res):
    return "/".join(str(res[s]["lost"]) if res[s] else "?" for s in SEEDS)


GATE_BAR = {4: 7, 1: 4}  # gate must lose fewer than plain tuning on each seed


def gate_decided(g):
    """Done on both seeds, or one finished seed already fails (07:05 change)."""
    return done_both(g) or any(r is not None and (not ok(r) or r["lost"] >= GATE_BAR[s])
                               for s, r in g.items())


def stack_env(g, l):
    online = "2" if done_both(g) and ok_both(g) and g[4]["lost"] < 7 and g[1]["lost"] < 4 else "1"
    lobe = "1" if ok_both(l) and l[4]["lost"] < 9 and l[1]["lost"] < 10 else "0"
    return {"K": "512", "LABW": "fast", "ONLINE": online, "LOBE": lobe}


def env_for(v):
    if v == "stack":
        return stack_env(results("gate"), results("lobe"))
    return BEST_ENV[v]


def pick_best():
    cands = {}
    for v in VERSION_ORDER:
        res = results(v)
        if ok_both(res):
            cands[v] = (res[4]["lost"] + res[1]["lost"], max(res[4]["t2max"], res[1]["t2max"]))
    if not cands:
        return None, cands
    return min(cands, key=cands.get), cands


def read_manifest(name):
    try:
        with open(os.path.join(wd(), f"manifest-{name}.json"), encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return None


def write_manifest(name, m):
    with open(os.path.join(wd(), f"manifest-{name}.json"), "w", encoding="utf-8") as f:
        json.dump(m, f, indent=2)


def script_manifests():
    out = {}
    for fn in os.listdir(wd()):
        if fn.startswith("manifest-") and fn.endswith(".json"):
            name = fn[len("manifest-"):-len(".json")]
            m = read_manifest(name)
            if m and m.get("started_by") == "capacity_queue.py":
                out[name] = m
    return out


def running_count():
    return sum(1 for m in script_manifests().values() if m.get("status") == "running") + len(PRETEND)


def stage_running(prefix):
    n = sum(1 for k, m in script_manifests().items() if k.startswith(prefix) and m.get("status") == "running")
    return n + sum(1 for k in PRETEND if k.startswith(prefix))


def started(name):
    return (name in script_manifests() or name in PRETEND
            or os.path.exists(os.path.join(wd(), name + ".out")))


def pid_alive(pid):
    if not pid:
        return False
    if os.name == "nt":
        # os.kill(pid, 0) would terminate the process on Windows, so ask tasklist instead
        r = subprocess.run(["tasklist", "/FI", f"PID eq {pid}", "/FO", "CSV", "/NH"],
                           capture_output=True, text=True, errors="ignore", creationflags=NOWIN_QUERY)
        return f'"{pid}"' in r.stdout
    try:
        os.kill(pid, 0)
    except OSError:
        return False
    return True


def launch(name, job_env, seed, ni):
    env = {k: v for k, v in os.environ.items() if k not in STRIP_ENV}
    env.update(BASE_ENV)
    env["NI"] = str(ni)
    env.update(job_env)
    with open(os.path.join(wd(), name + ".out"), "w", encoding="utf-8") as out:
        proc = subprocess.Popen([sys.executable, "-u", CODE, "1", "4800", "10000", "0.5", str(seed)],
                                cwd=wd(), env=env, stdin=subprocess.DEVNULL,
                                stdout=out, stderr=subprocess.STDOUT, creationflags=NOWIN)
    return proc.pid


def start(name, job_env, seed, ni):
    """Start one run unless it exists or the global cap is full. Returns True if started (or would be)."""
    if started(name) or running_count() >= MAX_RUNNING:
        return False
    shown = dict(job_env, NI=str(ni))
    if dry():
        PRETEND.append(name)
        log(f"WOULD START {name} {js(shown)}")
        return True
    pid = launch(name, job_env, seed, ni)
    write_manifest(name, {"name": name, "status": "running", "volume": 2, "chapter": "3 and 5",
                          "code": CODE, "args": ["-u", CODE, "1", "4800", "10000", "0.5", str(seed)],
                          "env": shown, "pid": pid, "start": now_hm(),
                          "started_by": "capacity_queue.py", "restarts": 0})
    log(f"START {name} pid {pid} {js(shown)}")
    return True


def restart(name, m):
    n = m.get("restarts", 0)
    if n >= MAX_RESTARTS:
        m["status"] = "crashed, restarts used up"
        write_manifest(name, m)
        log(f"CRASH {name}: pid {m.get('pid')} gone, no END line, no restarts left", results=True)
        return
    if dry():
        log(f"WOULD RESTART {name}")
        return
    out = os.path.join(wd(), name + ".out")
    crashed = f"{name}-crashed-{datetime.now():%H%M}.out"
    if os.path.exists(out):
        os.rename(out, os.path.join(wd(), crashed))
    seed = int(m["args"][-1])
    ni = int(m["env"]["NI"])
    job_env = {k: v for k, v in m["env"].items() if k != "NI"}
    m["pid"] = launch(name, job_env, seed, ni)
    m["restarts"] = n + 1
    write_manifest(name, m)
    log(f"CRASH RESTART {name} new pid {m['pid']} (restart {n + 1}, old out kept as {crashed})")


def refresh():
    """Mark finished runs ended and restart runs whose process died without an END line."""
    for name, m in script_manifests().items():
        if m.get("status") != "running":
            continue
        res = parse(name)
        if res is not None:
            m.update(status="ended", end=now_hm())
            write_manifest(name, m)
            log(f"JOB END {name}: {fmt(res)}", results=True)
        elif not pid_alive(m.get("pid")):
            restart(name, m)


def probe_stop_epoch(text):
    """Epoch at which the probe should stop, or None. Checks train values at epochs 5, 10, ..."""
    pts = [(int(e), float(t)) for e, t in re.findall(r"epoch (\d+): train ([\d.]+)", text)
           if int(e) > 0 and int(e) % 5 == 0]
    if not pts:
        return None
    epoch = pts[-1][0]
    v = [t for _, t in pts]
    flat = len(v) >= 3 and v[-1] - v[-2] < 0.005 and v[-2] - v[-3] < 0.005
    return epoch if flat or epoch >= 40 else None


def find_probe_pid():
    try:
        r = subprocess.run(["wmic", "process", "where", "name like 'python%'", "get",
                            "ProcessId,CommandLine", "/FORMAT:CSV"],
                           capture_output=True, text=True, errors="ignore", creationflags=NOWIN_QUERY)
    except OSError:
        return None
    for line in r.stdout.splitlines():
        if "ceil_pnkc_k512.py 1 500" in line:
            try:
                pid = int(line.rsplit(",", 1)[1])
            except (IndexError, ValueError):
                continue
            if pid != os.getpid():
                return pid
    return None


def probe_step():
    """Rule 4: stop the 500-idea probe once its train score has flattened. True if stopped (or would be)."""
    m = read_manifest(PROBE_NAME)
    if m and str(m.get("status", "")).startswith("stopped"):
        return False
    epoch = probe_stop_epoch(read_text(os.path.join(wd(), "probe-gen500-s1.out")))
    if epoch is None:
        return False
    pid = m.get("pid") if m else None
    if pid is None:
        pid = find_probe_pid()
    if pid is None:
        log_once(f"PROBE STOP due at epoch {epoch} but no probe process found")
        return False
    if dry():
        log(f"WOULD KILL {pid}")
        return True
    subprocess.run(["taskkill", "/PID", str(pid), "/F"], capture_output=True, creationflags=NOWIN_QUERY)
    m = m or {"name": PROBE_NAME, "pid": pid}
    m["status"] = f"stopped by rule 5 at epoch {epoch}"
    write_manifest(PROBE_NAME, m)
    log(f"PROBE STOP pid {pid} at epoch {epoch}", results=True)
    return True


def finals(best, ni):
    """Seeds 51-55 at the given NI, at most 2 at once. True when all five are done."""
    env = env_for(best)
    names = {s: f"b98-final-{best}-ni{ni}-s{s}" for s in FINAL_SEEDS}
    for s in FINAL_SEEDS:
        if started(names[s]):
            continue
        if stage_running("b98-final-") >= MAX_FINALS_AT_ONCE:
            break
        start(names[s], env, s, ni)
    return all(parse(names[s]) is not None for s in FINAL_SEEDS)


def seed_text(r):
    if r is None:
        return "not finished"
    return f"lost {r['lost']}" + ("" if ok(r) else " (fails bars)")


def write_note(stage):
    lines = [f"{now_hm()} capacity queue, stage: {stage}"]
    for v in VERSION_ORDER:
        res = results(v)
        lines.append(f"{v}: " + ", ".join(f"s{s} {seed_text(res[s])}" for s in SEEDS))
    running = [k for k, m in script_manifests().items() if m.get("status") == "running"]
    lines.append("jobs running: " + (", ".join(sorted(running)) or "none"))
    block = NOTE_BEGIN + "\n" + "\n".join(lines) + "\n" + NOTE_END
    path = os.environ.get("QNOTE", DEFAULT_NOTE)
    try:
        with open(path, encoding="utf-8") as f:
            text = f.read()
    except OSError:
        text = ""
    if NOTE_BEGIN in text and NOTE_END in text:
        text = re.sub(re.escape(NOTE_BEGIN) + r".*?" + re.escape(NOTE_END),
                      lambda _m: block, text, count=1, flags=re.S)
    else:
        text = (text.rstrip("\n") + "\n\n" if text.strip() else "") + block + "\n"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def cycle():
    """One pass over rules 1 to 6. Returns True when the queue is done."""
    global PRETEND
    PRETEND = []
    refresh()
    probe_step()
    stage = "waiting for gate and lobe"
    start("b96-lobe-ni100-s1", {"LOBE": "1"}, 1, 100)  # rule 1a (added 17:50): lobe seed 1 when a slot frees
    done = False
    g, l = results("gate"), results("lobe")
    if gate_decided(g) and done_both(l):  # rule 1
        senv = stack_env(g, l)
        if not all(started(f"b97-stack-ni100-s{s}") for s in SEEDS):
            log_once(f"DECIDE stack env {js(senv)} (gate lost {lostof(g)} ok {ok_both(g)}; "
                     f"lobe lost {lostof(l)} ok {ok_both(l)})")
        for s in SEEDS:
            start(f"b97-stack-ni100-s{s}", senv, s, 100)
        stage = "stack runs"
    if done_both(results("stack")):  # rule 2 and 3
        best, cands = pick_best()
        if best is None:
            stage = "no version passes both seeds yet"
        else:
            log_once(f"DECIDE best {best} from {js(cands)}")
            env = env_for(best)
            bres = results(best)
            if lost_zero(bres) and ok_both(bres):
                stage = f"best {best}: finals ni100"
                if finals(best, 100):
                    stage = f"best {best}: big ni150"
                    for s in SEEDS:
                        start(f"b98-big-{best}-ni150-s{s}", env, s, 150)
                    done = all(parse(f"b98-big-{best}-ni150-s{s}") is not None for s in SEEDS)
            else:
                log_once(f"DECIDE branch ni75 for {best} (best lost {lostof(bres)})")
                stage = f"best {best}: ni75"
                for s in SEEDS:
                    start(f"b98-{best}-ni75-s{s}", env, s, 75)
                r75 = {s: parse(f"b98-{best}-ni75-s{s}") for s in SEEDS}
                if done_both(r75):
                    if ok_both(r75) and lost_zero(r75):
                        stage = f"best {best}: finals ni75"
                        if finals(best, 75):
                            f75 = [parse(f"b98-final-{best}-ni75-s{s}") for s in FINAL_SEEDS]
                            if all(ok(r) and r["lost"] == 0 for r in f75):
                                log_once(f"DECIDE ni87 for {best} (all five ni75 finals lost 0)")
                                stage = f"best {best}: ni87"
                                for s in SEEDS:
                                    start(f"b98-{best}-ni87-s{s}", env, s, 87)
                                r87 = {s: parse(f"b98-{best}-ni87-s{s}") for s in SEEDS}
                                if done_both(r87):
                                    if ok_both(r87) and lost_zero(r87):  # rule 2026-12-14 11:15
                                        log_once(f"DECIDE finals ni87 for {best} (both seeds lost 0)")
                                        stage = f"best {best}: finals ni87"
                                        done = finals(best, 87)
                                    else:
                                        log_once(f"DECIDE stop: ni87 lost {lostof(r87)}")
                                        done = True
                            else:
                                log_once(f"DECIDE stop: ni75 finals lost {[r['lost'] for r in f75]}")
                                done = True
                    else:
                        done = True
    if done:
        log_once("QUEUE DONE")
    write_note(stage)
    return done


def main(argv):
    once = "--once" in argv
    while True:
        try:
            done = cycle()
        except Exception:
            log("CYCLE ERROR\n" + traceback.format_exc())
            done = False
        if once or done:
            break
        time.sleep(LOOP_SECONDS)


if __name__ == "__main__":
    main(sys.argv[1:])
