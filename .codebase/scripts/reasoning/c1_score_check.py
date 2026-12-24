#!/usr/bin/env python3
"""Made-up-data check of the dense memory's move score before Phase C1 (rules: research/reports/c1-score-check/README.md).

usage: c1_score_check.py --out DIR [--experiments 20] [--trials 960]   (--experiments is per training order)
"""
import argparse, datetime, hashlib, json, os, sys
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parents[3]
KC, ETA, T, SHARED = 5177, 0.3, 1.0, 0.8
FACTS = {'attacker': 0, 'pinned': 1, 'extra': 2, 'capture': 3}
GOOD, UNPINNED, EXTRA, BOTH = (1, 1, 0, 1), (1, 0, 0, 1), (1, 1, 1, 1), (1, 0, 1, 1)  # attacker, pinned, extra, capture
IDEA1 = ((0, 0, 0, 1), (1, 0, 0, 1))  # capture, no pins: attacker absent (good) or present (bad)
IDEA2 = ((1, 1, 0, 0), (1, 0, 0, 0))  # quiet move, one attacker: pinned (good) or not (bad)
STRENGTHS = (0.1, 0.3, 1.0)


def wiring():
    z = np.load(REPO / '.cache/sparse-memory-matrices.npz')
    keep = z['types'] != 'MBON22'
    return (z['KM'][:, keep] > 0).astype(np.float32), z['VAL'][keep].astype(np.float32)


class World:
    """Fixed random fact patterns for one experiment."""
    def __init__(self, rng, strength):
        self.rng, f = rng, rng.normal(size=(4, KC))
        f[2] = SHARED * f[0] + np.sqrt(1 - SHARED ** 2) * f[2]
        self.f = (strength * f).astype(np.float32)

    def moves(self, states):
        s = np.asarray(states, np.float32)
        return self.rng.standard_normal((len(s), KC), dtype=np.float32) + s @ self.f


def start(rng, Mk):
    return rng.normal(0, 0.1 / np.sqrt(256), Mk.shape).astype(np.float32) * Mk


def score(W, v, Z):
    return np.tanh(Z @ W) @ v


def trial(W, Mk, v, Z, outcomes, rng):
    """One practice trial: softmax choice among the moves, then feedback on the chosen move only."""
    h = np.tanh(Z @ W); s = h @ v; p = np.exp((s - s.max()) / T); j = rng.choice(len(s), p=p / p.sum())
    z, hh = Z[j], h[j]
    W += np.outer(z / (z @ z), ETA * (outcomes[j] - np.tanh(s[j])) * v * (1 - np.abs(hh))).astype(np.float32) * Mk


def ranked(W, v, world, good, bad, n):
    a, b = score(W, v, world.moves([good] * n)), score(W, v, world.moves([bad] * n))
    return a > b


def part1(seed, strength, trials, Mk, v):
    rng = np.random.default_rng([seed, 1, int(strength * 10)]); world = World(rng, strength); W = start(rng, Mk)
    bads = (UNPINNED, EXTRA, BOTH)
    for t in range(trials):
        trial(W, Mk, v, world.moves((GOOD, bads[t % 3])), (1., -1.), rng)
    return [float(ranked(W, v, world, GOOD, b, 200).mean()) for b in bads]


def blocks(order, n=480):
    if order == 'alternating': return [i for _ in range(n // 96) for i in (1, 2) for _ in range(96)]
    return [int(order[0])] * n + [int(order[2])] * n


def part2(seed, order, strength, Mk, v):
    """Correct test pairs (pin of 30, recapture of 30) for the full fly, both single-idea flies, their fixed sum and a fresh fly."""
    rng = np.random.default_rng([seed, 2, int(strength * 10), ('1-2', '2-1', 'alternating').index(order)])
    world = World(rng, strength); W0 = start(rng, Mk); plan = blocks(order)
    W = {}
    for arm, ideas in (('full', (1, 2)), ('idea1', (1,)), ('idea2', (2,)), ('fresh', ())):
        w = W0.copy()
        for i in plan:
            if i in ideas: trial(w, Mk, v, world.moves(IDEA1 if i == 1 else IDEA2), (1., -1.), rng)
            else: trial(w, Mk, v, rng.standard_normal((2, KC), dtype=np.float32), rng.permutation([1., -1.]), rng)
        W[arm] = w
    good, bad = world.moves([GOOD] * 60), world.moves([UNPINNED] * 30 + [EXTRA] * 30)
    d = {a: score(w, v, good) - score(w, v, bad) for a, w in W.items()}
    d['fixed-sum'] = d['idea1'] + d['idea2']
    return {a: [int((x[:30] > 0).sum()), int((x[30:] > 0).sum())] for a, x in d.items()}


def verdicts(p1, p2):
    a = {s: np.array([r['shares'] for r in p1 if r['strength'] == s]) for s in STRENGTHS}
    one = ('can express' if any((x >= .95).all() for x in a.values()) else
           'cannot express' if all((x <= .60).all(0).any() for x in a.values()) else 'inconclusive')
    rate = {}
    for s in STRENGTHS:
        r = [x['pairs'] for x in p2 if x['strength'] == s]
        rate[s] = float(np.mean([sum(x['full']) >= 44 and sum(x['full']) - sum(x['fixed-sum']) >= 6 for x in r]))
    two = 'reachable' if max(rate.values()) >= .8 else 'out of reach' if max(rate.values()) < .05 else 'partly reachable'
    return one, two, rate


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--out', required=True); ap.add_argument('--experiments', type=int, default=20); ap.add_argument('--trials', type=int, default=960)
    a = ap.parse_args(); out = Path(a.out); out.mkdir(parents=True, exist_ok=True); now = lambda: f'{datetime.datetime.now():%Y-%m-%d %H:%M:%S}'
    sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
    m = dict(status='running', pid=os.getpid(), argv=sys.argv, start=now(), volume=3, chapter=5, step='C1 score check',
             sha256=dict(code=sha(__file__), rules=sha(REPO / 'research/reports/c1-score-check/README.md'), wiring=sha(REPO / '.cache/sparse-memory-matrices.npz')))
    (out / 'manifest.json').write_text(json.dumps(m, indent=1)); Mk, v = wiring()
    p1 = [dict(part=1, seed=s, strength=x, shares=part1(s, x, a.trials, Mk, v)) for x in STRENGTHS for s in (37, 38, 39)]
    for r in p1: print(r, flush=True)
    p2 = []
    for x in STRENGTHS:
        for o in ('1-2', '2-1', 'alternating'):
            p2 += [dict(part=2, seed=s, order=o, strength=x, pairs=part2(s, o, x, Mk, v)) for s in range(a.experiments)]
            print(x, o, {k: np.mean([r['pairs'][k] for r in p2[-a.experiments:]], 0).round(1).tolist() for k in p2[-1]['pairs']}, flush=True)
    one, two, rate = verdicts(p1, p2)
    lead = {x: np.quantile([sum(r['pairs']['full']) - sum(r['pairs']['fixed-sum']) for r in p2 if r['strength'] == x], [0, .05, .5, .95, 1]).tolist() for x in STRENGTHS}
    (out / 'records.jsonl').write_text(''.join(json.dumps(r) + '\n' for r in p1 + p2))
    (out / 'summary.json').write_text(json.dumps(dict(part1=one, part2=two, share_passing_both=rate, lead_over_fixed_sum_min_5_50_95_max=lead, trials=a.trials, end=now()), indent=1))
    m.update(status='done', end=now()); (out / 'manifest.json').write_text(json.dumps(m, indent=1)); print(one, two, rate, lead)


if __name__ == '__main__': main()
