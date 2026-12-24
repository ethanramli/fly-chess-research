#!/usr/bin/env python3
"""How good must the fly be to pass a 60-pair test? Simulates the grader's rules on made-up answers.

One pair per game, so the grader's bootstrap by game depends only on how many pairs the fly alone and the other arm alone got right.
usage: pass_score_power.py --out OUT.json [--draws 20000]
"""
import argparse, json
from math import erf
import numpy as np

N = 60
PHASES = {'A and B': dict(groups=[(30, 22)], arms=6), 'C1': dict(groups=[(30, 22), (30, 22)], arms=9), 'C2': dict(groups=[(20, 15)] * 3, arms=13)}


def lower_limit(wins, losses, n=N, resamples=10000, seed=20261103):
    """2.5% bootstrap limit of (wins - losses) over n games."""
    c = np.random.default_rng(seed).multinomial(n, [wins / n, losses / n, (n - wins - losses) / n], resamples)
    return np.sort(c[:, 0] - c[:, 1])[int(.025 * resamples)]


def margin_table(n=N):
    ok = np.zeros((n + 1, n + 1), bool)
    for w in range(6, n + 1):
        for l in range(0, min(w - 5, n - w + 1)): ok[w, l] = lower_limit(w, l, n) > 0
    return ok


def answers(p, shared, rng, draws):
    """draws x arms x N right answers; `shared` is the part of a pair's difficulty that every arm feels."""
    z = np.sqrt(shared) * rng.normal(size=(draws, 1, N)) + np.sqrt(1 - shared) * rng.normal(size=(draws, len(p), N))
    lo, hi = np.full(len(p), -8.), np.full(len(p), 8.)
    for _ in range(50):
        m = (lo + hi) / 2; up = np.array([.5 * (1 + erf(x / 2 ** .5)) for x in m]) < p; lo, hi = np.where(up, m, lo), np.where(up, hi, m)
    return z < m[None, :, None]


def chance(phase, fly, other, shared, table, draws, seed=20261224):
    P = PHASES[phase]; A = answers(np.array([fly] + [other] * P['arms']), shared, np.random.default_rng(seed), draws); F, C = A[:, 0], A[:, 1:]
    ok = F.sum(1) >= 44; at = 0
    for size, need in P['groups']: ok &= F[:, at:at + size].sum(1) >= need; at += size
    return float((ok & table[(F[:, None] & ~C).sum(2), (~F[:, None] & C).sum(2)].all(1)).mean())


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--out', required=True); ap.add_argument('--draws', type=int, default=20000); a = ap.parse_args()
    T = margin_table(); need = {int(l): int(np.flatnonzero(T[:, l])[0] - l) for l in range(0, 25, 4) if T[:, l].any()}
    print('margin really needed, by pairs only the other arm got right:', need); rows = []
    for ph in PHASES:
        for shared in (0., .3):
            for other in (.5, .6, .7):
                r = {f'{f:.2f}': chance(ph, f, other, shared, T, a.draws) for f in (.7, .75, .8, .85, .9, .95)}
                rows.append(dict(phase=ph, shared=shared, other=other, one_run=r)); print(ph, shared, other, {k: round(v, 3) for k, v in r.items()}, flush=True)
    json.dump(dict(margin_needed=need, draws=a.draws, rows=rows), open(a.out, 'w'), indent=1)


if __name__ == '__main__': main()
