#!/usr/bin/env python3
"""Control-wiring readout (rules: research/reports/control-wiring-readout/README.md).

Usage:
  python compare_wiring_readout.py --real-train DIR --real-test DIR --control-train DIR --control-test DIR --out OUT.json
                                   [--resamples 10000] [--seed 20261219]

Fits the stage readers of stage_readout.py on each wiring's training trace, scores the same test pairs, and
reports control minus real per view and stage, on all pairs and on equal-count pairs, by paired game bootstrap.
"""
import argparse
import json
from pathlib import Path

import numpy as np

import stage_readout as sr


def vectors(train_dir, test_dir, seed):
    train, test = sr.load_trace(train_dir), sr.load_trace(test_dir)
    tr_gb = [e for e in train["table"] if e["g"] is not None and e["b"] is not None]
    te_gb = [e for e in test["table"] if e["g"] is not None and e["b"] is not None]
    te_irr = [e for e in te_gb if e["i"] is not None]
    out = {}
    for v in sr.VIEWS:
        Ftr, _ = sr.stage_matrices(train, train, v)
        Fte, _ = sr.stage_matrices(train, test, v)
        for st in sr.STAGES:
            out[(v, st)] = sr.stage_fit(Ftr[st], Fte[st], tr_gb, te_gb, te_irr, seed)["vectors"]["logit"]
    return te_gb, out


def reading(d):
    if d["lo"] > 0:
        return "control better"
    if d["hi"] < 0:
        return "fly better"
    return "no difference"


def run(a):
    real_pairs, real = vectors(a.real_train, a.real_test, a.seed)
    ctrl_pairs, ctrl = vectors(a.control_train, a.control_test, a.seed)
    if [e["pair"] for e in real_pairs] != [e["pair"] for e in ctrl_pairs]:
        raise SystemExit("test pairs differ between the two traces")
    games = [e["game"] for e in real_pairs]
    eq = np.array([sr.count_score(e) == 0.5 for e in real_pairs])
    plans = {"all": (np.ones(len(games), bool), sr.bootstrap_plan(games, a.resamples, a.seed)),
             "equal": (eq, sr.bootstrap_plan([g for g, m in zip(games, eq) if m], a.resamples, a.seed))}
    res = {}
    for (v, st), rv in real.items():
        cv = ctrl[(v, st)]
        for name, (mask, plan) in plans.items():
            r, c = rv[mask], cv[mask]
            br, bc = sr.boot_acc(r, plan), sr.boot_acc(c, plan)
            d = sr.summary(c.mean() - r.mean(), bc - br)
            res[f"{v}.{st}.{name}"] = {"real": sr.summary(r.mean(), br), "control": sr.summary(c.mean(), bc),
                                      "control_minus_real": d, "reading": reading(d)}
    return {"inputs": vars(a), "pairs": len(games), "equal_pairs": int(eq.sum()), "results": res,
            "script_sha256": sr.sha256_file(Path(__file__).resolve())}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    for k in ("real-train", "real-test", "control-train", "control-test", "out"):
        ap.add_argument(f"--{k}", required=True)
    ap.add_argument("--resamples", type=int, default=10000)
    ap.add_argument("--seed", type=int, default=20261219)
    a = ap.parse_args(argv)
    out = Path(a.out)
    if out.exists():
        raise SystemExit(f"{out} exists; refusing to overwrite")
    result = run(a)
    out.write_text(json.dumps(result, indent=1), encoding="utf-8")
    for k, r in result["results"].items():
        d = r["control_minus_real"]
        print(f"{k:22} real {r['real']['point']:.3f}  control {r['control']['point']:.3f}  diff {d['point']:+.3f} [{d['lo']:+.3f},{d['hi']:+.3f}]  {r['reading']}")


if __name__ == "__main__":
    main()
