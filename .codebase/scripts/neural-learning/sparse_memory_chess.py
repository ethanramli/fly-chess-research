"""Sparse consolidating memory on chess positions (volume 2, chapters 3 and 5).

Port of the chess prototype onto sparse_memory.py. Each legal move of a board is
one KC code from the engineered-memory-test-v8 cache. The KC x output matrix U
scores the moves; a teacher gives signed dopamine from the certificate category
of the move the model chose. Families are fixed by game, independent of the seed.
Writes manifest.json, records.jsonl, families.json and summary.json into --out.
"""
import argparse
import json
import os
import sys
from collections import OrderedDict
from datetime import datetime
from pathlib import Path
import traceback

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sparse_memory as sm  # noqa: E402

DEFAULT_DATA = sm.REPO / "runs" / "engineered-memory-test-2026-11-07" / "engineered-memory-test-v8"
DATA = (sm.REPO / os.environ["CHESS_DATA"]).resolve() if os.environ.get("CHESS_DATA") else DEFAULT_DATA
KC_N = 5177
ARMS = sm.ARMS
SPLIT_SEED = 2026
TUNE_MIN, TEST_MIN = 60, 400
LESSON_BOARDS = 20
MAX_LESSONS = {"test": 20, "tune": 3}
LEAK = 0.0002
PULSE_P = 0.1
PULSE = 0.75
SCORE_SCALE = 6
CAT_OUTCOME = {"safe": 1.0, "unsafe": -1.0, "quiet": -1.0}  # unknown or missing: None


def kc_cache_sha256(path):
    # Cache keyed by file size and mtime, so the 430 MB hash runs once per file version.
    st = path.stat()
    key = f"{st.st_size} {st.st_mtime_ns}"
    tag = "v8" if path.parent == DEFAULT_DATA else path.parent.name
    cache = sm.REPO / ".cache" / f"kc-cache-{tag}.sha256"
    if cache.exists():
        lines = cache.read_text(encoding="utf8").split("\n")
        if len(lines) >= 2 and lines[0] == key:
            return lines[1]
    digest = sm.sha256(path)
    cache.parent.mkdir(exist_ok=True)
    cache.write_text(f"{key}\n{digest}\n", encoding="utf8")
    return digest


def load_data():
    rows = json.loads((DATA / "keys.json").read_text(encoding="utf8"))["rows"]
    assert rows[0] == "blank"
    X = np.memmap(DATA / "kc-cache.f32", dtype="<f4", mode="r", shape=(len(rows), KC_N))
    cert = {}
    with open(DATA / "certificates.jsonl", encoding="utf8") as f:
        for line in f:
            o = json.loads(line)
            if "uci" in o:
                cert[(o["id"], o["uci"])] = (o["category"], o.get("certificateSha256"))
    boards = OrderedDict()  # board -> [(cache row, uci)]
    for i in range(1, len(rows)):
        board, _, uci = rows[i].partition("|")
        boards.setdefault(board, []).append((i, uci))
    return X, boards, cert


def make_families(boards, test_min=None):
    # Whole games go to one family. Games are shuffled with a fixed seed.
    tm = TEST_MIN if test_min is None else test_min
    games = OrderedDict()
    for b in boards:
        games.setdefault(b.split(":")[0], []).append(b)
    names = sorted(games)
    np.random.default_rng(SPLIT_SEED).shuffle(names)
    fam, walk, counts = {}, [], {"tune": 0, "test": 0, "delay": 0}
    for g in names:
        f = "tune" if counts["tune"] < TUNE_MIN else "test" if counts["test"] < tm else "delay"
        for b in games[g]:
            fam[b] = f
            counts[f] += 1
            walk.append(b)
    return fam, walk, counts


def centred(X, rows):
    A = np.asarray(X[rows], dtype=np.float64)
    return A - A.mean(0)


def build_codes(X, boards, k, hom, dense):
    # Board-centred rows; hom z-scores every KC column over all boards' rows.
    n, s1 = 0, np.zeros(KC_N)
    for mv in boards.values():
        s1 += centred(X, [i for i, _ in mv]).sum(0)
        n += len(mv)
    mu = s1 / n
    sd = np.ones(KC_N)
    if hom:
        ss = np.zeros(KC_N)
        for mv in boards.values():
            ss += ((centred(X, [i for i, _ in mv]) - mu) ** 2).sum(0)
        sd = np.sqrt(ss / n) + 1e-9
    codes = {}
    for b, mv in boards.items():
        D = centred(X, [i for i, _ in mv])
        if hom:
            D = (D - mu) / sd
        if dense:
            codes[b] = (D > 0).astype(np.uint8)
        else:
            C = np.zeros(D.shape, np.uint8)
            np.put_along_axis(C, np.argsort(-D, 1)[:, :k], 1, 1)
            codes[b] = C
    return codes


def shuffled_categories(cats, rng):
    # Fixed per-board permutation of the category list; keeps each board's counts.
    return {b: [c[p] for p in rng.permutation(len(c))] for b, c in cats.items()}


def leak(U):
    U -= LEAK * U


def simulate(seed, arm, hp, KM, VAL, B, lessons, pool, L1, L2, delay_steps, passes, rec):
    rng = np.random.default_rng(seed)
    E = KM > 0
    U = np.zeros(KM.shape)
    eta, T, S0 = hp["eta"], hp["T"], hp["S0"]
    used = shuffled_categories(B["cats"], rng) if arm == "shuf" else B["cats"]

    def score(b):
        C = B["codes"][b].astype(np.float64)
        w = np.clip(1 + U, 0.2, 1.8)
        num = C @ (KM * w)
        den = C @ KM
        return ((num - den) @ VAL) / np.maximum(den.sum(1), 1e-9) * SCORE_SCALE

    def acc(b):
        s = score(b)
        best = s == s.max()
        return float(np.mean(B["safe"][b][best]))

    def lesson_acc(idx):
        return float(np.mean([acc(b) for b in lessons[idx]]))

    def trial(idx, ps, b):
        s = score(b)
        pr = np.exp((s - s.max()) / T)
        pr /= pr.sum()
        j = int(rng.choice(len(s), p=pr))
        c_true, c_used = B["cats"][b][j], used[b][j]
        o = CAT_OUTCOME.get(c_used)
        if o is not None and arm == "swap":
            o = -o
        if o is not None and arm != "off":
            err = o if arm == "nope" else o - np.tanh(s[j] / S0)
            sm.local_update(U, B["codes"][b][j].astype(np.float64), 0.75 * err * VAL, eta, E)
        if arm == "single":
            leak(U)
        rec({"type": "trial", "lesson": idx, "pass": ps, "board": b,
             "chosen": B["uci"][b][j], "chosen_rank_unaided": int(np.sum(s > s[j])),
             "top_uci": B["uci"][b][int(np.argmax(s))], "n_moves": len(s),
             "scores": [round(float(x), 5) for x in s],
             "category_true": c_true, "category_used": c_used, "outcome": o,
             "certificateSha256": B["certs"][b][j], "arm": arm})

    acq = []

    def lesson(idx):
        for ps in range(passes):
            for i in rng.permutation(len(lessons[idx])):
                trial(idx, ps, lessons[idx][i])
        acq.append(lesson_acc(idx))
        rec({"type": "eval", "phase": "acquired", "lesson": idx, "acc": acq[-1]})
        print(f"lesson {idx + 1} acquired {acq[-1]:.3f}", flush=True)

    def delay():
        if arm == "off":
            return
        for _ in range(delay_steps):
            b = pool[rng.integers(len(pool))]
            j = int(rng.integers(len(B["uci"][b])))
            if rng.random() < PULSE_P:
                o = float(rng.choice([1.0, -1.0]))
                sm.local_update(U, B["codes"][b][j].astype(np.float64), PULSE * o * VAL, eta, E)
            if arm == "single":
                leak(U)

    for l in range(L1):
        lesson(l)
    after1 = [lesson_acc(i) for i in range(L1)]
    for i, v in enumerate(after1):
        rec({"type": "eval", "phase": "after_first_block", "lesson": i, "acc": v})
    delay()
    afterdelay = [lesson_acc(i) for i in range(L1)]
    for i, v in enumerate(afterdelay):
        rec({"type": "eval", "phase": "after_delay", "lesson": i, "acc": v})
    for l in range(L1, L1 + L2):
        lesson(l)
    final = [lesson_acc(i) for i in range(L1)]
    for i, v in enumerate(final):
        rec({"type": "eval", "phase": "final", "lesson": i, "acc": v})

    a, a1, ad, fi = np.array(acq), np.array(after1), np.array(afterdelay), np.array(final)
    base = a[:L1]
    r = dict(acq_min=a.min(), acq_mean=a.mean(),
             t1_maxdrop=(base - a1).max(), t1_mean=(base - a1).mean(),
             delay_mean=(base - ad).mean(),
             t2_maxdrop=(base - fi).max(), t2_mean=(base - fi).mean(),
             final_mean=fi.mean())
    out = {k: float(v) for k, v in r.items()}
    out.update(acq=[float(x) for x in a], after1=[float(x) for x in a1],
               afterdelay=[float(x) for x in ad], final=[float(x) for x in fi])
    return out


def run_arm(seed, arm, out, family="test", L1=10, L2=10, delay=-1, passes=40,
            eta=0.05, T=0.05, S0=0.3, k=25, hom=1):
    if arm not in ARMS:
        raise ValueError(f"arm must be one of {ARMS}")
    if family not in MAX_LESSONS:
        raise ValueError(f"family must be one of {tuple(MAX_LESSONS)}")
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    if family == "tune":
        L2, delay = 0, 0
    elif delay < 0:
        delay = 10 * L1 * passes * LESSON_BOARDS
    hp = dict(eta=eta, T=T, S0=S0, k=k, hom=hom)
    params = dict(hp, leak=LEAK, pulse_p=PULSE_P, pulse=PULSE, clip=sm.CLIP,
                  split_seed=SPLIT_SEED, tune_min=TUNE_MIN, test_min=TEST_MIN,
                  lesson_boards=LESSON_BOARDS)
    manifest_path = out / "manifest.json"
    manifest = {
        "status": "running", "pid": None, "argv": sys.argv,
        "start": datetime.now().isoformat(timespec="seconds"), "end": None,
        "code_sha256": sm.sha256(__file__), "full_npz_sha256": sm.sha256(sm.FULL),
        "annotations_sha256": sm.sha256(sm.ANN),
        "kc_cache_sha256": kc_cache_sha256(DATA / "kc-cache.f32"),
        "keys_sha256": sm.sha256(DATA / "keys.json"),
        "certificates_sha256": sm.sha256(DATA / "certificates.jsonl"),
        "params": params,
        "config": dict(seed=seed, arm=arm, family=family, L1=L1, L2=L2, delay=delay, passes=passes),
        "volume": "2", "chapters": "3 and 5", "plan": sm.PLAN, "error": None,
    }
    manifest["pid"] = os.getpid()
    manifest_path.write_text(json.dumps(manifest, indent=2), encoding="utf8")
    try:
        m = sm.load_matrices()
        keep = m["types"] != "MBON22"
        KM = m["KM"][:, keep].astype(np.float64)
        VAL = m["VAL"][keep].astype(np.float64)
        X, boards, cert = load_data()
        fam, walk, counts = make_families(boards)
        fam = {b: fam[b] for b in boards}
        (out / "families.json").write_text(json.dumps(fam, indent=1), encoding="utf8")
        print("families", counts, flush=True)
        B = {"codes": build_codes(X, boards, k, hom, arm == "dense"),
             "uci": {}, "cats": {}, "certs": {}, "safe": {}}
        for b, mv in boards.items():
            ents = [cert.get((b, u)) for _, u in mv]
            B["uci"][b] = [u for _, u in mv]
            B["cats"][b] = [e[0] if e else None for e in ents]
            B["certs"][b] = [e[1] if e else None for e in ents]
            B["safe"][b] = np.array([c == "safe" for c in B["cats"][b]])
        fl = [b for b in walk if fam[b] == family]
        n = min(len(fl) // LESSON_BOARDS, MAX_LESSONS[family])
        lessons = [fl[i * LESSON_BOARDS:(i + 1) * LESSON_BOARDS] for i in range(n)]
        L1 = min(L1, n)
        L2 = min(L2, n - L1)
        pool = [b for b in walk if fam[b] == "delay"]
        with open(out / "records.jsonl", "w", encoding="utf8") as rf:
            def rec(d):
                rf.write(json.dumps(d) + "\n")
            res = simulate(seed, arm, hp, KM, VAL, B, lessons, pool, L1, L2, delay, passes, rec)
        summary = dict(res, seed=seed, arm=arm, family=family,
                       params=dict(params, L1=L1, L2=L2, delay=delay, passes=passes,
                                   n_lessons=n, family_counts=dict(counts)))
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
    ap.add_argument("--family", default="test", choices=tuple(MAX_LESSONS))
    ap.add_argument("--L1", type=int, default=10)
    ap.add_argument("--L2", type=int, default=10)
    ap.add_argument("--delay", type=int, default=-1, help="-1 means 10*L1*passes*20")
    ap.add_argument("--passes", type=int, default=40)
    ap.add_argument("--eta", type=float, default=0.05)
    ap.add_argument("--T", type=float, default=0.05)
    ap.add_argument("--S0", type=float, default=0.3)
    ap.add_argument("--k", type=int, default=25)
    ap.add_argument("--hom", type=int, default=1)
    a = ap.parse_args(argv)
    s = run_arm(a.seed, a.arm, a.out, a.family, a.L1, a.L2, a.delay, a.passes,
                a.eta, a.T, a.S0, a.k, a.hom)
    print({k: round(v, 3) for k, v in s.items() if isinstance(v, float)})


if __name__ == "__main__":
    main()
