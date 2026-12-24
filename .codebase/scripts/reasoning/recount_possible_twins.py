"""Rescore saved twin results without the pairs that hold more pieces than a real game allows.

python recount_possible_twins.py --twins DIR --out OUT.json SCORE.json [SCORE.json ...]
DIR holds boards.jsonl and pairs-index.json; each score file comes from score_twin_pairs.py. A tie counts as wrong and
each game counts once, as in the original score. Nothing is retrained.
"""
import argparse, json
from collections import defaultdict
from pathlib import Path


def possible(fen):
    """Same rule as possibleMaterial in board-geometry.mjs: extra pieces must fit the missing pawns."""
    n = fen.split()[0].count
    return all(max(0, n(k) - 2) + max(0, n(b) - 2) + max(0, n(r) - 2) + max(0, n(q) - 1) <= 8 - n(p)
               for p, k, b, r, q in ('PNBRQ', 'pnbrq'))


def accuracy(rows):
    games = defaultdict(list)
    for r in rows:
        games[r['game']].append(r['good'] > r['bad'])
    return sum(sum(v) / len(v) for v in games.values()) / len(games), len(games)


def recount(score, keep):
    rows = [r for r in score['rows'] if r['pair'] in keep]
    if not rows:
        raise SystemExit('No possible pair left to score')
    acc, games = accuracy(rows)
    return dict(pairs=len(rows), games=games, pair_accuracy=acc, ties=sum(r['good'] == r['bad'] for r in rows),
                all_pairs=len(score['rows']), all_pair_accuracy=accuracy(score['rows'])[0])


if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('--twins', required=True); p.add_argument('--out', required=True); p.add_argument('scores', nargs='+')
    a = p.parse_args(); twins = Path(a.twins)
    fen = {b['id']: b['fen'] for b in map(json.loads, open(twins / 'boards.jsonl', encoding='utf8'))}
    index = json.load(open(twins / 'pairs-index.json', encoding='utf8'))
    keep = {q['pair'] for q in index if possible(fen[q['good']]) and possible(fen[q['bad']])}
    out = {}
    for f in a.scores:
        s = json.load(open(f, encoding='utf8')); out[Path(f).stem] = recount(s, keep)
        assert abs(out[Path(f).stem]['all_pair_accuracy'] - s['pair_accuracy']) < 1e-9, f'{f}: cannot reproduce the saved score'
    json.dump(out, open(a.out, 'w'), indent=1)
    print(f'{len(keep)} of {len(index)} pairs kept, {len(out)} score files recounted')
