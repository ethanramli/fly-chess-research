#!/usr/bin/env python3
"""Raw-input learner, a Phase A comparator (documentation/design/research-goals/phase-a-comparators.md).

Online logistic regression on a move's gaze eye input. It replays the fly's own teaching events (stageB86 STRICT
events.npz: cache row and the outcome the fly was given) once each, in order, so it sees the same feedback as the fly.
It then scores twin pairs like score_twin_pairs.py: a pair is correct when the move scores higher on the safe board.

Usage:
  python raw_learner.py --events RUN.events.npz --train-eyes TRAIN.f32 --twin-eyes TWINS.f32 --twins TWIN_DIR
                        --lr 1e-3 --out OUT.json [--width 5177 --train-keys TRAIN_DIR] [--centre-board]

--width reads a float32 file with no index (a Kenyon-cell cache). --centre-board subtracts from each row the mean
over all rows of the same board, as the memory does; it needs the training folder's keys (--train-keys).
"""
import argparse
import json
from collections import defaultdict
from pathlib import Path

import numpy as np


def eyes(path, width=None):
    n = width or len(json.loads(Path(f'{path}.index.json').read_text()))
    return np.memmap(path, dtype='<f4', mode='r').reshape(-1, n)


def board_centred(X, keys):
    # Returns row -> row minus the mean over all rows of its board; keys are 'board|move'.
    groups = defaultdict(list)
    for i, k in enumerate(keys):
        if '|' in k:
            groups[k.split('|')[0]].append(i)
    board_of = {i: b for b, rows in groups.items() for i in rows}
    means = {}

    def get(r):
        b = board_of[r]
        if b not in means:
            means[b] = np.asarray(X[groups[b]], np.float64).mean(0)
        return np.asarray(X[r], np.float64) - means[b]
    return get


def train(ev, X, lr, row=None):
    row = row or (lambda r: np.asarray(X[r], np.float64))
    keep = ev['skipped'] == 0
    rows, y = ev['row'][keep], (ev['o_used'][keep] > 0).astype(np.float64)
    used = np.unique(rows)
    U = np.array([row(r) for r in used])
    mu, sd = U.mean(0), U.std(0) + 1e-6
    w, b = np.zeros(U.shape[1]), 0.0
    for r, t in zip(rows, y):
        x = (row(r) - mu) / sd
        g = t - 1 / (1 + np.exp(-(x @ w + b)))
        w += lr * g * x
        b += lr * g
    return w, b, mu, sd, int(keep.sum())


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--events', required=True); p.add_argument('--train-eyes', required=True)
    p.add_argument('--twin-eyes', required=True); p.add_argument('--twins', required=True)
    p.add_argument('--lr', type=float, required=True); p.add_argument('--out', required=True)
    p.add_argument('--width', type=int); p.add_argument('--train-keys'); p.add_argument('--centre-board', action='store_true')
    p.add_argument('--columns', help='JSON list of cache columns to read; default all')
    a = p.parse_args()
    if Path(a.out).exists():
        raise SystemExit(f'{a.out} exists')
    if a.centre_board and not a.train_keys:
        raise SystemExit('--centre-board needs --train-keys')
    if a.centre_board and a.columns:
        raise SystemExit('--columns does not combine with --centre-board')
    cols = np.array(json.loads(Path(a.columns).read_text()), dtype=np.int64) if a.columns else slice(None)
    X = eyes(a.train_eyes, a.width)
    T = eyes(a.twin_eyes, a.width)
    keys = json.loads((Path(a.twins) / 'keys.json').read_text(encoding='utf8'))['rows']
    if a.centre_board:
        train_row = board_centred(X, json.loads((Path(a.train_keys) / 'keys.json').read_text(encoding='utf8'))['rows'])
        twin_row = board_centred(T, keys)
    else:
        train_row, twin_row = (lambda r: np.asarray(X[r][cols], np.float64)), (lambda r: np.asarray(T[r][cols], np.float64))
    w, b, mu, sd, n_events = train(np.load(a.events), X, a.lr, train_row)
    row_of = {k: i for i, k in enumerate(keys)}
    score = lambda board, move: float(((twin_row(row_of[f'{board}|{move}']) - mu) / sd) @ w + b)
    by_game = defaultdict(list)
    rows = []
    for pr in json.loads((Path(a.twins) / 'pairs-index.json').read_text(encoding='utf8')):
        g, s = score(pr['good'], pr['move']), score(pr['bad'], pr['move'])
        rows.append({'pair': pr['pair'], 'game': pr['game'], 'good': g, 'bad': s, 'correct': g > s})
        by_game[pr['game']].append(float(g > s))
    per_game = {k: float(np.mean(v)) for k, v in by_game.items()}
    res = {'inputs': vars(a), 'events': n_events, 'pairs': len(rows), 'games': len(per_game),
           'pair_accuracy': float(np.mean(list(per_game.values()))), 'per_game': per_game, 'rows': rows}
    Path(a.out).write_text(json.dumps(res, indent=1), encoding='utf8')
    print(json.dumps({k: v for k, v in res.items() if k not in ('per_game', 'rows')}, indent=1))


if __name__ == '__main__':
    main()
