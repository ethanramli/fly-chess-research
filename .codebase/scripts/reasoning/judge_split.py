#!/usr/bin/env python3
"""Judge arms on one half of the development games (rules: research/reports/dense-memory/README.md).

Usage:
  python judge_split.py --half confirmation|discovery --fly NAME=SCORE.json --arm NAME=SCORE.json [--arm ...]
                        --out OUT.json [--resamples 10000] [--seed 20261219]

Each SCORE.json holds 'per_game' (pair accuracy per game), as score_twin_pairs.py and raw_learner.py write it.
Games are split by sha256("fly-discovery-v1:" + game): even first byte is discovery, odd is confirmation.
"""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np

BAR, MARGIN = 44 / 60, 6 / 60


def discovery(game):
    return hashlib.sha256(f'fly-discovery-v1:{game}'.encode()).digest()[0] % 2 == 0


def branch(fly_acc, leads):
    if any(d['lo'] <= 0 for d in leads.values()):
        return 'not ahead'
    if fly_acc >= BAR and all(d['lead'] >= MARGIN for d in leads.values()):
        return 'go'
    return 'ahead but short'


def judge(half, fly, arms, resamples, seed):
    name, path = fly
    per = {n: json.loads(Path(p).read_text(encoding='utf8'))['per_game'] for n, p in [fly] + arms}
    games = sorted(g for g in per[name] if discovery(g) == (half == 'discovery'))
    for n, pg in per.items():
        missing = [g for g in games if g not in pg]
        if missing:
            raise SystemExit(f'{n} lacks {len(missing)} games')
    idx = np.random.default_rng(seed).integers(0, len(games), (resamples, len(games)))
    vec = {n: np.array([pg[g] for g in games]) for n, pg in per.items()}
    acc = {n: float(v.mean()) for n, v in vec.items()}
    leads = {}
    for n, _ in arms:
        d = vec[name] - vec[n]
        b = d[idx].mean(1)
        leads[n] = {'lead': float(d.mean()), 'lo': float(np.percentile(b, 2.5)), 'hi': float(np.percentile(b, 97.5))}
    return {'half': half, 'games': len(games), 'fly': name, 'accuracy': acc, 'leads': leads,
            'branch': branch(acc[name], leads), 'bar': BAR, 'margin': MARGIN, 'resamples': resamples, 'seed': seed}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--half', choices=('confirmation', 'discovery'), required=True)
    ap.add_argument('--fly', required=True)
    ap.add_argument('--arm', action='append', default=[])
    ap.add_argument('--out', required=True)
    ap.add_argument('--resamples', type=int, default=10000)
    ap.add_argument('--seed', type=int, default=20261219)
    a = ap.parse_args(argv)
    if Path(a.out).exists():
        raise SystemExit(f'{a.out} exists; refusing to overwrite')
    split = lambda s: tuple(s.split('=', 1))
    r = judge(a.half, split(a.fly), [split(x) for x in a.arm], a.resamples, a.seed)
    Path(a.out).write_text(json.dumps(r, indent=1), encoding='utf8')
    print(json.dumps({k: r[k] for k in ('half', 'games', 'accuracy', 'leads', 'branch')}, indent=1))


if __name__ == '__main__':
    main()
