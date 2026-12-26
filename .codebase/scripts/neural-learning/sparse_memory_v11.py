"""Sparse consolidating memory, v11 port of the frozen sim.py (volume 2, chapters 3 and 5).

Only the code path that v11.json selects is kept: running-average store with a
per-synapse fast trace F used as a gate tag (fout 0), weight wlow below the gate,
binary readout (KM > 0), all MBON types except MBON22 with signs VAL, pooled score,
homeostatic z-scored KC codes, top-5 KC activity, softmax choice with T 10, and
delay pulses with probability bg. Arms: full, off, swap, shuf, single, dense.
Writes manifest.json, records.jsonl and summary.json into --out.
"""
import argparse
import json
import os
import sys
import traceback
from datetime import datetime
from pathlib import Path

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sparse_memory import ANN, FULL, PLAN, REPO, load_matrices, sha256  # noqa: E402

VERSION = "v11"
ARMS = ("full", "off", "swap", "shuf", "single", "dense")
PARAMS = {"eta": 0.0125, "S0": 0.3, "hom": 1, "signed": 1, "all": 1, "pool": 1,
          "bg": 0.1, "g12": 0, "leak": 0, "levels": 1, "avg": 0.5, "cg": 0.2,
          "k": 5, "ctau": 200, "wlow": 0.5, "ro": "bin", "fout": 0, "T": 10,
          "cth": 0.35}
DEFAULT_SCHEDULE = dict(L1=20, L2=30, delay=40000, pairs=25, passes=8)


def avg_update(U, F, NS, E, active, outcome, VAL, p, wlow):
    """Move each active synapse's running-average weight toward its dopamine target.

    Each synapse uses only its own U, F and NS, its Kenyon cell's activity
    (active), and its compartment's dopamine (outcome times VAL[j] for
    compartment j). Its own fast trace F is raised by the pulse, and the slow
    store moves only when that trace passes cth; otherwise it moves by wlow.
    Returns True if any gated synapse of this pulse exists (E). No gradients.
    """
    i = np.flatnonzero(active > 0)
    F[i] += p["cg"] * outcome * VAL[None, :] * E[i]
    gate = np.abs(F[i]) >= p["cth"]
    m = np.where(gate, 1.0, wlow) * E[i]
    U[i] += (p["avg"] * outcome * VAL[None, :] - U[i]) * m / (1 + NS[i])
    NS[i] += m
    return bool((gate & E[i]).any())


def simulate(mats, seed, arm, L1, L2, delay, pairs, passes, rec):
    p = PARAMS
    keep = mats["types"] != "MBON22"
    KM = (mats["KM"][:, keep] > 0).astype(np.float32)
    VAL = mats["VAL"][keep]
    E = KM > 0
    PK = mats["PK"]
    T, K, bg = p["T"], p["k"], p["bg"]
    wlow = 1.0 if arm == "single" else p["wlow"]
    dec = 1 - 1 / p["ctau"]
    rng = np.random.default_rng(seed)
    U = np.zeros(KM.shape)
    F = np.zeros(KM.shape)
    NS = np.zeros(KM.shape)
    CONS = [0, 0, 0, 0]

    r2 = np.random.default_rng(999)
    Xh = np.zeros((2000, PK.shape[0]), np.float32)
    for r in range(2000):
        Xh[r, r2.choice(PK.shape[0], 29, replace=False)] = 1
    dh = Xh @ PK
    mu, sd = dh.mean(0), dh.std(0) + 1e-6

    def code(n):
        X = np.zeros((n, PK.shape[0]), np.float32)
        for r in range(n):
            X[r, rng.choice(PK.shape[0], 29, replace=False)] = 1
        dd = np.where(sd > 1e-5, (X @ PK - mu) / sd, -1e9)
        if arm == "dense":
            return (dd > 0).astype(np.float32)
        A = np.zeros_like(dd)
        np.put_along_axis(A, np.argsort(-dd, 1)[:, :K], 1, 1)
        return A

    def score(A):
        w = np.clip(1 + U, 0.2, 1.8)
        num = A @ (KM * w)
        den = A @ KM
        return ((num - den) @ VAL) / np.maximum(den.sum(1), 1e-9) * 6

    def step():
        F[:] *= dec

    def pulse(a, outcome):
        gated = avg_update(U, F, NS, E, a, outcome, VAL, p, wlow)
        CONS[0 if outcome > 0 else 1] += int(gated)
        CONS[2 if outcome > 0 else 3] += 1

    def teach(a, outcome):
        if arm == "off":
            return
        pulse(a, outcome)

    def acc(pair):
        s = score(pair[0]), score(pair[1])
        return np.mean((s[0] > s[1]) + 0.5 * (s[0] == s[1]))

    lessons, acq = [], []

    def lesson(idx):
        Ar, Ap = code(pairs), code(pairs)
        lessons.append((Ar, Ap))
        trial = 0
        for ps in range(passes):
            for i in rng.permutation(pairs):
                sr, sp = score(Ar[i:i + 1])[0], score(Ap[i:i + 1])[0]
                pr = 1 / (1 + np.exp(-np.clip((sr - sp) / T, -50, 50)))
                ch = rng.random() < pr
                a, o = (Ar[i], 1.) if ch else (Ap[i], -1.)
                if arm == "swap":
                    o = -o
                if arm == "shuf":
                    o = rng.choice([1., -1.])
                rec({"type": "teach", "lesson": idx, "trial": trial, "pass": ps,
                     "pair": int(i), "chosen": "reward-cue" if ch else "punish-cue",
                     "outcome": float(o), "arm": arm})
                trial += 1
                teach(a, o)
                step()
        acq.append(acc(lessons[-1]))
        rec({"type": "eval", "phase": "acquired", "lesson": idx, "acc": float(acq[-1])})

    for l in range(L1):
        lesson(l)
    after1 = [acc(x) for x in lessons]
    for i, v in enumerate(after1):
        rec({"type": "eval", "phase": "after_first_block", "lesson": i, "acc": float(v)})
    for t in range(delay):
        if rng.random() < bg and arm != "off":
            a = code(1)[0]
            o = rng.choice([1., -1.])
            pulse(a, o)
        step()
    afterdelay = [acc(x) for x in lessons]
    for i, v in enumerate(afterdelay):
        rec({"type": "eval", "phase": "after_delay", "lesson": i, "acc": float(v)})
    for l in range(L2):
        lesson(L1 + l)
    final = [acc(x) for x in lessons[:L1]]
    for i, v in enumerate(final):
        rec({"type": "eval", "phase": "final", "lesson": i, "acc": float(v)})

    acq, a1, ad, fi = np.array(acq), np.array(after1), np.array(afterdelay), np.array(final)
    r = dict(sat=(U[E] <= -0.79).mean(), u0mean=U[E].mean(), touched=(U[E] != 0).mean(),
             acq_min=acq.min(), acq_mean=acq.mean(),
             t1_maxdrop=(acq[:L1] - a1).max(), t1_mean=(acq[:L1] - a1).mean(),
             delay_mean=(acq[:L1] - ad).mean(),
             t2_maxdrop=(acq[:L1] - fi).max(), t2_mean=(acq[:L1] - fi).mean(),
             final_mean=fi.mean(),
             cons_r=CONS[0] / max(CONS[2], 1), cons_p=CONS[1] / max(CONS[3], 1),
             n_r=CONS[2], n_p=CONS[3])
    out = {k: float(v) for k, v in r.items()}
    out.update(acq=[float(x) for x in acq], after1=[float(x) for x in a1],
               afterdelay=[float(x) for x in ad], final=[float(x) for x in fi])
    return out


def run_arm(seed, arm, out, L1=20, L2=30, delay=40000, pairs=25, passes=8):
    if arm not in ARMS:
        raise ValueError(f"arm must be one of {ARMS}")
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    manifest_path = out / "manifest.json"
    manifest = {
        "status": "running", "pid": os.getpid(), "argv": sys.argv,
        "start": datetime.now().isoformat(timespec="seconds"), "end": None,
        "code_sha256": sha256(__file__), "full_npz_sha256": sha256(FULL),
        "annotations_sha256": sha256(ANN), "params": PARAMS,
        "config": dict(seed=seed, arm=arm, L1=L1, L2=L2, delay=delay, pairs=pairs,
                       passes=passes),
        "volume": "2", "chapters": "3 and 5", "plan": PLAN, "version": VERSION,
        "error": None,
    }
    manifest_path.write_text(json.dumps(manifest, indent=2), encoding="utf8")
    try:
        mats = load_matrices()
        with open(out / "records.jsonl", "w", encoding="utf8") as rf:
            def rec(d):
                rf.write(json.dumps(d) + "\n")
            res = simulate(mats, seed, arm, L1, L2, delay, pairs, passes, rec)
        summary = dict(res, seed=seed, arm=arm)
        (out / "summary.json").write_text(json.dumps(summary, indent=2), encoding="utf8")
        manifest["status"] = "done"
        return summary
    except Exception as e:
        manifest["status"] = "failed"
        manifest["error"] = f"{type(e).__name__}: {e}\n{traceback.format_exc()}"
        raise
    finally:
        manifest["end"] = datetime.now().isoformat(timespec="seconds")
        manifest_path.write_text(json.dumps(manifest, indent=2), encoding="utf8")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--arm", default="full", choices=ARMS)
    ap.add_argument("--out", required=True)
    ap.add_argument("--L1", type=int, default=DEFAULT_SCHEDULE["L1"])
    ap.add_argument("--L2", type=int, default=DEFAULT_SCHEDULE["L2"])
    ap.add_argument("--delay", type=int, default=DEFAULT_SCHEDULE["delay"])
    ap.add_argument("--pairs", type=int, default=DEFAULT_SCHEDULE["pairs"])
    ap.add_argument("--passes", type=int, default=DEFAULT_SCHEDULE["passes"])
    a = ap.parse_args(argv)
    s = run_arm(a.seed, a.arm, a.out, a.L1, a.L2, a.delay, a.pairs, a.passes)
    print({k: round(v, 3) for k, v in s.items() if isinstance(v, float)})


if __name__ == "__main__":
    main()
