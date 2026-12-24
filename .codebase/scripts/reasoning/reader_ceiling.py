#!/usr/bin/env python3
"""Reader ceiling on twin pairs (rules: research/reports/reader-ceiling/README.md).

Fits a linear and a nonlinear (Gaussian kernel) ridge reader on the boards of training games and scores held-out games,
five folds by game. Settings come from three inner folds of the training games, so no held-out board chooses them.

  python reader_ceiling.py --pairs PAIRS.json --features FEATURES.f32 --dim 5177 --out OUT.json [--noise 0.01]
PAIRS.json is a list of {game, good, bad, equal}; good and bad are row numbers of FEATURES.f32.
"""
import argparse
import json
from pathlib import Path

import numpy as np

SEED, FOLDS, INNER = 20261224, 5, 3
SIZES = {'1/8': 3, '1/4': 3, '1/2': 3, '1': 1}   # share of the training games: repeats
KERNELS = {'linear': ['linear'], 'nonlinear': [0.25, 1.0, 4.0]}
LAMS = 10.0 ** np.arange(-9, 3)   # as a share of the mean kernel diagonal


def folds_by_game(games, n, rng):
    uniq = np.array(sorted(set(games)))
    of = dict(zip(rng.permutation(uniq), np.arange(len(uniq)) % n))
    return np.array([of[g] for g in games])


def sq_dists(A, B):
    return np.maximum((A * A).sum(1)[:, None] + (B * B).sum(1)[None] - 2 * A @ B.T, 0)


def kernel(kind, A, B, scale):
    return A @ B.T / A.shape[1] if kind == 'linear' else np.exp(-kind * sq_dists(A, B) / scale)


def scores(K, y, Kt):
    """Held-out scores for every penalty; one column per LAMS entry."""
    n = len(y)
    H = K - K.mean(0) - K.mean(1)[:, None] + K.mean()
    e, V = np.linalg.eigh(H)
    a = V @ ((V.T @ (y - y.mean()))[:, None] / (np.maximum(e, 0)[:, None] + LAMS[None] * np.trace(H) / n))
    return Kt @ a   # the constant part cancels when two boards of one pair are compared


def standardise(tr, te):
    mu, sd = tr.mean(0), tr.std(0)
    sd = np.where(sd > 1e-9, sd, np.inf)   # a cell that never changes carries nothing
    return (tr - mu) / sd, (te - mu) / sd


def correct(X, good, bad, tr, te, kind):
    """Rows: held-out pairs. Columns: penalties. True only when the safe board scores strictly higher."""
    A, T = standardise(X[np.r_[good[tr], bad[tr]]], X[np.r_[good[te], bad[te]]])
    y = np.r_[np.ones(len(tr)), -np.ones(len(tr))]
    scale = 1.0 if kind == 'linear' else float(np.median(sq_dists(A[::3], A[::3])))
    s = scores(kernel(kind, A, A, scale), y, kernel(kind, T, A, scale))
    return s[:len(te)] > s[len(te):]


def game_mean(v, g):
    return float(np.mean([v[g == x].mean() for x in np.unique(g)]))


def run(X, pairs, sizes=None):
    game = np.array([p['game'] for p in pairs])
    good, bad = np.array([p['good'] for p in pairs]), np.array([p['bad'] for p in pairs])
    outer = folds_by_game(game, FOLDS, np.random.default_rng(SEED))
    out = {}
    for size, reps in SIZES.items():
        if sizes and size not in sizes:
            continue
        share = {'1/8': .125, '1/4': .25, '1/2': .5, '1': 1.0}[size]
        for reader, kinds in KERNELS.items():
            hit, chosen = np.zeros((reps, len(pairs))), []
            for rep in range(reps):
                for f in range(FOLDS):
                    rng = np.random.default_rng([SEED, rep, f])   # the same games for every wiring and reader
                    pool = np.array(sorted(set(game[outer != f])))
                    keep = rng.permutation(pool)[:max(INNER, round(share * len(pool)))]
                    tr, te = np.flatnonzero(np.isin(game, keep)), np.flatnonzero(outer == f)
                    inner = folds_by_game(game[tr], INNER, rng)
                    best = None
                    for kind in kinds:
                        ok = np.zeros((len(tr), len(LAMS)))
                        for i in range(INNER):
                            ok[inner == i] = correct(X, good, bad, tr[inner != i], tr[inner == i], kind)
                        acc = [game_mean(ok[:, k], game[tr]) for k in range(len(LAMS))]
                        k = int(np.argmax(acc))
                        if best is None or acc[k] > best[0]:
                            best = (acc[k], kind, k)
                    hit[rep, te] = correct(X, good, bad, tr, te, best[1])[:, best[2]]
                    chosen.append([str(best[1]), float(LAMS[best[2]])])
            v = hit.mean(0)
            out[f'{reader} {size}'] = {'accuracy': game_mean(v, game), 'hits': v.round(4).tolist(), 'chosen': chosen}
    return out


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--pairs', required=True); p.add_argument('--features', required=True); p.add_argument('--dim', type=int, required=True)
    p.add_argument('--out', required=True); p.add_argument('--noise', type=float, default=0.0); p.add_argument('--sizes', help='comma list, default all')
    a = p.parse_args(argv)
    if Path(a.out).exists():
        raise SystemExit(f'{a.out} exists')
    pairs = json.loads(Path(a.pairs).read_text(encoding='utf8'))
    X = np.fromfile(a.features, '<f4').reshape(-1, a.dim).astype(np.float64)
    if a.noise:
        X += np.random.default_rng(SEED).normal(size=X.shape) * a.noise * X.std(0)
    res = run(X, pairs, a.sizes and a.sizes.split(','))
    Path(a.out).write_text(json.dumps({'inputs': vars(a), 'pairs': len(pairs), 'results': res}), encoding='utf8')
    print({k: round(v['accuracy'], 3) for k, v in res.items()})


if __name__ == '__main__':
    main()
