"""Sparse consolidating memory, v17 port of the frozen sim.py (volume 2, chapters 3 and 5).

Only the code path that v17e15.json selects is kept: one weight array U per KC x
output synapse, no averaging store, no fast trace and no tag gate. Each update is
eta * outer(er(a), 0.75 * err * VAL) * E, clipped to [-0.8, 0.8], where er divides
by the KC's output synapse count (mnorm) and by a use slowdown 1 + NU/n0. Binary
readout (KM > 0), all MBON types except MBON22 with signs VAL, pooled score, homeostatic
z-scored KC codes, top-4 KC activity, softmax choice with T 10, and delay pulses with
probability bg. Arms: full, off, swap, shuf, single (n0 0), plain (n0 0, mnorm 0),
dense, nope. Writes manifest.json, records.jsonl and summary.json into --out.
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
from sparse_memory import ANN, FULL, PLAN, load_matrices, sha256  # noqa: E402

VERSION = "v17"
ARMS = ("full", "off", "swap", "shuf", "single", "plain", "dense", "nope")
PARAMS = {"eta": 0.15, "S0": 0.3, "hom": 1, "signed": 1, "all": 1, "pool": 1,
          "bg": 0.1, "g12": 0, "leak": 0, "levels": 1, "avg": 0, "cg": 0.2,
          "k": 4, "ctau": 200, "wlow": 0.5, "ro": "bin", "fout": 0, "T": 10,
          "cth": 0, "n0": 8, "mnorm": 1}
DEFAULT_SCHEDULE = dict(L1=20, L2=30, delay=40000, pairs=25, passes=8)


def er(a, NU, Mi, n0):
    """Per-synapse input for one KC: a / Mi, slowed by how often the KC was used.

    With n0 == 0 there is no use slowing. Otherwise the slowdown uses NU before
    this call, and NU then grows by a (a KC's use count, shared by its synapses).
    """
    if not n0:
        return a / Mi
    r = a / (1 + NU / n0) / Mi
    NU += a
    return r


def weight_update(U, NU, Mi, E, a, D, p):
    """U += eta * outer(er(a), D) * E, then clip. Only E synapses move."""
    U += p["eta"] * np.outer(er(a, NU, Mi, p["n0"]), D) * E
    np.clip(U, -0.8, 0.8, out=U)


def teach(U, NU, Mi, E, a, outcome, sc, VAL, p, arm):
    """One choice pulse. sc is the chosen cue's score before this update.

    Each synapse uses only its own KC activity a[i] and use count NU[i], its own Mi[i],
    and its compartment's dopamine 0.75 * err * VAL[j]. Arm 'off' changes nothing.
    Arm 'nope' uses the raw outcome as the error.
    """
    if arm == "off":
        return
    err = outcome if arm == "nope" else outcome - np.tanh(sc / p["S0"])
    weight_update(U, NU, Mi, E, a, 0.75 * err * VAL, p)


def delay_pulse(U, NU, Mi, E, a, outcome, VAL, p):
    """Background pulse during the delay: dopamine is the outcome itself."""
    weight_update(U, NU, Mi, E, a, 0.75 * outcome * VAL, p)


def simulate(mats, seed, arm, L1, L2, delay, pairs, passes, rec):
    p = dict(PARAMS)
    if arm in ("single", "plain"):
        p["n0"] = 0
    if arm == "plain":
        p["mnorm"] = 0
    keep = mats["types"] != "MBON22"
    KM = (mats["KM"][:, keep] > 0).astype(np.float32)
    VAL = mats["VAL"][keep]
    E = KM > 0
    Mi = np.maximum(E.sum(1), 1) if p["mnorm"] else 1.0
    PK = mats["PK"]
    T, K, bg = p["T"], p["k"], p["bg"]
    rng = np.random.default_rng(seed)
    U = np.zeros(KM.shape)
    NU = np.zeros(KM.shape[0])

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

    def pulse_teach(a, outcome, sc):
        teach(U, NU, Mi, E, a, outcome, sc, VAL, p, arm)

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
                a, sc, o = (Ar[i], sr, 1.) if ch else (Ap[i], sp, -1.)
                if arm == "swap":
                    o = -o
                if arm == "shuf":
                    o = rng.choice([1., -1.])
                rec({"type": "teach", "lesson": idx, "trial": trial, "pass": ps,
                     "pair": int(i), "chosen": "reward-cue" if ch else "punish-cue",
                     "outcome": float(o), "arm": arm})
                trial += 1
                pulse_teach(a, o, sc)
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
            delay_pulse(U, NU, Mi, E, a, o, VAL, p)
    afterdelay = [acc(x) for x in lessons]
    for i, v in enumerate(afterdelay):
        rec({"type": "eval", "phase": "after_delay", "lesson": i, "acc": float(v)})
    for l in range(L2):
        lesson(L1 + l)
    final = [acc(x) for x in lessons[:L1]]
    for i, v in enumerate(final):
        rec({"type": "eval", "phase": "final", "lesson": i, "acc": float(v)})
    # The quiet steps of sim.py are omitted: with g12 0 and cth 0 its step() changes
    # nothing and draws no rng, so the faded scores below equal sim.py's.
    faded = np.array([acc(x) for x in lessons])
    for i, v in enumerate(faded):
        rec({"type": "eval", "phase": "faded", "lesson": i, "acc": float(v)})

    acq, a1, ad, fi = np.array(acq), np.array(after1), np.array(afterdelay), np.array(final)
    r = dict(sat=(U[E] <= -0.79).mean(), u0mean=U[E].mean(), touched=(U[E] != 0).mean(),
             acq_min=acq.min(), acq_mean=acq.mean(),
             t1_maxdrop=(acq[:L1] - a1).max(), t1_mean=(acq[:L1] - a1).mean(),
             delay_mean=(acq[:L1] - ad).mean(),
             t2_maxdrop=(acq[:L1] - fi).max(), t2_mean=(acq[:L1] - fi).mean(),
             final_mean=fi.mean(),
             faded_min=faded.min(), faded_late_min=faded[L1:].min(),
             faded_maxdrop=(acq - faded).max(), faded_mean_drop=(acq - faded).mean())
    out = {k: float(v) for k, v in r.items()}
    out.update(acq=[float(x) for x in acq], after1=[float(x) for x in a1],
               afterdelay=[float(x) for x in ad], final=[float(x) for x in fi],
               faded=[float(x) for x in faded])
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
