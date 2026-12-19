#!/usr/bin/env python3
"""Choose the Kenyon cells for the swap intervention on discovery games only.

Twin-pair games are split by sha256("fly-discovery-v1:" + game id): even first byte is discovery, odd is confirmation.
On discovery pairs, each cell is counted when it is in the move's 256-cell code on the safe board but not on the unsafe
board (+1), or the reverse (-1). The cells with the largest absolute net count, ties broken by cell index, form the set.
It also writes the confirmation pair list, so the intervention can run on confirmation games only.

Usage:
  python discover_cells.py --train-data BOARDS_DIR --twins TWIN_DIR [--test-n 480] [--size 32] --out CELLS.json
"""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np

import score_twin_pairs as st


def discovery(game):
    return hashlib.sha256(f'fly-discovery-v1:{game}'.encode()).digest()[0] % 2 == 0


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--train-data', required=True); p.add_argument('--twins', required=True)
    p.add_argument('--test-n', type=int, default=480); p.add_argument('--size', type=int, default=32)
    p.add_argument('--out', required=True)
    a = p.parse_args()
    if Path(a.out).exists():
        raise SystemExit(f'{a.out} exists')
    Xt, bt, _ = st.load(a.train_data)
    fam = st.families(bt, a.test_n)
    mu, sd = st.fit_stats(Xt, bt, [b for b in bt if fam[b] != 'test'])
    X, boards, _ = st.load(a.twins)
    pairs = json.loads((Path(a.twins) / 'pairs-index.json').read_text(encoding='utf8'))
    net = np.zeros(st.KC_N, int)
    used = 0
    for pr in pairs:
        if not discovery(pr['game']):
            continue
        code = {}
        for side in ('good', 'bad'):
            mv = boards[pr[side]]
            code[side] = set(st.cells(X, mv, mu, sd)[[u for _, u in mv].index(pr['move'])].tolist())
        for c in code['good'] - code['bad']:
            net[c] += 1
        for c in code['bad'] - code['good']:
            net[c] -= 1
        used += 1
    order = sorted(range(st.KC_N), key=lambda c: (-abs(net[c]), c))[:a.size]
    Path(a.out).write_text(json.dumps({
        'cells': order, 'net': [int(net[c]) for c in order], 'discovery_pairs': used,
        'confirmation_pairs': [pr['pair'] for pr in pairs if not discovery(pr['game'])],
        'how': f'top {a.size} cells by |safe-only minus unsafe-only code membership| on discovery games (fly-discovery-v1)',
    }, indent=1), encoding='utf8')
    print(json.dumps({'discovery_pairs': used, 'cells': len(order), 'top_net': [int(net[c]) for c in order[:5]]}))


if __name__ == '__main__':
    main()
