#!/usr/bin/env python3
"""Read twin pairs from other learning sites (rules: research/reports/visual-routes/README.md).

  python read_visual_routes.py --pairs PAIRS.json --caches DIR --out DIR
DIR holds one folder per wiring and view (fly-gaze, shuffled-1-v2 ...) made by build_control_cache.mjs --routes.
Restart-safe: a saved score is not read again.
"""
import argparse
import datetime
import hashlib
import json
import os
import re
import sys
from pathlib import Path

import numpy as np

import reader_ceiling as rc

WIRINGS, VIEWS, NOISE = ('fly', 'shuffled-1', 'shuffled-2', 'shuffled-3'), ('gaze', 'v2'), 0.01
typed = lambda c, rx: c['cellClass'] == 'CX' and any(re.match(rx, c[k] or '') for k in ('type', 'hemibrain'))
GROUPS = {'ring': lambda c: typed(c, r'(ER|R)\d'), 'fan-shaped': lambda c: typed(c, r'FB\d'),
          'central complex': lambda c: c['cellClass'] == 'CX', 'visual projection': lambda c: c['superClass'] == 'visual_projection'}
CAN_WIN = ('ring', 'fan-shaped', 'central complex')


def lead(d, game):
    """Mean over games with a 95% interval from 10,000 resamples of the games."""
    u = np.unique(game); pg = np.array([d[game == g].mean() for g in u])
    b = pg[np.random.default_rng(20261103).integers(0, len(u), (10000, len(u)))].mean(1)
    return [float(pg.mean()), *map(float, np.percentile(b, [2.5, 97.5]))]


def verdict(recs):
    """recs: one entry per group, view, reader and noise level, with lead = {shuffled wiring: [mean, low, high]}."""
    can = [r for r in recs if r['group'] in CAN_WIN]
    ok = lambda r: all(m >= .10 and lo > 0 for m, lo, _ in r['lead'].values())
    key = lambda r: (r['group'], r['view'], r['reader'])
    noisy = {key(r): ok(r) for r in can if r['noise']}
    clean = [r for r in can if not r['noise']]
    wins = [key(r) for r in clean if ok(r) and noisy[key(r)]]
    is_open = [key(r) for r in clean if not any(hi < .10 for _, _, hi in r['lead'].values())]
    return ('Candidate' if wins else 'Inconclusive' if is_open else 'Closed'), wins, is_open


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    for k in ('--pairs', '--caches', '--out'): p.add_argument(k, required=True)
    a = p.parse_args(argv)
    out = Path(a.out); (out / 'scores').mkdir(parents=True, exist_ok=True)
    now = lambda: f'{datetime.datetime.now():%Y-%m-%d %H:%M:%S}'
    sha = lambda f: hashlib.sha256(Path(f).read_bytes()).hexdigest()
    mf = out / 'manifest.json'
    m = dict(volume=3, chapter=[4, 5], step='Phase A step 4', status='running', pid=os.getpid(), argv=sys.argv, start=now(),
             rules='research/reports/visual-routes/README.md', code={f: sha(Path(__file__).with_name(f)) for f in ('read_visual_routes.py', 'reader_ceiling.py')}, pairs_sha256=sha(a.pairs))
    mf.write_text(json.dumps(m, indent=1))
    try:
        pairs = json.loads(Path(a.pairs).read_text(encoding='utf8')); game = np.array([p['game'] for p in pairs]); counts = {}
        for v in VIEWS:
            for w in WIRINGS:
                d = Path(a.caches, f'{w}-{v}'); index = json.loads((d / 'routes-index.json').read_text(encoding='utf8'))
                X = np.memmap(d / 'routes.f32', '<f4', 'r').reshape(-1, len(index))
                for g, member in GROUPS.items():
                    cols = np.flatnonzero([member(c) for c in index]); counts[g] = len(cols)
                    for noise in (0.0, NOISE):
                        f = out / 'scores' / f'{w}-{v}-{g.replace(" ", "-")}{"-noise" if noise else ""}.json'
                        if f.exists(): continue
                        Y = np.asarray(X[:, cols], np.float64)
                        if noise: Y = Y + np.random.default_rng(rc.SEED).normal(size=Y.shape) * noise * Y.std(0)
                        f.write_text(json.dumps(rc.run(Y, pairs, ['1']))); print(now(), f.stem, flush=True)
        recs = []
        for g in GROUPS:
            for v in VIEWS:
                for noise in (False, True):
                    R = {w: json.loads((out / 'scores' / f'{w}-{v}-{g.replace(" ", "-")}{"-noise" if noise else ""}.json').read_text()) for w in WIRINGS}
                    for k in R['fly']:
                        h = {w: np.array(R[w][k]['hits']) for w in WIRINGS}
                        recs.append(dict(group=g, cells=counts[g], view=v, noise=noise, reader=k, accuracy={w: lead(h[w], game)[0] for w in WIRINGS},
                                         lead={w: lead(h['fly'] - h[w], game) for w in WIRINGS[1:]}))
        name, wins, still_open = verdict(recs)
        (out / 'records.jsonl').write_text(''.join(json.dumps(r) + '\n' for r in recs))
        (out / 'summary.json').write_text(json.dumps(dict(verdict=name, wins=wins, still_open=still_open, cells=counts, pairs=len(pairs), games=len(set(game)), ended=now()), indent=1))
        m['status'] = 'complete'
    except BaseException as e:
        m.update(status='failed', error=repr(e)); raise
    finally:
        m['end'] = now(); mf.write_text(json.dumps(m, indent=1))


if __name__ == '__main__':
    main()
