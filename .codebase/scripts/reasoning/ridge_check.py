#!/usr/bin/env python3
"""Ridge cross-check of the simple learner (rules: research/reports/rival-checks/README.md#learner-cross-check-version-2-written-before-it-ran).

Fits ridge regression in closed form on each distinct taught move of a fly memory's events: target = share of that move's
events with positive feedback, weight = its event count, features = Kenyon-cell cache row scaled by mean and spread over the
taught moves. Scores twin pairs like raw_learner.py (correct when the good board scores strictly higher).

  python ridge_check.py --events RUN.events.npz --train KC.f32 --twin KC.f32 --twins TWIN_DIR --lams 10,100,1000,10000 --out OUT.json
"""
import argparse
import json
from collections import defaultdict
from pathlib import Path

import numpy as np

WIDTH = 5177


def fit(X, y, wt, lams, rows=None, chunk=2000):
    """Weighted ridge on standardised features; returns {lam: (w, b)} and the scaling (mu, sd).
    X is read in chunks (rows of X, or X[rows] when rows is given), so only the d-by-d cross-product is held."""
    idx = np.arange(len(y)) if rows is None else np.asarray(rows)
    get = lambda i: np.asarray(X[idx[i:i + chunk]], np.float64)
    W = wt.sum()
    mu = sum((wt[i:i + chunk, None] * get(i)).sum(0) for i in range(0, len(idx), chunk)) / W
    var = sum((wt[i:i + chunk, None] * (get(i) - mu) ** 2).sum(0) for i in range(0, len(idx), chunk)) / W
    sd = np.sqrt(var) + 1e-6
    ybar = np.average(y, weights=wt)
    d = len(mu)
    G, r = np.zeros((d, d)), np.zeros(d)
    for i in range(0, len(idx), chunk):
        sw = np.sqrt(wt[i:i + chunk])
        Zw = (get(i) - mu) / sd * sw[:, None]
        G += Zw.T @ Zw
        r += Zw.T @ (sw * (y[i:i + chunk] - ybar))
    return {lam: (np.linalg.solve(G + lam * np.eye(d), r), ybar) for lam in lams}, mu, sd


def taught_moves(ev):
    keep = ev['skipped'] == 0
    rows, pos = ev['row'][keep], (ev['o_used'][keep] > 0).astype(np.float64)
    used, inv = np.unique(rows, return_inverse=True)
    n = np.bincount(inv).astype(np.float64)
    y = np.bincount(inv, weights=pos) / n
    return used, y, n


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--events', required=True); p.add_argument('--train', required=True); p.add_argument('--twin', required=True)
    p.add_argument('--twins', required=True); p.add_argument('--lams', default='10,100,1000,10000'); p.add_argument('--out', required=True)
    a = p.parse_args(argv)
    if Path(a.out).exists():
        raise SystemExit(f'{a.out} exists')
    used, y, n = taught_moves(np.load(a.events))
    X = np.memmap(a.train, dtype='<f4', mode='r').reshape(-1, WIDTH)
    models, mu, sd = fit(X, y, n, [float(v) for v in a.lams.split(',')], rows=used)
    T = np.memmap(a.twin, dtype='<f4', mode='r').reshape(-1, WIDTH)
    keys = json.loads((Path(a.twins) / 'keys.json').read_text(encoding='utf8'))['rows']
    row_of = {k: i for i, k in enumerate(keys)}
    pairs = json.loads((Path(a.twins) / 'pairs-index.json').read_text(encoding='utf8'))
    need = sorted({row_of[f"{pr[s]}|{pr['move']}"] for pr in pairs for s in ('good', 'bad')})
    Zt = (np.asarray(T[need], np.float64) - mu) / sd
    pos_of = {r: i for i, r in enumerate(need)}
    res = {'inputs': vars(a), 'taught_moves': int(len(used)), 'events': int(n.sum()), 'by_lambda': {}}
    for lam, (w, b) in models.items():
        s = Zt @ w + b
        by_game, rows = defaultdict(list), []
        for pr in pairs:
            g, bd = s[pos_of[row_of[f"{pr['good']}|{pr['move']}"]]], s[pos_of[row_of[f"{pr['bad']}|{pr['move']}"]]]
            by_game[pr['game']].append(float(g > bd))
            rows.append({'pair': pr['pair'], 'game': pr['game'], 'good': float(g), 'bad': float(bd), 'correct': bool(g > bd)})
        res['by_lambda'][str(lam)] = {'per_game': {k: float(np.mean(v)) for k, v in by_game.items()}, 'rows': rows}
    Path(a.out).write_text(json.dumps(res), encoding='utf8')
    print(json.dumps({'taught_moves': res['taught_moves'], 'events': res['events']}))


if __name__ == '__main__':
    main()
