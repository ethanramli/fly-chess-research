#!/usr/bin/env python3
"""Score twin pairs with a frozen trained memory (rules: research/reports/phase-a-pilot/README.md).

Usage:
  python score_twin_pairs.py --train-data BOARDS_DIR --twins TWIN_DIR --weights SAVEW.npz
                             [--snapshot last|first] [--test-n 480] --out OUT.json
  python score_twin_pairs.py --compare A.json B.json [--resamples 10000] [--seed 20261219] --out OUT.json

Codes follow stageB86.build_codes_fit: each board's Kenyon rows are centred over its own moves, z-scored with the
mean and spread of the training boards outside the test family, and cut to the 256 highest cells. A move's score is
tanh(sum of the store over its cells) @ v. Code check: the codes rebuilt here for every taught board must equal the
codes saved in the weights file.
"""
import argparse
import hashlib
import json
from collections import OrderedDict, defaultdict
from pathlib import Path

import numpy as np

KC_N, K, SPLIT_SEED, TUNE_MIN = 5177, 256, 2026, 60


def sha(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


def load(folder):
    # Same reading as sparse_memory_chess.load_data, for any folder.
    folder = Path(folder)
    rows = json.loads((folder / 'keys.json').read_text(encoding='utf8'))['rows']
    assert rows[0] == 'blank'
    X = np.memmap(folder / 'kc-cache.f32', dtype='<f4', mode='r', shape=(len(rows), KC_N))
    cert = {}
    with open(folder / 'certificates.jsonl', encoding='utf8') as f:
        for line in f:
            o = json.loads(line)
            if 'uci' in o:
                cert[(o['id'], o['uci'])] = o['category']
    boards = OrderedDict()
    for i in range(1, len(rows)):
        board, _, uci = rows[i].partition('|')
        boards.setdefault(board, []).append((i, uci))
    return X, boards, cert


def families(boards, test_n):
    # Same as sparse_memory_chess.make_families.
    games = OrderedDict()
    for b in boards:
        games.setdefault(b.split(':')[0], []).append(b)
    names = sorted(games)
    np.random.default_rng(SPLIT_SEED).shuffle(names)
    fam, counts = {}, {'tune': 0, 'test': 0, 'delay': 0}
    for g in names:
        f = 'tune' if counts['tune'] < TUNE_MIN else 'test' if counts['test'] < test_n else 'delay'
        for b in games[g]:
            fam[b] = f
            counts[f] += 1
    return fam


def centred(X, rows):
    A = np.asarray(X[rows], dtype=np.float64)
    return A - A.mean(0)


def fit_stats(X, boards, fit):
    n, s1 = 0, np.zeros(KC_N)
    for b in fit:
        s1 += centred(X, [i for i, _ in boards[b]]).sum(0)
        n += len(boards[b])
    mu, ss = s1 / n, np.zeros(KC_N)
    for b in fit:
        ss += ((centred(X, [i for i, _ in boards[b]]) - mu) ** 2).sum(0)
    return mu, np.sqrt(ss / n) + 1e-9


def cells(X, mv, mu, sd, k=K):
    D = (centred(X, [i for i, _ in mv]) - mu) / sd
    C = np.zeros(D.shape, np.uint8)
    np.put_along_axis(C, np.argsort(-D, 1)[:, :k], 1, 1)
    return np.nonzero(C)[1].reshape(len(mv), k)


def move_scores(W, v, idx):
    return np.tanh(W[idx].sum(1)) @ v


def dense_stats(X, boards, fit):
    # stage_b87_dense.py CODE=dense: mean and spread over every row of the fit boards, no per-board centring.
    n, s1, s2 = 0, np.zeros(KC_N), np.zeros(KC_N)
    for b in fit:
        A = np.asarray(X[[i for i, _ in boards[b]]], np.float64)
        n += len(A); s1 += A.sum(0); s2 += (A * A).sum(0)
    mu = s1 / n
    return mu, np.sqrt(np.maximum(s2 / n - mu * mu, 0)) + 1e-9


def dense_scores(W, v, X, mv, mu, sd, proj=None, tw=None, c01=None, spw=0.0):
    # proj: PROJ directions removed; tw: whitening matrix; c01: 0/1 sparse code appended as spw * c01 (CODE=both).
    Z = (np.asarray(X[[i for i, _ in mv]], np.float64) - mu) / sd
    if proj is not None:
        Z = Z - (Z @ proj) @ proj.T
    if tw is not None:
        Z = Z @ tw
    if c01 is not None:
        Z = np.hstack([Z, spw * c01])
    Z = Z.astype(np.float32)
    return np.tanh(Z @ W) @ v


def opponent_pieces(fen):
    placement, turn = fen.split()[:2]
    return sum(ch.isupper() if turn == 'b' else ch.islower() for ch in placement if ch.isalpha())


def top_safe_share(s, cats):
    # Share of safe moves among the top-scoring moves; None when the board lacks a safe or an unsafe move.
    if 'safe' not in cats or 'unsafe' not in cats:
        return None
    best = s == s.max()
    return float(np.mean([c == 'safe' for c, t in zip(cats, best) if t]))


def per_game_mean(values):
    by = defaultdict(list)
    for g, x in values:
        by[g].append(x)
    return {g: float(np.mean(x)) for g, x in by.items()}


def score(a):
    npz = np.load(a.weights)
    W = npz['W'][-1 if a.snapshot == 'last' else 0].astype(np.float64)
    v = npz['v'].astype(np.float64)

    Xt, bt, _ = load(a.train_data)
    fam = families(bt, a.test_n)
    code = str(npz['code']) if 'code' in npz.files else 'sparse'
    dense = code in ('dense', 'both')
    flat, mv_board, mv_idx = list(npz['boards']), npz['mv_board'], npz['mv_idx']
    if dense:
        # Code check: the saved scaling must equal the scaling rebuilt from the training boards.
        mu, sd = dense_stats(Xt, bt, [b for b in bt if fam[b] != 'test'])
        same = np.array_equal(mu, npz['mu']) and np.array_equal(sd, npz['sd'])
        code_check = {'code': code, 'scaling_equal': bool(same), 'pass': bool(same)}
        # 2026-12-22: transforms saved by stage_b88_fixes.py (absent in older files, which score as before).
        proj = npz['proj'].astype(np.float64) if 'proj' in npz.files and npz['proj'].size else None
        tw = npz['whiten'].astype(np.float64) if 'whiten' in npz.files and npz['whiten'].size else None
        both = code == 'both'
        spw = float(npz['spw']) if both else 0.0
        kk = int(npz['K']) if 'K' in npz.files else K
        steps = ['proj'] if proj is not None else []
        steps += ['whiten'] if tw is not None else []
        steps += ['sparse_append'] if both else []
        code_check['transform'] = '+'.join(steps) or 'none'
        if both:
            mu_s, sd_s = fit_stats(Xt, bt, [b for b in bt if fam[b] != 'test'])

            def sparse_01(X, mv):
                C01 = np.zeros((len(mv), KC_N))
                np.put_along_axis(C01, cells(X, mv, mu_s, sd_s, kk), 1., 1)
                return C01
            scores_of = lambda X, mv: dense_scores(W, v, X, mv, mu, sd, proj, tw, sparse_01(X, mv), spw)
        else:
            scores_of = lambda X, mv: dense_scores(W, v, X, mv, mu, sd, proj, tw)
    else:
        mu, sd = fit_stats(Xt, bt, [b for b in bt if fam[b] != 'test'])
        # Code check: rebuild the saved codes of every taught board.
        mismatched = 0
        for bi, b in enumerate(flat):
            mine = np.sort(cells(Xt, bt[b], mu, sd), 1)
            saved = np.sort(mv_idx[mv_board == bi], 1)
            mismatched += int(mine.shape != saved.shape or not np.array_equal(mine, saved))
        code_check = {'boards': len(flat), 'mismatched': mismatched, 'pass': mismatched == 0}
        scores_of = lambda X, mv: move_scores(W, v, cells(X, mv, mu, sd))

    # All-legal choice on the run's own taught boards (test family).
    _, _, cert_t = load(a.train_data)
    own = [top_safe_share(scores_of(Xt, bt[b]), [cert_t.get((b, u)) for _, u in bt[b]])
           for b in flat]
    own = [x for x in own if x is not None]

    X, boards, cert = load(a.twins)
    pairs = json.loads((Path(a.twins) / 'pairs-index.json').read_text(encoding='utf8'))
    fen = {}
    with open(Path(a.twins) / 'boards.jsonl', encoding='utf8') as f:
        for line in f:
            o = json.loads(line)
            fen[o['id']] = o['fen']
    s, legal = {}, []
    for b, mv in boards.items():
        s[b] = dict(zip([u for _, u in mv], scores_of(X, mv)))
        share = top_safe_share(np.array(list(s[b].values())), [cert.get((b, u)) for _, u in mv])
        if share is not None:
            legal.append((b.split(':')[0], share))
    rows, pair_vals, count_vals = [], [], []
    for p in pairs:
        sg, sb = s[p['good']][p['move']], s[p['bad']][p['move']]
        ng, nb = opponent_pieces(fen[p['good']]), opponent_pieces(fen[p['bad']])
        rows.append({'pair': p['pair'], 'game': p['game'], 'good': float(sg), 'bad': float(sb),
                     'correct': bool(sg > sb), 'count_correct': bool(ng < nb)})
        pair_vals.append((p['game'], float(sg > sb)))
        count_vals.append((p['game'], float(ng < nb)))
    pg, cg, lg = per_game_mean(pair_vals), per_game_mean(count_vals), per_game_mean(legal)
    return {
        'inputs': {'train_data': a.train_data, 'twins': a.twins, 'weights': a.weights, 'snapshot': a.snapshot,
                   'test_n': a.test_n, 'weights_sha256': sha(a.weights),
                   'twins_cache_sha256': sha(Path(a.twins) / 'kc-cache.f32'), 'script_sha256': sha(__file__)},
        'code_check': code_check,
        'pairs': len(rows), 'games': len(pg),
        'pair_accuracy': float(np.mean(list(pg.values()))),
        'count_reader_accuracy': float(np.mean(list(cg.values()))),
        'ties': int(sum(r['good'] == r['bad'] for r in rows)),
        'all_legal_twin_boards': {'boards': len(legal), 'games': len(lg),
                                  'safe_share': float(np.mean(list(lg.values()))) if lg else None},
        'all_legal_taught_boards': {'boards': len(own), 'safe_share': float(np.mean(own)) if own else None},
        'per_game': pg, 'per_game_count': cg, 'rows': rows,
    }


def compare(a):
    A, B = (json.loads(Path(p).read_text(encoding='utf8')) for p in a.compare)
    games = sorted(set(A['per_game']) & set(B['per_game']))
    d = np.array([A['per_game'][g] - B['per_game'][g] for g in games])
    r = np.random.default_rng(a.seed)
    boot = d[r.integers(0, len(d), (a.resamples, len(d)))].mean(1)
    lo, hi = np.quantile(boot, [0.025, 0.975])
    return {'a': a.compare[0], 'b': a.compare[1], 'games': len(games), 'lead': float(d.mean()),
            'lower': float(lo), 'upper': float(hi), 'resamples': a.resamples, 'seed': a.seed}


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--train-data'); p.add_argument('--twins'); p.add_argument('--weights')
    p.add_argument('--snapshot', choices=('last', 'first'), default='last')
    p.add_argument('--test-n', type=int, default=480)
    p.add_argument('--compare', nargs=2)
    p.add_argument('--resamples', type=int, default=10000); p.add_argument('--seed', type=int, default=20261219)
    p.add_argument('--out', required=True)
    a = p.parse_args()
    out = Path(a.out)
    if out.exists():
        raise SystemExit(f'{out} exists; scores are written once')
    res = compare(a) if a.compare else score(a)
    out.write_text(json.dumps(res, indent=1), encoding='utf8')
    print(json.dumps({k: v for k, v in res.items() if k not in ('per_game', 'per_game_count', 'rows')}, indent=1))


if __name__ == '__main__':
    main()
