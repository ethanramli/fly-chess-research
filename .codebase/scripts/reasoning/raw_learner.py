#!/usr/bin/env python3
"""Raw-input learner, a Phase A comparator (documentation/design/research-goals/phase-a-comparators.md).

Online logistic regression on a move's gaze eye input. It replays the fly's own teaching events (stageB86 STRICT
events.npz: cache row and the outcome the fly was given) once each, in order, so it sees the same feedback as the fly.
It then scores twin pairs like score_twin_pairs.py: a pair is correct when the move scores higher on the safe board.

Usage:
  python raw_learner.py --events RUN.events.npz --train-eyes TRAIN.f32 --twin-eyes TWINS.f32 --twins TWIN_DIR
                        --lr 1e-3 --out OUT.json
"""
import argparse
import json
from collections import defaultdict
from pathlib import Path

import numpy as np


def eyes(path):
    n = len(json.loads(Path(f'{path}.index.json').read_text()))
    return np.memmap(path, dtype='<f4', mode='r').reshape(-1, n)


def train(ev, X, lr):
    keep = ev['skipped'] == 0
    rows, y = ev['row'][keep], (ev['o_used'][keep] > 0).astype(np.float64)
    used = np.unique(rows)
    mu = np.asarray(X[used], np.float64).mean(0)
    sd = np.asarray(X[used], np.float64).std(0) + 1e-6
    w, b = np.zeros(X.shape[1]), 0.0
    for r, t in zip(rows, y):
        x = (np.asarray(X[r], np.float64) - mu) / sd
        g = t - 1 / (1 + np.exp(-(x @ w + b)))
        w += lr * g * x
        b += lr * g
    return w, b, mu, sd, int(keep.sum())


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--events', required=True); p.add_argument('--train-eyes', required=True)
    p.add_argument('--twin-eyes', required=True); p.add_argument('--twins', required=True)
    p.add_argument('--lr', type=float, required=True); p.add_argument('--out', required=True)
    a = p.parse_args()
    if Path(a.out).exists():
        raise SystemExit(f'{a.out} exists')
    w, b, mu, sd, n_events = train(np.load(a.events), eyes(a.train_eyes), a.lr)
    T = eyes(a.twin_eyes)
    keys = json.loads((Path(a.twins) / 'keys.json').read_text(encoding='utf8'))['rows']
    row_of = {k: i for i, k in enumerate(keys)}
    score = lambda board, move: float(((np.asarray(T[row_of[f'{board}|{move}']], np.float64) - mu) / sd) @ w + b)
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
