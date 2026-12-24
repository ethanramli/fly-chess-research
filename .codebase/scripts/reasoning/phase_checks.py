#!/usr/bin/env python3
"""Checks one trained Phase B, C1 or C2 fly (rules: research/reports/phases-b-to-c2/README.md).

usage: phase_checks.py --config CONFIG.json --scores SCORE.json --out OUT.json

1. Replay: rebuild the memory from the saved picks and feedback with separate code, check the feedback against the chess labels, and rescore the test pairs.
2. Signal swap: exchange one Kenyon cell type between the twins of each pair and count reversed answers, next to random groups of the same size.
3. Reader: a linear reader that sees every answer for the same practice moves, on the Kenyon cells and on the raw eyes.
"""
import argparse, csv, json
from pathlib import Path

import numpy as np

KC = 5177
REPO = Path(__file__).resolve().parents[3]


def cell_types():
    """Type of each Kenyon cell, in the column order of the activity caches (sorted neuron index)."""
    at = {int(r): i for i, r in enumerate(np.load(REPO / '.cache/full.npz')['root_ids'])}; t = {}
    with open(REPO / '.cache/flywire-annotations-v2.1.0.tsv', encoding='utf8') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            i = at.get(int(r['root_id']))
            if i is not None and r['cell_class'] == 'Kenyon_Cell': t[i] = r['cell_type'] or r['hemibrain_type'] or 'unnamed'
    if len(t) != KC: raise SystemExit(f'expected {KC} Kenyon cells, found {len(t)}')
    return np.array([t[i] for i in sorted(t)])


def replay(W, mask, v, Z, outcomes, eta=0.3):
    """The Phase A rule in double precision, one output cell at a time."""
    W = W.astype(np.float64).copy(); v = v.astype(np.float64)
    for z, o in zip(Z.astype(np.float64), outcomes):
        h = np.array([np.tanh(np.sum(z * W[:, k])) for k in range(W.shape[1])]); error = o - np.tanh(np.sum(h * v)); power = np.sum(z ** 2)
        for k in range(W.shape[1]):
            on = mask[:, k] > 0; W[on, k] += z[on] / power * eta * error * v[k] * (1 - abs(h[k]))
    return W


def margins(good, bad): return good - bad


def swap(Xg, Xb, columns):
    g, b = Xg.copy(), Xb.copy(); g[:, columns], b[:, columns] = Xb[:, columns], Xg[:, columns]
    return g, b


def swap_test(score, Xg, Xb, types, draws=20, seed=20261224, swap_scores=None):
    """Per cell type: share of answers reversed when that type alone is exchanged, and the same for random groups of equal size."""
    d0 = margins(score(Xg), score(Xb)); live = np.abs(d0) > 1e-9; r = np.random.default_rng(seed)
    def reversed_share(cols):
        d = margins(*(swap_scores(cols) if swap_scores is not None else map(score, swap(Xg, Xb, cols))))
        return float(np.mean(np.sign(d[live]) == -np.sign(d0[live]))) if live.any() else None
    out = {'pairs': int(live.sum()), 'all cells': reversed_share(np.arange(Xg.shape[1])), 'groups': {}}
    for t in sorted(set(types)):
        c = np.flatnonzero(types == t); rand = [reversed_share(r.choice(Xg.shape[1], len(c), replace=False)) for _ in range(draws)]
        out['groups'][str(t)] = dict(cells=len(c), reversed=reversed_share(c), random_mean=float(np.mean(rand)), random_max=float(max(rand)))
    return out


def reader(X, y, Xg, Xb, seed=0):
    """Ridge reader on standardised rows; the penalty is chosen by five-fold score on the practice rows only. Returns right answers per pair."""
    mu, sd = X.mean(0), X.std(0) + 1e-6; A = (X - mu) / sd; G, B = (Xg - mu) / sd, (Xb - mu) / sd; n, d = A.shape; f = np.random.default_rng(seed).permutation(n) % 5; m = y.mean(); rates = (1e-4, 1e-3, 1e-2, 1e-1, 1.0)
    if n <= d:
        K = A @ A.T
        best = max((np.mean([np.mean(np.sign(K[np.ix_(f == k, f != k)] @ np.linalg.solve(K[np.ix_(f != k, f != k)] + l * d * np.eye((f != k).sum()), y[f != k] - m) + m) == y[f == k]) for k in range(5)]), l) for l in rates)
        a = np.linalg.solve(K + best[1] * d * np.eye(n), y - m); w = A.T @ a
    else:  # same ridge solution in feature space, without the n-by-n kernel when there are more rows than columns
        Gfull = A.T @ A; rhs = A.T @ (y - m); scores = {l: [] for l in rates}
        for k in range(5):
            va = f == k; tr = ~va; Gk = Gfull - A[va].T @ A[va]; rk = rhs - A[va].T @ (y[va] - m)
            vals, vec = np.linalg.eigh(Gk); proj = vec.T @ rk; Av = A[va]
            for l in rates:
                w = vec @ (proj / (vals + l * d)); scores[l].append(np.mean(np.sign(Av @ w + m) == y[va]))
        best = max((np.mean(v), l) for l, v in scores.items())
        w = np.linalg.solve(Gfull + best[1] * d * np.eye(d), rhs)
    return ((G - B) @ w > 1e-9), dict(penalty=best[1], practice_score=float(best[0]))


def main():
    import phase_trainer as pt
    ap = argparse.ArgumentParser(); [ap.add_argument(k, required=True) for k in ('--config', '--scores', '--out')]; a = ap.parse_args()
    C = json.loads(Path(a.config).read_text()); J = json.loads(Path(a.scores).read_text()); N = np.load(Path(a.scores).with_suffix('.npz')); w, m, s = J['wiring'], J['memory'], J['seed']
    S = np.load(f"{C['arms'].format(w=w, m=m, s=s)}/savew-s{s}.npz"); Mk, v = pt.wiring(); tw = S['whiten'] if S['whiten'].size > 1 else None
    kc = pt.Rows(f"{C['taught'][w]}/kc-cache.f32", f"{C['new'][w]}/kc-cache.f32", KC); eye = pt.Rows(C['taught_eyes'], C['new_eyes'], C['eye_width'])
    def scale(X): x = (X - S['mu']) / S['sd']; return (x @ tw if tw is not None else x).astype(np.float32)
    ids, P = N['test|ids'], N['test|pairs']; Xg, Xb = kc(ids[P[:, 0]]), kc(ids[P[:, 1]])

    # 1. feedback against the chess labels, then the memory from scratch
    truth = {}
    for d in map(json.loads, open(C['trials'])): truth.update({(i, d['row']): 1 if o else -1 for i, o in d['sets'].items()})
    for k, q in enumerate(json.loads(Path(C['new'][w], 'keys.json').read_text())['rows']):
        if q.startswith('train-idea-2:'): truth['idea-2', k + kc.n] = 1 if q.split('|')[0].endswith(':good') else -1
    rows, outcomes, ideas = N['full|rows'], N['full|outcomes'], N['full|ideas']; wrong = sum(truth[str(i), int(r)] != o for i, r, o in zip(ideas, rows, outcomes))
    cut = J['arms']['full']['checkpoint']; W = replay(N['full|start'], Mk, v, scale(kc(rows[:cut])), outcomes[:cut]); score = lambda X: np.tanh(scale(X).astype(np.float64) @ W) @ v
    again = (score(Xg) - score(Xb) > 1e-9).tolist(); saved = J['arms']['full']['right']; held = np.array(sorted(set(int(x) for x in N['practice|rows'])))
    res = dict(phase=J['phase'], wiring=w, memory=m, seed=s, replay=dict(wrong_feedback=int(wrong), answers_changed=int(sum(x != y for x, y in zip(again, saved))), largest_weight_gap=float(np.abs(W - N['full|W']).max()),
               off_wiring_change=float(np.abs((N['full|W'] - N['full|start'])[Mk == 0]).max()), test_rows_in_practice=int(np.isin(ids[P].ravel(), held).sum())))
    Yg, Yb = scale(Xg), scale(Xb)
    def scored(Y): return np.tanh(Y.astype(np.float64) @ W) @ v
    def delta(cols):
        dx = (Xb[:, cols].astype(np.float64) - Xg[:, cols]) / S['sd'][cols]
        d = ((dx @ tw[cols, :]) if tw is not None else np.zeros((len(Xg), Yg.shape[1]))).astype(np.float32)
        if tw is None: d[:, cols] = dx.astype(np.float32)
        return d
    res['swap'] = swap_test(score, Xg, Xb, cell_types(), swap_scores=lambda cols: (scored(Yg + delta(cols)), scored(Yb - delta(cols))))

    # 3. readers that see every answer for the practice moves
    r_, first = np.unique(N['practice|rows'], return_index=True); y = N['practice|outcomes'][first].astype(float); res['reader'] = {'rows': len(r_)}
    for name, src in (('kenyon', kc), ('eyes', eye)):
        ok, info = reader(src(r_).astype(np.float64), y, src(ids[P[:, 0]]).astype(np.float64), src(ids[P[:, 1]]).astype(np.float64)); res['reader'][name] = info | dict(right=int(ok.sum()), groups={g: int(ok[np.array(J['groups']) == g].sum()) for g in dict.fromkeys(J['groups'])})
    Path(a.out).parent.mkdir(parents=True, exist_ok=True); Path(a.out).write_text(json.dumps(res, indent=1)); print(J['phase'], w, m, s, res['replay'], {k: v_['right'] for k, v_ in res['reader'].items() if k != 'rows'}, 'swap all', res['swap']['all cells'], flush=True)


if __name__ == '__main__': main()
