#!/usr/bin/env python3
"""Equal-count check for the relationship trace (rules: research/reports/relationship-trace/README.md#equal-count-check).

Usage:
  python equal_count_readout.py --train TRACE_DIR_TRAIN --test TRACE_DIR_TEST --out OUT.json
                                [--resamples 10000] [--seed 20261219]

Fits the stage readers exactly as stage_readout.py does, then scores only the test pairs whose two
boards hold the same number of opponent pieces, where the count reader scores 0.5.
"""
import argparse
import json
from pathlib import Path

import numpy as np

import stage_readout as sr

MIN_GAMES = 30


def reading(stages):
    if stages["eye"]["lo"] > sr.CHANCE and stages["kc"]["lo"] > sr.CHANCE:
        return "beyond the count"
    return "count not ruled out"


def run(train_dir, test_dir, resamples, seed):
    train, test = sr.load_trace(train_dir), sr.load_trace(test_dir)
    tr_gb = [e for e in train["table"] if e["g"] is not None and e["b"] is not None]
    te_gb = [e for e in test["table"] if e["g"] is not None and e["b"] is not None]
    te_irr = [e for e in te_gb if e["i"] is not None]
    mask = np.array([sr.count_score(e) == 0.5 for e in te_gb])
    games = [e["game"] for e, m in zip(te_gb, mask) if m]
    plan = sr.bootstrap_plan(games, resamples, seed)
    views = {}
    for v in sr.VIEWS:
        Ftr, _ = sr.stage_matrices(train, train, v)
        Fte, _ = sr.stage_matrices(train, test, v)
        stages = {}
        for st in sr.STAGES:
            r = sr.stage_fit(Ftr[st], Fte[st], tr_gb, te_gb, te_irr, seed)
            stages[st] = {k: sr.summary(r["vectors"][k][mask].mean(), sr.boot_acc(r["vectors"][k][mask], plan))
                          for k in ("logit", "classmean", "shuffled")}
            stages[st]["lam"] = r["lam"]
        views[v] = {"stages": {st: stages[st]["logit"] | {"classmean": stages[st]["classmean"]["point"],
                                                          "shuffled": stages[st]["shuffled"]["point"],
                                                          "lam": stages[st]["lam"]} for st in sr.STAGES},
                    "reading": "inconclusive" if len(set(games)) < MIN_GAMES else reading({st: stages[st]["logit"] for st in sr.STAGES})}
    return {
        "script": {"path": str(Path(__file__).resolve()), "sha256": sr.sha256_file(Path(__file__).resolve())},
        "inputs": {"train": train["dir"], "test": test["dir"], "test_rows_sha256": test["rows_sha256"]},
        "seed": seed, "resamples": resamples,
        "counts": {"test_pairs": int(mask.sum()), "test_games": len(set(games)), "all_test_pairs": len(te_gb)},
        "views": views,
    }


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
    print(f"pairs {result['counts']['test_pairs']}  games {result['counts']['test_games']}")
    for v, vr in result["views"].items():
        for st, s in vr["stages"].items():
            print(f"{v:5} {st:7} logit {s['point']:.3f} [{s['lo']:.3f},{s['hi']:.3f}]  classm {s['classmean']:.3f}  shuf {s['shuffled']:.3f}")
        print(f"{v} reading: {vr['reading']}")


if __name__ == "__main__":
    main()
