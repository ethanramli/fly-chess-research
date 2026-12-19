#!/usr/bin/env python3
"""Measure the Kenyon-shrink grid (rules: research/reports/kenyon-shrink/README.md).

Usage: python shrink_measure.py --grid DIR --out OUT.json

Each DIR/<setting>.f32 holds Kenyon rows in order good, bad, good, bad, ... for one pair per game.
"""
import argparse
import json
from pathlib import Path

import numpy as np

KC = 5177
K = 256
FACTOR = 2.0


def measure(R):
    G, B = R[0::2].astype(np.float64), R[1::2].astype(np.float64)
    allb = np.vstack([G, B])
    sd = allb.std(0)
    keep = sd > 0
    Z = (allb[:, keep] - allb[:, keep].mean(0)) / sd[keep]
    zg, zb = Z[: len(G)], Z[len(G):]
    other = np.roll(np.arange(len(G)), 1)  # one pair per game, so neighbours come from different games
    twin = np.linalg.norm(zg - zb, axis=1)
    unrelated = np.linalg.norm(zg - zg[other], axis=1)
    top = lambda M: np.sort(np.argpartition(-M, K - 1, axis=1)[:, :K], 1)
    ties = np.all(top(zg) == top(zb), axis=1)
    return {"ratio": float(np.median(twin) / np.median(unrelated)), "tie_share": float(ties.mean()),
            "active_share": float((allb > 0).mean()), "varying_cells": int(keep.sum())}


def branches(m):
    base = m["s8-x1-row"]["ratio"]
    found = []
    if m["s32-x1-row"]["ratio"] >= FACTOR * base:
        found.append("too few steps")
    if m["s8-x0.25-row"]["ratio"] >= FACTOR * base:
        found.append("saturation")
    if m["s8-x4-row"]["ratio"] >= FACTOR * base:
        found.append("input too weak")
    if m["s8-x1-global"]["ratio"] >= FACTOR * base:
        found.append("row averaging")
    return found or ["wiring"]


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--grid", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    out = Path(a.out)
    if out.exists():
        raise SystemExit(f"{out} exists; refusing to overwrite")
    m = {}
    for f in sorted(Path(a.grid).glob("*.f32")):
        m[f.stem] = measure(np.fromfile(f, dtype="<f4").reshape(-1, KC))
        print(f"{f.stem:16} ratio {m[f.stem]['ratio']:.4f}  ties {m[f.stem]['tie_share']:.3f}  active {m[f.stem]['active_share']:.3f}")
    result = {"settings": m, "branches": branches(m) if "s32-x1-row" in m else None}  # a control folder holds the pinned setting only
    out.write_text(json.dumps(result, indent=1), encoding="utf-8")
    print("branches:", result["branches"])


if __name__ == "__main__":
    main()
