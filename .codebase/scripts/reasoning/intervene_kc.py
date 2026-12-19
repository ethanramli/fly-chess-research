#!/usr/bin/env python3
"""Kenyon-cell swap intervention on twin pairs (reasoning plan, "From a signal to a cause").

For each pair, the activity of a frozen set of Kenyon cells in the move's row is swapped between the safe and the unsafe
board. Each board's code is then rebuilt (centring over its own moves, training-fitted scaling, 256-cell cut) and the move
rescored with the frozen store. A sham swap moves the same number of cells, drawn from the same activity deciles. The
original rows are rescored afterwards and must give the baseline exactly (restore check).

Effect per pair: (safe - unsafe score after the swap) - (safe - unsafe score before). A cell set that carries the
recapture signal should shrink or reverse the preference more than the sham.

Usage:
  python intervene_kc.py --train-data BOARDS_DIR --twins TWIN_DIR --weights SAVEW.npz --cells CELLS.json
                         [--snapshot last] [--test-n 480] [--sham-seed 1] [--resamples 10000] [--seed 20261219] --out OUT.json
CELLS.json: {"cells": [Kenyon column indices], "how": "..."}; it must be fixed on discovery games before this runs.
"""
import argparse
import json
from collections import defaultdict
from pathlib import Path

import numpy as np

import score_twin_pairs as st


def code_scores(X_rows, mu, sd, W, v):
    D = (X_rows - X_rows.mean(0) - mu) / sd
    idx = np.argsort(-D, 1)[:, :st.K]
    return st.move_scores(W, v, idx)


def sham_cells(cells, mean_act, rng):
    # Same number of cells per activity decile as the real set, none of them in the real set.
    edges = np.quantile(mean_act, np.linspace(0, 1, 11))
    dec = np.clip(np.searchsorted(edges, mean_act, side='right') - 1, 0, 9)
    real = set(cells)
    out = []
    for d in dec[cells]:
        for width in range(10):  # widen to the nearest deciles only when this one is used up
            pool = [c for c in np.flatnonzero(np.abs(dec - d) <= width) if c not in real and c not in out]
            if pool:
                break
        out.append(int(rng.choice(pool)))
    return np.array(out)


def run(a):
    npz = np.load(a.weights)
    W = npz['W'][-1 if a.snapshot == 'last' else 0].astype(np.float64)
    v = npz['v'].astype(np.float64)
    Xt, bt, _ = st.load(a.train_data)
    fam = st.families(bt, a.test_n)
    fit = [b for b in bt if fam[b] != 'test']
    mu, sd = st.fit_stats(Xt, bt, fit)
    mean_act = np.mean([np.asarray(Xt[[i for i, _ in bt[b]]], np.float64).mean(0) for b in fit], 0)
    chosen = json.loads(Path(a.cells).read_text())
    cells = np.array(chosen['cells'], dtype=int)
    keep = set(chosen['confirmation_pairs']) if 'confirmation_pairs' in chosen else None  # discovery games stay out
    sham = sham_cells(cells, mean_act, np.random.default_rng(a.sham_seed))

    X, boards, _ = st.load(a.twins)
    pairs = [p for p in json.loads((Path(a.twins) / 'pairs-index.json').read_text(encoding='utf8')) if keep is None or p['pair'] in keep]
    rows, restore_ok = [], True
    for p in pairs:
        g_rows, b_rows = [i for i, _ in boards[p['good']]], [i for i, _ in boards[p['bad']]]
        jg = [u for _, u in boards[p['good']]].index(p['move'])
        jb = [u for _, u in boards[p['bad']]].index(p['move'])
        G, B = np.asarray(X[g_rows], np.float64), np.asarray(X[b_rows], np.float64)
        base = code_scores(G, mu, sd, W, v)[jg] - code_scores(B, mu, sd, W, v)[jb]
        effect = {}
        for name, cs in (('real', cells), ('sham', sham)):
            G2, B2 = G.copy(), B.copy()
            G2[jg, cs], B2[jb, cs] = B[jb, cs], G[jg, cs]
            after = code_scores(G2, mu, sd, W, v)[jg] - code_scores(B2, mu, sd, W, v)[jb]
            effect[name] = {'delta': float(after - base), 'flip': bool((after > 0) != (base > 0))}
        again = code_scores(G, mu, sd, W, v)[jg] - code_scores(B, mu, sd, W, v)[jb]
        restore_ok &= bool(again == base)
        rows.append({'pair': p['pair'], 'game': p['game'], 'base': float(base), **{f'{k}_{f}': e[f] for k, e in effect.items() for f in e}})

    by = defaultdict(list)
    for r in rows:
        by[r['game']].append(r['real_delta'] - r['sham_delta'])
    d = np.array([np.mean(x) for x in by.values()])
    rng = np.random.default_rng(a.seed)
    boot = d[rng.integers(0, len(d), (a.resamples, len(d)))].mean(1)
    lo, hi = np.quantile(boot, [0.025, 0.975])
    mean = lambda k: float(np.mean([r[k] for r in rows]))
    return {'inputs': {k: getattr(a, k) for k in ('train_data', 'twins', 'weights', 'cells', 'snapshot', 'test_n', 'sham_seed')},
            'cells': len(cells), 'sham': sham.tolist(), 'restore_exact': restore_ok, 'pairs': len(rows), 'games': len(d),
            'real_delta_mean': mean('real_delta'), 'sham_delta_mean': mean('sham_delta'),
            'real_flip_share': mean('real_flip'), 'sham_flip_share': mean('sham_flip'),
            'real_minus_sham_by_game': float(d.mean()), 'lower': float(lo), 'upper': float(hi), 'rows': rows}


def main():
    p = argparse.ArgumentParser()
    for k in ('--train-data', '--twins', '--weights', '--cells', '--out'):
        p.add_argument(k, required=True)
    p.add_argument('--snapshot', choices=('last', 'first'), default='last')
    p.add_argument('--test-n', type=int, default=480); p.add_argument('--sham-seed', type=int, default=1)
    p.add_argument('--resamples', type=int, default=10000); p.add_argument('--seed', type=int, default=20261219)
    a = p.parse_args()
    if Path(a.out).exists():
        raise SystemExit(f'{a.out} exists')
    res = run(a)
    Path(a.out).write_text(json.dumps(res, indent=1), encoding='utf8')
    print(json.dumps({k: v for k, v in res.items() if k not in ('rows', 'sham')}, indent=1))


if __name__ == '__main__':
    main()
