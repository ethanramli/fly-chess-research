#!/usr/bin/env python3
"""Disclosed engineered memory: k-nearest-neighbour or lookup over move vectors. Not biological (protocol rule 3).

Usage:
  python engineered_knn_memory.py --events EV.npz --train-data TRAIN_DIR --twins TWIN_DIR --mode knn|lookup --view kc|eyes
                                  [--train-eyes F --twin-eyes F] [--k 5] [--test-n 480] --out OUT.json [--smoke]

A move's vector is its kc-cache row (view kc) or its eye row (view eyes), z-scored with training-only statistics.
Eye rows map to keys the same way raw_learner.py does: the eye file row equals the kc-cache row of the same key.
--smoke keeps the first 2 lessons and the first 20 twin pairs.
"""
import argparse
import json
import sys
from collections import OrderedDict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from score_twin_pairs import load, families, dense_stats, top_safe_share, per_game_mean, sha  # noqa: E402
from raw_learner import eyes  # noqa: E402

CHUNK = 2000
NOTE = 'disclosed engineered memory (protocol rule 3); not biological'


def zscore_rows(X, rows, mu, sd, dtype=np.float32):
    rows = np.asarray(rows, np.int64)
    out = np.empty((len(rows), mu.shape[0]), dtype)
    for s in range(0, len(rows), CHUNK):
        out[s:s + CHUNK] = (np.asarray(X[rows[s:s + CHUNK]], np.float64) - mu) / sd
    return out


def eye_stats(E):
    s1, s2 = np.zeros(E.shape[1]), np.zeros(E.shape[1])
    for s in range(0, E.shape[0], CHUNK):
        A = np.asarray(E[s:s + CHUNK], np.float64)
        s1 += A.sum(0)
        s2 += (A * A).sum(0)
    mu = s1 / E.shape[0]
    return mu, np.sqrt(np.maximum(s2 / E.shape[0] - mu * mu, 0)) + 1e-9


def unit(Z):
    return Z / (np.linalg.norm(Z, axis=1, keepdims=True) + 1e-12)


def run(a):
    ev = dict(np.load(a.events))  # an open npz file decompresses the array again on every ev[...]
    board_ids = [str(b) for b in ev['board_ids']]
    Xt, bt, cert_t = load(a.train_data)
    fam = families(bt, a.test_n)
    if a.view == 'kc':
        mu, sd = dense_stats(Xt, bt, [b for b in bt if fam[b] != 'test'])
        Etr = Xt
    else:
        Etr = eyes(a.train_eyes)
        mu, sd = eye_stats(Etr)
    Ztr = lambda rows: zscore_rows(Etr, rows, mu, sd)

    Xw, bw, cert_w = load(a.twins)
    pairs = json.loads((Path(a.twins) / 'pairs-index.json').read_text(encoding='utf8'))
    if a.view == 'kc':
        Ztw = lambda rows: zscore_rows(Xw, rows, mu, sd, np.float64)
    else:
        Etw = eyes(a.twin_eyes)
        Ztw = lambda rows: zscore_rows(Etw, rows, mu, sd, np.float64)

    lessons = sorted(set(ev['lesson'].tolist()))
    if a.smoke:
        lessons, pairs = lessons[:2], pairs[:20]

    # Store: one row per distinct (board, move) tried with skipped == 0 and o_used != 0.
    ok = (ev['skipped'] == 0) & (ev['o_used'] != 0)
    keys_all = {(board_ids[ev['board'][i]], str(ev['uci'][i])) for i in np.nonzero(ok)[0]}
    cap, D = len(keys_all), mu.shape[0]
    M = np.zeros((cap, D), np.float32)
    osum, ocnt = np.zeros(cap), np.zeros(cap)
    pos, n = {}, 0

    def add_lesson(L):
        nonlocal n
        new = []
        for i in np.nonzero((ev['lesson'] == L) & ok)[0]:
            key = (board_ids[ev['board'][i]], str(ev['uci'][i]))
            if key not in pos:
                pos[key] = n + len(new)
                new.append(int(ev['row'][i]))
            osum[pos[key]] += float(ev['o_used'][i])
            ocnt[pos[key]] += 1
        if new and a.mode == 'knn':
            M[n:n + len(new)] = unit(Ztr(new))
        n += len(new)

    def score(b, mv, src):
        uci = [u for _, u in mv]
        if a.mode == 'lookup':
            return np.array([osum[pos[(b, u)]] / ocnt[pos[(b, u)]] if (b, u) in pos else 0.0 for u in uci])
        if n == 0:
            return np.zeros(len(mv))
        Q = unit(src([r for r, _ in mv]))
        if Q.dtype == np.float64:  # twin boards: single precision rounds away the difference between twins
            S = np.vstack([M[c:min(c + CHUNK, n)].astype(np.float64) @ Q.T for c in range(0, n, CHUNK)])
        else:
            S = M[:n] @ Q.T
        k = min(a.k, n)
        idx = np.argpartition(-S, k - 1, axis=0)[:k]
        sims = np.take_along_axis(S, idx, 0)
        o = osum[idx] / ocnt[idx]
        return (sims * o).sum(0) / (np.abs(sims).sum(0) + 1e-12)

    per_lesson, taught_boards = [], []
    for L in lessons:
        add_lesson(L)
        lb = list(OrderedDict.fromkeys(board_ids[b] for b in ev['board'][ev['lesson'] == L]))
        shares = []
        for b in lb:
            sh = top_safe_share(score(b, bt[b], Ztr), [cert_t.get((b, u)) for _, u in bt[b]])
            if sh is not None:
                shares.append(sh)
        taught_boards += lb
        per_lesson.append(float(np.mean(shares)) if shares else None)
    taught = [x for x in per_lesson if x is not None]
    taught_boards = list(OrderedDict.fromkeys(taught_boards))

    ret = []
    for b in taught_boards:
        sh = top_safe_share(score(b, bt[b], Ztr), [cert_t.get((b, u)) for _, u in bt[b]])
        if sh is not None:
            ret.append(sh)

    need = OrderedDict()  # only the twin moves are compared, so only they are scored
    for p in pairs:
        for b in (p['good'], p['bad']): need.setdefault(b, set()).add(p['move'])
    s = {}
    if a.mode == 'knn' and n:
        flat = [(b, i, u) for b, wanted in need.items() for i, u in bw[b] if u in wanted]
        for (b, _, u), x in zip(flat, score(None, [(i, u) for _, i, u in flat], Ztw)): s.setdefault(b, {})[u] = x
    else:
        for b, wanted in need.items():
            mv = [(i, u) for i, u in bw[b] if u in wanted]
            s[b] = dict(zip([u for _, u in mv], score(b, mv, Ztw)))
    rows, pair_vals, ties = [], [], 0
    for p in pairs:
        sg, sb = s[p['good']][p['move']], s[p['bad']][p['move']]
        ties += int(sg == sb)
        rows.append({'pair': p['pair'], 'game': p['game'], 'good': float(sg), 'bad': float(sb),
                     'correct': bool(sg > sb)})
        pair_vals.append((p['game'], float(sg > sb)))
    pg = per_game_mean(pair_vals)

    return {
        'engineered': True, 'note': NOTE, 'smoke': a.smoke,
        'inputs': {'events': a.events, 'train_data': a.train_data, 'twins': a.twins,
                   'train_eyes': a.train_eyes, 'twin_eyes': a.twin_eyes,
                   'events_sha256': sha(a.events), 'train_kc_sha256': sha(Path(a.train_data) / 'kc-cache.f32'),
                   'twin_kc_sha256': sha(Path(a.twins) / 'kc-cache.f32'), 'script_sha256': sha(__file__)},
        'mode': a.mode, 'view': a.view, 'k': a.k, 'stored_moves': n,
        'lessons': len(lessons), 'taught_per_lesson': per_lesson, 'taught': float(np.mean(taught)) if taught else None,
        'retention': float(np.mean(ret)) if ret else None,
        'pairs': len(rows), 'games': len(pg),
        'pair_accuracy': float(np.mean(list(pg.values()))) if pg else None,
        'ties': ties, 'per_game': pg, 'rows': rows,
    }


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--events', required=True); p.add_argument('--train-data', required=True)
    p.add_argument('--twins', required=True)
    p.add_argument('--mode', choices=('knn', 'lookup'), required=True)
    p.add_argument('--view', choices=('kc', 'eyes'), required=True)
    p.add_argument('--train-eyes'); p.add_argument('--twin-eyes')
    p.add_argument('--k', type=int, default=5); p.add_argument('--test-n', type=int, default=480)
    p.add_argument('--smoke', action='store_true')
    p.add_argument('--out', required=True)
    a = p.parse_args()
    if a.view == 'eyes' and not (a.train_eyes and a.twin_eyes):
        raise SystemExit('--view eyes needs --train-eyes and --twin-eyes')
    out = Path(a.out)
    if out.exists():
        raise SystemExit(f'{out} exists; scores are written once')
    res = run(a)
    out.write_text(json.dumps(res, indent=1), encoding='utf8')
    print(json.dumps({k: v for k, v in res.items() if k not in ('per_game', 'rows')}, indent=1))


if __name__ == '__main__':
    main()
