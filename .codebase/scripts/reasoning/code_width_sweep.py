#!/usr/bin/env python3
"""Code-width sweep for the relationship trace (rules: research/reports/relationship-trace/README.md#code-width-sweep).

Usage:
  python code_width_sweep.py --train TRACE_DIR_TRAIN --test TRACE_DIR_TEST --out OUT.json
                             [--resamples 10000] [--seed 20261219]

Builds top-k Kenyon codes (graded and on/off) with the sparse stage's training-board scaling, fits the
stage readers per code and scores all test pairs and the equal-count pairs.
"""
import argparse
import json
from pathlib import Path

import numpy as np

import stage_readout as sr

WIDTHS = (256, 512, 1024, 2048)
MIN_EQUAL_LO = 0.60
MAX_GAP = 0.05


def top_k(Z, k, form):
    idx = np.argpartition(-Z, k - 1, axis=1)[:, :k]
    out = np.zeros_like(Z)
    np.put_along_axis(out, idx, np.take_along_axis(Z, idx, axis=1) if form == "graded" else 1.0, axis=1)
    return out


def scaled_kc(train, trace, v):
    rows = sr.train_rows(train["table"])
    kc_train = train["mats"][v]["kc"][rows]
    mu, sd = kc_train.mean(0), kc_train.std(0)
    return (trace["mats"][v]["kc"] - mu) / np.where(sd > 0, sd, 1.0)


def shared_share(C, pairs):
    on = C != 0
    return float(np.median([(on[e["g"]] & on[e["b"]]).sum() / max(on[e["g"]].sum(), 1) for e in pairs]))


def choose(result):
    g = result["views"]["gaze"]
    kc_all = g["kc"]["all"]["point"]
    for form in ("onoff", "graded"):
        for k in WIDTHS:
            c = g[f"{form}-{k}"]
            if c["equal"]["lo"] > MIN_EQUAL_LO and c["all"]["point"] >= kc_all - MAX_GAP:
                return f"{form}-{k}"
    return None


def run(train_dir, test_dir, resamples, seed):
    train, test = sr.load_trace(train_dir), sr.load_trace(test_dir)
    tr_gb = [e for e in train["table"] if e["g"] is not None and e["b"] is not None]
    te_gb = [e for e in test["table"] if e["g"] is not None and e["b"] is not None]
    te_irr = [e for e in te_gb if e["i"] is not None]
    eq = np.array([sr.count_score(e) == 0.5 for e in te_gb])
    games = np.array([e["game"] for e in te_gb])
    plan_all = sr.bootstrap_plan(list(games), resamples, seed)
    plan_eq = sr.bootstrap_plan(list(games[eq]), resamples, seed)
    views = {}
    for v in sr.VIEWS:
        Ztr, Zte = scaled_kc(train, train, v), scaled_kc(train, test, v)
        codes = {"kc": (train["mats"][v]["kc"], test["mats"][v]["kc"])}
        for form in ("graded", "onoff"):
            for k in WIDTHS:
                codes[f"{form}-{k}"] = (top_k(Ztr, k, form), top_k(Zte, k, form))
        views[v] = {}
        for name, (Ftr, Fte) in codes.items():
            r = sr.stage_fit(Ftr, Fte, tr_gb, te_gb, te_irr, seed)
            lg, cm = r["vectors"]["logit"], r["vectors"]["classmean"]
            views[v][name] = {
                "lam": r["lam"],
                "all": sr.summary(lg.mean(), sr.boot_acc(lg, plan_all)),
                "equal": sr.summary(lg[eq].mean(), sr.boot_acc(lg[eq], plan_eq)),
                "classmean_all": float(cm.mean()),
                "classmean_equal": float(cm[eq].mean()),
                "shuffled_all": float(r["vectors"]["shuffled"].mean()),
                "pair_shared_share": None if name == "kc" else shared_share(Fte, te_gb),
            }
            print(f"{v:5} {name:12} all {lg.mean():.3f}  equal {lg[eq].mean():.3f}", flush=True)
    result = {
        "script": {"path": str(Path(__file__).resolve()), "sha256": sr.sha256_file(Path(__file__).resolve())},
        "inputs": {"train": train["dir"], "test": test["dir"], "test_rows_sha256": test["rows_sha256"]},
        "seed": seed, "resamples": resamples,
        "counts": {"test_pairs": len(te_gb), "equal_pairs": int(eq.sum()), "equal_games": len(set(games[eq]))},
        "views": views,
    }
    result["choice"] = choose(result)
    return result


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--train", required=True)
    ap.add_argument("--test", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--resamples", type=int, default=10000)
    ap.add_argument("--seed", type=int, default=20261219)
    a = ap.parse_args(argv)
    out = Path(a.out)
    if out.exists():
        raise SystemExit(f"{out} exists; refusing to overwrite")
    result = run(a.train, a.test, a.resamples, a.seed)
    out.write_text(json.dumps(result, indent=1), encoding="utf-8")
    print(f"choice: {result['choice']}")


if __name__ == "__main__":
    main()
