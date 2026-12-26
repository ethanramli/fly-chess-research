"""Sparse consolidating memory runner (volume 2, chapters 3 and 5).

Single-store sparse memory: a KC x output weight matrix U, signed dopamine
per output compartment, pool scoring, no decay. Port of the sim.py
configuration: eta 0.005, T 0.05, S0 0.3, k 25, hom 1, signed 1, all 1,
pool 1, bg 0.1. Arms: full, off, swap, shuf, single, dense, nope.
Writes manifest.json, records.jsonl and summary.json into --out.
"""
import argparse
import csv
import hashlib
import json
import os
import re
import sys
import traceback
from datetime import datetime
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parents[3]
FULL = REPO / ".cache" / "full.npz"
ANN = REPO / ".cache" / "flywire-annotations-v2.1.0.tsv"
SCHEMA = REPO / "runs" / "engineered-memory-test-2026-11-07" / "engineered-memory-test-v8" / "cache-schema.json"
MATS = REPO / ".cache" / "sparse-memory-matrices.npz"
PLAN = "documentation/design/neural-learning/sparse-consolidating-memory.md"
ARMS = ("full", "off", "swap", "shuf", "single", "dense", "nope")
PARAMS = {"eta": 0.005, "T": 0.05, "S0": 0.3, "k": 25, "hom": 1, "signed": 1,
          "all": 1, "pool": 1, "bg": 0.1, "g12": 0}
G_SINGLE = 0.0002  # fast-only control: leak of the single store per step
CLIP = 0.8
MBON_RE = re.compile(r"MBON\d\d(-like)?")


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def local_update(U, active, D, eta, E):
    # Each synapse change uses only its presynaptic KC activity (active), its
    # output compartment dopamine (D) and its own value (U, via the clip).
    U += eta * np.outer(active, D) * E
    np.clip(U, -CLIP, CLIP, out=U)


def build(full_path=FULL):
    z = np.load(full_path)
    rid, ip, ix, sc = z["root_ids"], z["csr_indptr"], z["csr_indices"], z["syn_count"]
    pos = {int(r): i for i, r in enumerate(rid)}
    with open(SCHEMA, encoding="utf8") as f:
        kc = [pos[int(r)] for r in json.load(f)["kcRootIds"]]
    kc_pos = {k: i for i, k in enumerate(kc)}
    cls, typ = {}, {}
    with open(ANN, encoding="utf8") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            r = int(row["root_id"])
            cls[r] = row["cell_class"]
            typ[r] = row["hemibrain_type"] or row["cell_type"]
    # PK: ALPN (projection neuron) x KC synapse counts
    pns = sorted({int(ix[e]) for k in kc for e in range(ip[k], ip[k + 1])
                  if cls.get(int(rid[ix[e]])) == "ALPN"})
    pn_pos = {p: i for i, p in enumerate(pns)}
    PK = np.zeros((len(pns), len(kc)), np.float32)
    for k in kc:
        for e in range(ip[k], ip[k + 1]):
            j = int(ix[e])
            if j in pn_pos:
                PK[pn_pos[j], kc_pos[k]] += sc[e]
    # KMall: KC -> MBON-type synapses. Types merge as MBON15-like -> MBON15,
    # MBON17-like -> MBON17; combined labels such as "MBON25,MBON34" are not counted.
    mbon = {}
    for m in range(len(rid)):
        t = typ.get(int(rid[m]), "")
        if MBON_RE.fullmatch(t):
            mbon.setdefault(t[:6], []).append(m)
    types = sorted(mbon)
    KM = np.zeros((len(kc), len(types)), np.float32)
    PAM = np.zeros(len(types))
    PPL1 = np.zeros(len(types))
    for c, t in enumerate(types):
        for m in mbon[t]:
            for e in range(ip[m], ip[m + 1]):
                j = int(ix[e])
                if j in kc_pos:
                    KM[kc_pos[j], c] += sc[e]
                pre = typ.get(int(rid[j]), "")
                if pre.startswith("PAM"):
                    PAM[c] += sc[e]
                elif pre.startswith("PPL1"):
                    PPL1[c] += sc[e]
    VAL = np.where(PAM > PPL1, -1.0, 1.0)
    return dict(PK=PK, KM=KM, VAL=VAL, PAM=PAM, PPL1=PPL1, types=np.array(types))


def load_matrices():
    digest = sha256(FULL)
    if MATS.exists():
        z = np.load(MATS)
        if str(z["full_sha256"]) == digest:
            return {k: z[k] for k in ("PK", "KM", "VAL", "PAM", "PPL1", "types")}
    mats = build()
    np.savez(MATS, full_sha256=np.array(digest), **mats)
    return mats


def simulate(mats, seed, arm, L1, L2, delay, pairs, passes, rec):
    keep = mats["types"] != "MBON22"
    KM = mats["KM"][:, keep]
    VAL = mats["VAL"][keep]
    PK = mats["PK"]
    eta, T, S0, K = PARAMS["eta"], PARAMS["T"], PARAMS["S0"], PARAMS["k"]
    rng = np.random.default_rng(seed)
    E = KM > 0
    U = np.zeros(KM.shape)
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

    def dof(err):
        return 0.75 * err * VAL

    def step():
        if arm == "single":
            U.__isub__(G_SINGLE * U)

    def teach(a, outcome, sc):
        if arm == "off":
            return
        err = outcome - np.tanh(sc / S0) if arm != "nope" else outcome
        local_update(U, a, dof(err), eta, E)

    def acc(pair):
        s = score(pair[0]), score(pair[1])
        return np.mean((s[0] > s[1]) + 0.5 * (s[0] == s[1]))

    lessons, acq = [], []

    def lesson(idx):
        Ar, Ap = code(pairs), code(pairs)
        lessons.append((Ar, Ap))
        for ps in range(passes):
            for i in rng.permutation(pairs):
                sr, sp = score(Ar[i:i + 1])[0], score(Ap[i:i + 1])[0]
                pr = 1 / (1 + np.exp(-(sr - sp) / T))
                ch = rng.random() < pr
                a, sc, o = (Ar[i], sr, 1.) if ch else (Ap[i], sp, -1.)
                if arm == "swap":
                    o = -o
                if arm == "shuf":
                    o = rng.choice([1., -1.])
                rec({"lesson": idx, "pass": ps, "pair": int(i),
                     "chosen": "reward-cue" if ch else "punish-cue",
                     "score_reward": float(sr), "score_punish": float(sp),
                     "outcome": float(o), "arm": arm})
                teach(a, o, sc)
                step()
        acq.append(acc(lessons[-1]))
        rec({"type": "eval", "phase": "acquired", "lesson": idx, "acc": float(acq[-1])})

    for l in range(L1):
        lesson(l)
    after1 = [acc(x) for x in lessons]
    for i, v in enumerate(after1):
        rec({"type": "eval", "phase": "after_first_block", "lesson": i, "acc": float(v)})
    for t in range(delay):
        if rng.random() < PARAMS["bg"] and arm != "off":
            a = code(1)[0]
            o = rng.choice([1., -1.])
            local_update(U, a, dof(o), eta, E)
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
             final_mean=fi.mean())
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
        "status": "running", "pid": None, "argv": sys.argv,
        "start": datetime.now().isoformat(timespec="seconds"), "end": None,
        "code_sha256": sha256(__file__), "full_npz_sha256": sha256(FULL),
        "annotations_sha256": sha256(ANN), "params": PARAMS,
        "config": dict(seed=seed, arm=arm, L1=L1, L2=L2, delay=delay, pairs=pairs, passes=passes),
        "volume": "2", "chapters": "3 and 5", "plan": PLAN, "error": None,
    }
    manifest["pid"] = os.getpid()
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
    ap.add_argument("--L1", type=int, default=20)
    ap.add_argument("--L2", type=int, default=30)
    ap.add_argument("--delay", type=int, default=40000)
    ap.add_argument("--pairs", type=int, default=25)
    ap.add_argument("--passes", type=int, default=8)
    a = ap.parse_args(argv)
    s = run_arm(a.seed, a.arm, a.out, a.L1, a.L2, a.delay, a.pairs, a.passes)
    print({k: round(v, 3) for k, v in s.items() if isinstance(v, float)})


if __name__ == "__main__":
    main()
