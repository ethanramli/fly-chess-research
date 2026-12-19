#!/usr/bin/env python3
"""Stage readout for one relationship trace (rules: research/reports/relationship-trace/README.md).

Usage:
  python stage_readout.py --train TRACE_DIR_TRAIN --test TRACE_DIR_TEST --out OUT.json
                          [--resamples 10000] [--seed 20261219]

Each trace dir is written by trace_stages.mjs: rows.jsonl, eye-index.json, eye-{v2,gaze}.f32,
kc-{v2,gaze}.f32 and meta.json. Readers are fitted on training pairs only; test pairs are scored once.
"""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.optimize import minimize
from scipy.special import expit

VIEWS = ("v2", "gaze")
STAGES = ("eye", "kc", "sparse")
KC_DIM = 5177
SPARSE_K = 256
LAMS = (1e-4, 1e-3, 1e-2, 1e-1, 1.0)
FOLDS = 5
MIN_TEST_GAMES = 60
MIN_TRAIN_PAIRS = 200
SHUFFLE_LIMIT = 0.60  # mean accuracy over SHUFFLES label flips
SHUFFLES = 20
MARGIN = 0.05
CHANCE = 0.5


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def load_f32(path, dim):
    size = path.stat().st_size
    if size % (4 * dim):
        raise ValueError(f"{path}: {size} bytes is not a whole number of {dim}-float rows")
    return np.fromfile(path, dtype="<f4").reshape(-1, dim).astype(np.float64)


def load_trace(folder):
    d = Path(folder)
    eye_dim = len(json.loads((d / "eye-index.json").read_text(encoding="utf-8")))
    meta = json.loads((d / "meta.json").read_text(encoding="utf-8"))
    pairs = {}
    for line in (d / "rows.jsonl").read_text(encoding="utf-8").splitlines():
        if line.strip():
            r = json.loads(line)
            p = pairs.setdefault(r["pair"], {"game": str(r["gameId"]), "role": {}})
            p["role"][r["role"]] = r
    table = []
    for key, p in pairs.items():
        e = {"pair": key, "game": p["game"]}
        for role, short in (("good", "g"), ("bad", "b"), ("irrelevant", "i")):
            r = p["role"].get(role)
            e[short] = None if r is None or r.get("row") is None else int(r["row"])
            e["fen_" + short] = None if r is None else r.get("fen")
        table.append(e)
    mats = {}
    for v in VIEWS:
        eye = load_f32(d / f"eye-{v}.f32", eye_dim)
        kc = load_f32(d / f"kc-{v}.f32", KC_DIM)
        if len(eye) != len(kc):
            raise ValueError(f"{d}: eye-{v} has {len(eye)} rows, kc-{v} has {len(kc)}")
        mats[v] = {"eye": eye, "kc": kc}
    return {
        "dir": str(d),
        "meta_sha256": sha256_file(d / "meta.json"),
        "rows_sha256": sha256_file(d / "rows.jsonl"),
        "table": table,
        "mats": mats,
        "eye_dim": eye_dim,
        "meta": meta,
    }


def opponent_count(fen):
    """Non-king pieces of the colour not to move (the mover is the side to move in the FEN)."""
    board, side = fen.split()[:2]
    opp_is_black = side == "w"
    n = 0
    for ch in board:
        if ch.isalpha() and ch.islower() == opp_is_black and ch.lower() != "k":
            n += 1
    return n


def count_score(e):
    cg, cb = opponent_count(e["fen_g"]), opponent_count(e["fen_b"])
    return 1.0 if cg < cb else (0.5 if cg == cb else 0.0)


def train_rows(table):
    rows = set()
    for e in table:
        for k in ("g", "b"):
            if e[k] is not None:
                rows.add(e[k])
    return np.array(sorted(rows), dtype=int)


def sparse_code(X, mu, sd):
    Z = (X - mu) / sd
    if Z.shape[1] <= SPARSE_K:
        return Z
    idx = np.argpartition(-Z, SPARSE_K - 1, axis=1)[:, :SPARSE_K]
    out = np.zeros_like(Z)
    np.put_along_axis(out, idx, np.take_along_axis(Z, idx, axis=1), axis=1)
    return out


def stage_matrices(train, trace, v):
    """Eye, Kenyon and sparse matrices for one trace; sparse scaling uses training rows only."""
    rows = train_rows(train["table"])
    kc_train = train["mats"][v]["kc"][rows]
    mu = kc_train.mean(0)
    sd = kc_train.std(0)
    zero_sd = int((sd == 0).sum())
    sd = np.where(sd > 0, sd, 1.0)
    kc = trace["mats"][v]["kc"]
    return {"eye": trace["mats"][v]["eye"], "kc": kc, "sparse": sparse_code(kc, mu, sd)}, zero_sd


def fold_ids(games, seed):
    uniq = sorted(set(games))
    order = np.random.default_rng(seed).permutation(len(uniq))
    fold_of = {}
    for i, k in enumerate(order):
        fold_of[uniq[k]] = i % FOLDS
    return np.array([fold_of[g] for g in games])


def fit_pair_logit(Dpos, lam):
    """Logistic regression without intercept on both orientations of each pair (L2 penalty lam)."""
    X = np.vstack([Dpos, -Dpos])
    y = np.r_[np.ones(len(Dpos)), np.zeros(len(Dpos))]
    n, d = X.shape

    def obj(w):
        z = X @ w
        p = expit(z)
        loss = np.mean(np.logaddexp(0, z) - y * z) + lam * np.dot(w, w)
        grad = X.T @ (p - y) / n + 2 * lam * w
        return loss, grad

    r = minimize(obj, np.zeros(d), jac=True, method="L-BFGS-B", options={"maxiter": 500})
    return r.x


def choose_lam(Dpos, folds):
    best = None
    for lam in LAMS:
        correct = []
        for f in range(FOLDS):
            tr = folds != f
            te = ~tr
            if tr.sum() == 0 or te.sum() == 0:
                continue
            w = fit_pair_logit(Dpos[tr], lam)
            correct.append((Dpos[te] @ w) > 0)
        acc = float(np.concatenate(correct).mean())
        if best is None or acc > best[1]:
            best = (lam, acc)
    return best


def fit_reader(D, games, seed, sign=None):
    s = np.ones(len(D)) if sign is None else sign
    Dp = D * s[:, None]
    lam, cv = choose_lam(Dp, fold_ids(games, seed))
    return {"lam": lam, "cv": cv, "w": fit_pair_logit(Dp, lam), "m": Dp.mean(0)}


def diffs(F, pairs, a, b):
    return F[[e[a] for e in pairs]] - F[[e[b] for e in pairs]]


def relevance(F, pairs):
    ratios, n_inf, n_nan = [], 0, 0
    for e in pairs:
        num = np.linalg.norm(F[e["g"]] - F[e["b"]])
        den = np.linalg.norm(F[e["g"]] - F[e["i"]])
        if den == 0:
            if num == 0:
                n_nan += 1
            else:
                n_inf += 1
                ratios.append(np.inf)
            continue
        ratios.append(num / den)
    med = float(np.median(ratios)) if ratios else None
    return {"median": med, "n": len(ratios), "n_inf": n_inf, "n_nan": n_nan}


def stage_fit(F_tr, F_te, tr_gb, te_gb, te_irr, seed):
    sd = F_tr[[e["g"] for e in tr_gb] + [e["b"] for e in tr_gb]].std(0)
    zero_sd = int((sd == 0).sum())
    sd = np.where(sd > 0, sd, 1.0)
    Dtr = diffs(F_tr, tr_gb, "g", "b") / sd
    Dte = diffs(F_te, te_gb, "g", "b") / sd
    games_tr = [e["game"] for e in tr_gb]
    main = fit_reader(Dtr, games_tr, seed)
    # One random flip can line up with the signal by chance (accuracy near 0.1 or 0.9), so the control
    # averages SHUFFLES flips at the main penalty; each pair's value is the share of flips that call it right.
    rng = np.random.default_rng(seed + 1)
    shuf_votes = np.zeros(len(Dte))
    for _ in range(SHUFFLES):
        flip = np.where(rng.random(len(Dtr)) < 0.5, -1.0, 1.0)
        shuf_votes += Dte @ fit_pair_logit(Dtr * flip[:, None], main["lam"]) > 0
    shuf = {"lam": main["lam"], "cv": None}
    return {
        "zero_sd_cells": zero_sd,
        "visible_frac": float(np.mean(np.any(diffs(F_te, te_gb, "g", "b") != 0, axis=1))),
        "relevance": relevance(F_te, te_irr),
        "lam": main["lam"],
        "cv_acc": main["cv"],
        "shuffled_lam": shuf["lam"],
        "shuffled_cv_acc": shuf["cv"],
        "vectors": {
            "logit": (Dte @ main["w"] > 0).astype(float),
            "classmean": (Dte @ main["m"] > 0).astype(float),
            "shuffled": shuf_votes / SHUFFLES,
        },
    }


def bootstrap_plan(games, resamples, seed):
    uniq = sorted(set(games))
    index = {g: i for i, g in enumerate(uniq)}
    gi = np.array([index[g] for g in games], dtype=int)
    G = len(uniq)
    draws = np.random.default_rng(seed).integers(0, G, size=(resamples, G))
    flat = (np.arange(resamples)[:, None] * G + draws).ravel()
    C = np.bincount(flat, minlength=resamples * G).reshape(resamples, G).astype(float)
    return gi, C, G


def boot_acc(vec, plan):
    gi, C, G = plan
    S = np.bincount(gi, weights=vec, minlength=G)
    N = np.bincount(gi, minlength=G).astype(float)
    return (C @ S) / (C @ N)


def summary(point, boot):
    return {
        "point": float(point),
        "boot_mean": float(boot.mean()),
        "lo": float(np.percentile(boot, 2.5)),
        "hi": float(np.percentile(boot, 97.5)),
    }


def decide(view_res, test_games, train_pairs):
    st = view_res["stages"]
    eye, kc, sp = st["eye"], st["kc"], st["sparse"]
    shuf_max = max(st[s]["logit"]["shuffled_point"] for s in STAGES)
    reasons = []
    if test_games < MIN_TEST_GAMES:
        reasons.append(f"test games {test_games} < {MIN_TEST_GAMES}")
    if train_pairs < MIN_TRAIN_PAIRS:
        reasons.append(f"train pairs {train_pairs} < {MIN_TRAIN_PAIRS}")
    if shuf_max > SHUFFLE_LIMIT:
        reasons.append(f"shuffled accuracy {shuf_max:.3f} > {SHUFFLE_LIMIT}")
    dk = view_res["diffs"]["eye_minus_kc.logit"]
    ds = view_res["diffs"]["kc_minus_sparse.logit"]
    cm_eye_gt_kc = eye["classmean"]["point"] > kc["classmean"]["point"]
    cm_kc_gt_sp = kc["classmean"]["point"] > sp["classmean"]["point"]
    wiring = (eye["logit"]["lo"] > CHANCE and dk["point"] >= MARGIN and dk["lo"] > 0 and cm_eye_gt_kc)
    cut = (kc["logit"]["lo"] > CHANCE and ds["point"] >= MARGIN and ds["lo"] > 0 and cm_kc_gt_sp)
    if eye["logit"]["lo"] <= CHANCE:
        branch = "never visible"
    elif wiring:
        branch = "lost in the wiring"
    elif cut:
        branch = "lost in the cut"
    else:
        branch = "survives"
    flags = [name for name, on in (("wiring", wiring), ("cut", cut)) if on]
    out = {"branch": branch, "flags": flags, "inconclusive_reasons": reasons}
    if reasons:
        out["would_be"] = branch
        out["branch"] = "inconclusive"
    return out


def run(train_dir, test_dir, resamples, seed):
    train = load_trace(train_dir)
    test = load_trace(test_dir)
    tr_gb = [e for e in train["table"] if e["g"] is not None and e["b"] is not None]
    te_gb = [e for e in test["table"] if e["g"] is not None and e["b"] is not None]
    te_irr = [e for e in te_gb if e["i"] is not None]
    if not te_gb:
        raise ValueError("no test pairs with both good and bad rows")
    te_games = [e["game"] for e in te_gb]

    vec = {"count": np.array([count_score(e) for e in te_gb])}
    stage_out = {}
    zero_sd_cells = {}
    for v in VIEWS:
        Ftr, _ = stage_matrices(train, train, v)
        Fte, _ = stage_matrices(train, test, v)
        for st in STAGES:
            r = stage_fit(Ftr[st], Fte[st], tr_gb, te_gb, te_irr, seed)
            for k, c in r["vectors"].items():
                vec[f"{v}.{st}.{k}"] = c
            stage_out[(v, st)] = r
            zero_sd_cells[f"{v}.{st}"] = r["zero_sd_cells"]

    plan = bootstrap_plan(te_games, resamples, seed)
    boot = {k: boot_acc(c, plan) for k, c in vec.items()}
    point = {k: float(c.mean()) for k, c in vec.items()}

    views = {}
    for v in VIEWS:
        vr = {"stages": {}, "diffs": {}}
        for st in STAGES:
            r = stage_out[(v, st)]
            vr["stages"][st] = {
                "visible": r["visible_frac"],
                "relevance": r["relevance"],
                "zero_sd_cells": r["zero_sd_cells"],
                "logit": {"lam": r["lam"], "cv_acc": r["cv_acc"], **summary(point[f"{v}.{st}.logit"], boot[f"{v}.{st}.logit"])},
                "classmean": summary(point[f"{v}.{st}.classmean"], boot[f"{v}.{st}.classmean"]),
                "shuffled": {"lam": r["shuffled_lam"], "cv_acc": r["shuffled_cv_acc"], **summary(point[f"{v}.{st}.shuffled"], boot[f"{v}.{st}.shuffled"])},
            }
            vr["stages"][st]["logit"]["shuffled_point"] = point[f"{v}.{st}.shuffled"]
        for a, b in (("eye", "kc"), ("kc", "sparse")):
            for k in ("logit", "classmean"):
                ka, kb = f"{v}.{a}.{k}", f"{v}.{b}.{k}"
                vr["diffs"][f"{a}_minus_{b}.{k}"] = summary(point[ka] - point[kb], boot[ka] - boot[kb])
        views[v] = vr

    gaze_minus_v2 = {}
    for st in STAGES:
        gaze_minus_v2[st] = {}
        for k in ("logit", "classmean"):
            ka, kb = f"gaze.{st}.{k}", f"v2.{st}.{k}"
            gaze_minus_v2[st][k] = summary(point[ka] - point[kb], boot[ka] - boot[kb])

    for v in VIEWS:
        views[v]["branch"] = decide(
            {"stages": {st: {k: {**views[v]["stages"][st][k]} if k != "relevance" else None for k in ("logit", "classmean", "shuffled")} for st in STAGES},
             "diffs": views[v]["diffs"]},
            len(set(te_games)), len(tr_gb))
        for st in STAGES:
            views[v]["stages"][st]["logit"].pop("shuffled_point", None)

    count_res = summary(point["count"], boot["count"])
    result = {
        "script": {"path": str(Path(__file__).resolve()), "sha256": sha256_file(Path(__file__).resolve())},
        "inputs": {
            "train": {"dir": train["dir"], "meta_sha256": train["meta_sha256"], "rows_sha256": train["rows_sha256"]},
            "test": {"dir": test["dir"], "meta_sha256": test["meta_sha256"], "rows_sha256": test["rows_sha256"]},
        },
        "seed": seed,
        "resamples": resamples,
        "counts": {
            "train_pairs_gb": len(tr_gb),
            "train_games": len({e["game"] for e in tr_gb}),
            "test_pairs_gb": len(te_gb),
            "test_games": len(set(te_games)),
            "test_irrelevant_missing": len(te_gb) - len(te_irr),
            "test_pairs_total": len(test["table"]),
        },
        "count_reader": count_res,
        "zero_sd_cells": zero_sd_cells,
        "views": views,
        "gaze_minus_v2": gaze_minus_v2,
    }
    return result


def print_table(result):
    print(f"train pairs {result['counts']['train_pairs_gb']}  test pairs {result['counts']['test_pairs_gb']}  "
          f"test games {result['counts']['test_games']}  irrelevant missing {result['counts']['test_irrelevant_missing']}")
    print(f"count reader {result['count_reader']['point']:.3f} [{result['count_reader']['lo']:.3f}, {result['count_reader']['hi']:.3f}]")
    print(f"{'view':5} {'stage':7} {'visible':>7} {'relMed':>7} {'inf':>4} {'logit':>6} {'[lo,hi]':>15} {'lam':>7} {'classm':>6} {'shuf':>6}")
    for v in VIEWS:
        for st in STAGES:
            s = result["views"][v]["stages"][st]
            rel = s["relevance"]["median"]
            print(f"{v:5} {st:7} {s['visible']:7.3f} {rel if rel is None else round(rel, 3)!s:>7} {s['relevance']['n_inf']:4d} "
                  f"{s['logit']['point']:6.3f} [{s['logit']['lo']:.3f},{s['logit']['hi']:.3f}] {s['logit']['lam']:7.0e} "
                  f"{s['classmean']['point']:6.3f} {s['shuffled']['point']:6.3f}")
    for v in VIEWS:
        b = result["views"][v]["branch"]
        print(f"{v} branch: {b['branch']} flags={b['flags']} reasons={b['inconclusive_reasons']}")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--train", required=True)
    ap.add_argument("--test", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--resamples", type=int, default=10000)
    ap.add_argument("--seed", type=int, default=20261219)
    args = ap.parse_args(argv)
    result = run(args.train, args.test, args.resamples, args.seed)
    Path(args.out).write_text(json.dumps(result, indent=2), encoding="utf-8")
    print_table(result)


if __name__ == "__main__":
    main()
