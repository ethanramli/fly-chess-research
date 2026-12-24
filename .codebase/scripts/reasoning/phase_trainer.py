#!/usr/bin/env python3
"""Trains and scores every arm of Phase B, C1 or C2 for one wiring, seed and memory (rules: research/reports/phases-b-to-c2/README.md).

usage: phase_trainer.py --config CONFIG.json --wiring fly --memory whiten0.01 --seed 37 --phase B|C1|C2 --out OUT.json [--times 1]

CONFIG holds: trials (labelled taught moves), sets (folder of pair sets), taught {wiring: folder}, new {wiring: folder},
taught_eyes, new_eyes, eye_width, arms (folder template with {w} {m} {s}), shuffled_arms (same, Phase A with shuffled feedback),
retention {wiring: twin folder}, retention_pairs (list of [good key, bad key]).
A row id below the taught row count is a taught row; above it, a new row. OUT.npz keeps picks, outcomes and full-fly memories for the replay.
"""
import argparse, glob, json
from pathlib import Path

import numpy as np

KC, ETA, T, BLOCK = 5177, 0.3, 1.0, 96
REPO = Path(__file__).resolve().parents[3]
IDEAS = {'B': ['quiet'], 'C1': ['idea-1', 'idea-2'], 'C2': ['idea-1', 'idea-2', 'idea-3']}
DEV = {'quiet': 'dev-b', 'idea-1': 'dev-idea-1', 'idea-2': 'dev-idea-2', 'idea-3': 'dev-idea-3'}
TESTS = {'B': ['test-b'], 'C1': ['test-c1-pin', 'test-c1-recapture'], 'C2': ['test-c2-pin', 'test-c2-recapture', 'test-c2-value']}
RATES = (1e-4, 1e-3, 1e-2)


def wiring():
    z = np.load(REPO / '.cache/sparse-memory-matrices.npz'); keep = z['types'] != 'MBON22'
    return (z['KM'][:, keep] > 0).astype(np.float32), z['VAL'][keep].astype(np.float32)


def schedule(ideas, run, n):
    """The idea of each trial. Run 0: in order. Run 1: last idea first. Run 2: alternating blocks of 96."""
    if run == 2: return [i for _ in range(n // BLOCK) for i in ideas for _ in range(BLOCK)]
    order = ideas if run == 0 else [ideas[-1]] + ideas[:-1]
    return [i for i in order for _ in range(n)]


def board_trials(groups, n, rng):
    """n trials of (rows, outcomes), only from boards with both a good and a bad move, reshuffled each time round."""
    mixed = [(np.array([r for r, _ in g]), np.array([1 if o else -1 for _, o in g])) for g in groups if len({o for _, o in g}) == 2]
    out = []
    while len(out) < n: out += [mixed[i] for i in rng.permutation(len(mixed))]
    return out[:n]


def train(W, Mk, v, trials, seed, plastic=True):
    """Yields the memory and the picks so far after each block of 96. trials: (Z, outcomes)."""
    W, r, picks = W.copy(), np.random.default_rng([seed, 77]), []
    for t, (Z, o) in enumerate(trials):
        h = np.tanh(Z @ W); s = h @ v; p = np.exp((s - s.max()) / T); u = r.random()  # one draw per trial keeps arms in step
        j = min(int(np.searchsorted(np.cumsum(p) / p.sum(), u)), len(s) - 1); picks.append(j)
        if plastic:
            z, hh = Z[j], h[j]
            W += np.outer(z / (z @ z), ETA * (o[j] - np.tanh(s[j])) * v * (1 - np.abs(hh))).astype(np.float32) * Mk
        if (t + 1) % BLOCK == 0: yield W.copy(), list(picks)


def right(score, pairs):
    """pairs: (n, 2) positions of good and bad in score. A tie counts as wrong."""
    a, b = score[pairs[:, 0]], score[pairs[:, 1]]
    return a - b > 1e-9


def snapshot(counts):
    """counts: checkpoints x development sets. Most correct in total, earliest on a tie; a drop of more than 10% in any set bars a checkpoint."""
    c = np.asarray(counts); ok = [i == 0 or bool(np.all(c[i] >= .9 * c[i - 1])) for i in range(len(c))]
    return max((i for i in range(len(c)) if ok[i]), key=lambda i: (c[i].sum(), -i))


class Rows:
    """Taught and new rows of one kind of input, by row id."""
    def __init__(self, taught, new, width):
        self.a, self.b = (np.memmap(p, dtype='<f4', mode='r').reshape(-1, width) for p in (taught, new)); self.n = len(self.a)

    def __call__(self, ids):
        ids = np.asarray(ids); out = np.empty((len(ids), self.a.shape[1]), np.float32); m = ids < self.n
        out[m] = self.a[ids[m]]; out[~m] = self.b[ids[~m] - self.n]
        return out


def logistic(X, y, lr, order, w=None, b=0.0):
    """One pass over X[order]; yields weights after each block of 96 rows and at the end."""
    w = np.zeros(X.shape[1]) if w is None else w.copy()
    for i, (j, t) in enumerate(zip(order, y)):
        x = X[j]; g = t - 1 / (1 + np.exp(-(x @ w + b))); w += lr * g * x; b += lr * g
        if (i + 1) % BLOCK == 0: yield w.copy(), b
    if (i + 1) % BLOCK: yield w.copy(), b


def recall(cues, values, X):
    """Answer of the most similar stored cue (cosine), as similarBoardRecall does; the latest answer for a cue replaces earlier ones."""
    c = cues / (np.linalg.norm(cues, axis=1, keepdims=True) + 1e-12); q = X / (np.linalg.norm(X, axis=1, keepdims=True) + 1e-12)
    return values[(q @ c.T).argmax(1)].astype(float)


def last_by_row(rows, outcomes):
    d = dict(zip(rows.tolist(), outcomes.tolist())); return np.array(list(d)), np.array(list(d.values()))


def one(pattern): return glob.glob(glob.escape(pattern[0]) + pattern[1])[0]


def main():
    ap = argparse.ArgumentParser()
    for a in ('--config', '--wiring', '--memory', '--phase', '--out'): ap.add_argument(a, required=True)
    ap.add_argument('--seed', type=int, required=True); ap.add_argument('--times', type=int, default=1)
    a = ap.parse_args(); C = json.loads(Path(a.config).read_text()); ideas = IDEAS[a.phase]; run = (a.seed - 37) % 3; n = 480 * a.times
    Mk, v = wiring(); arm = C['arms'].format(w=a.wiring, m=a.memory, s=a.seed); S = np.load(f'{arm}/savew-s{a.seed}.npz')
    tw = S['whiten'] if S['whiten'].size > 1 else None
    kc = Rows(f"{C['taught'][a.wiring]}/kc-cache.f32", f"{C['new'][a.wiring]}/kc-cache.f32", KC); eye = Rows(C['taught_eyes'], C['new_eyes'], C['eye_width'])
    key = {k: i + kc.n for i, k in enumerate(json.loads(Path(C['new'][a.wiring], 'keys.json').read_text())['rows'])}
    def Z(ids):
        x = (kc(ids) - S['mu']) / S['sd']; return (x @ tw if tw is not None else x).astype(np.float32)

    # practice trials: the same for every arm of this run
    rng = np.random.default_rng([a.seed, 5]); per = {}
    labels = [json.loads(l) for l in open(C['trials'])]; read = lambda name: [json.loads(l) for l in open(f"{C['sets']}/{name}/pairs.jsonl")]
    for i in ideas:
        if i == 'idea-2':
            q = [(np.array([key[f'train-idea-2:{k}:{side}|{p["move"]}']]), np.array([o])) for k, p in enumerate(read('train-idea-2')) for side, o in (('good', 1), ('bad', -1))]
            t = []
            while len(t) < n: t += [q[x] for x in rng.permutation(len(q))]
            per[i] = t[:n]
        else:
            g = {}
            for d in labels:
                if i in d['sets']: g.setdefault(d['id'], []).append((d['row'], d['sets'][i]))
            per[i] = board_trials(list(g.values()), n, rng)
    plan = schedule(ideas, run, n); seen = {i: 0 for i in ideas}; trials = []
    for i in plan: trials.append((i, *per[i][seen[i]])); seen[i] += 1
    shuffled = {}
    for i in ideas:  # deal a task's outcomes over all its candidate moves once
        d = {int(r): int(o) for rows, os_ in per[i] for r, o in zip(rows, os_)}; shuffled |= {(i, r): o for r, o in zip(d, rng.permutation(list(d.values())))}
    cells = rng.permutation(KC); random_o = {}
    for i, rows, _ in trials:
        for r in rows: random_o.setdefault((i, int(r)), int(rng.choice([-1, 1])))
    cache = {}
    def z_of(rows):
        k = rows.tobytes()
        if k not in cache: cache[k] = Z(rows)
        return cache[k]
    def make(taught, feedback='true'):
        out = []
        for i, rows, o in trials:
            z = z_of(rows)
            if i not in taught: out.append((z[:, cells], np.array([random_o[i, int(r)] for r in rows])))
            else: out.append((z, o if feedback == 'true' else np.array([shuffled[i, int(r)] for r in rows])))
        return out

    # development and test pairs
    ids, where = [], {}
    def pairs(name):
        at = []
        for k, p in enumerate(read(name)):
            at.append([len(ids), len(ids) + 1]); ids.extend(key[f'{name}:{k}:{s}|{p["move"]}'] for s in ('good', 'bad'))
        where[name] = np.array(at)
    for i in ideas: pairs(DEV[i])
    for t in TESTS[a.phase]: pairs(t)
    ZE, XE = Z(ids), eye(ids); tests = np.vstack([where[t] for t in TESTS[a.phase]])
    kept = None
    if a.phase == 'B':
        f = C['retention'][a.wiring]; rk = {k: i for i, k in enumerate(json.loads(Path(f, 'keys.json').read_text())['rows'])}
        R = np.memmap(f'{f}/kc-cache.f32', dtype='<f4', mode='r').reshape(-1, KC); rp = json.loads(Path(C['retention_pairs']).read_text())
        x = (np.array(R[[rk[k] for p in rp for k in p]]) - S['mu']) / S['sd']; kept = ((x @ tw if tw is not None else x).astype(np.float32), np.arange(2 * len(rp)).reshape(-1, 2))

    res, saved = {}, {}
    score = lambda W, z: np.tanh(z @ W) @ v
    def fly(name, W0, taught, feedback='true', plastic=True):
        judge = [DEV[i] for i in (taught if taught and feedback == 'true' and plastic else ideas)]; every = [DEV[i] for i in ideas]
        s0 = score(W0, ZE); steps = list(train(W0, Mk, v, make(taught, feedback), a.seed, plastic)); S_ = [score(W, ZE) for W, _ in steps]
        dev = [{d: int(right(s, where[d]).sum()) for d in every} for s in S_]; k = snapshot([[c[d] for d in judge] for c in dev]); s = S_[k]
        res[name] = dict(checkpoint=(k + 1) * BLOCK, dev=dev, dev0={d: int(right(s0, where[d]).sum()) for d in every}, test0=right(s0, tests).tolist(), right=right(s, tests).tolist(),
                         retention={d: dev[k][d] / max(1, max(c[d] for c in dev[:k + 1])) for d in judge})
        if kept: res[name]['phase_a_pairs'] = [int(right(score(W, kept[0]), kept[1]).sum()) for W in (W0, steps[k][0])]
        saved[f'{name}|picks'] = np.array(steps[-1][1]); saved[f'{name}|scores'] = s
        return steps[k][0], s, steps[-1][1], k

    if a.phase == 'B':
        U = np.load(f"{C['shuffled_arms'].format(w=a.wiring, m=a.memory, s=a.seed)}/savew-s{a.seed}.npz")
        full = fly('full', S['W'][-1], ideas); fly('fresh', S['W'][0], ideas); fly('shuffled', U['W'][-1], ideas); fly('plasticity-off', S['W'][-1], ideas, plastic=False)
    else:
        W0 = S['W'][0]; full = fly('full', W0, ideas); fly('fresh', W0, []); fly('shuffled', W0, ideas, 'shuffled'); fly('plasticity-off', W0, ideas, plastic=False)
        sums = [fly(f'only-{i}', W0, [i])[1] for i in ideas]
        if a.phase == 'C2':
            for i in ideas: fly('without-' + i, W0, [x for x in ideas if x != i])
        res['fixed-sum'] = dict(right=right(np.sum(sums, 0), tests).tolist())
    saved |= {'full|W': full[0], 'full|start': S['W'][-1] if a.phase == 'B' else S['W'][0]}

    # raw-eye arms replay the full fly's picks and feedback
    rows = np.array([t[1][j] for t, j in zip(trials, full[2])]); o = np.array([t[2][j] for t, j in zip(trials, full[2])]); prior = (np.zeros(0, int), np.zeros(0, int))
    saved |= {'practice|rows': np.concatenate([t[1] for t in trials]), 'practice|outcomes': np.concatenate([t[2] for t in trials])}  # every candidate move, for the reader check
    saved |= {'full|rows': rows, 'full|outcomes': o, 'full|ideas': np.array([t[0] for t in trials])}
    if a.phase == 'B':
        ev = np.load(one((arm, '/*.events.npz'))); m = ev['skipped'] == 0; prior = (ev['row'][m].astype(int), ev['o_used'][m].astype(int))
    allrows = np.concatenate([prior[0], rows]); u, inv = np.unique(allrows, return_inverse=True); X = eye(u); mu, sd = X.mean(0), X.std(0) + 1e-6; X = (X - mu) / sd; E = (XE - mu) / sd
    dev_of = lambda s: [int(right(s, where[DEV[i]]).sum()) for i in ideas]; best = None; n0 = len(prior[0])
    for lr in RATES:
        w = b = None
        if n0:
            for w, b in logistic(X, (prior[1] > 0).astype(float), lr, inv[:n0]): pass
        ck = [E @ w_ + b_ for w_, b_ in logistic(X, (o > 0).astype(float), lr, inv[n0:], w, b or 0.0)]; c = [dev_of(s) for s in ck]; k = snapshot(c)
        if best is None or sum(c[k]) > best[0]: best = (sum(c[k]), lr, k, ck[k], c)
    res['simple-learner'] = dict(right=right(best[3], tests).tolist(), rate=best[1], checkpoint=(best[2] + 1) * BLOCK, dev=best[4])
    cut = (full[3] + 1) * BLOCK; best = None  # recall holds what the fly had seen by its snapshot
    for label, r_, o_ in [('phase', rows[:cut], o[:cut])] + ([('with Phase A', np.concatenate([prior[0], rows[:cut]]), np.concatenate([prior[1], o[:cut]]))] if n0 else []):
        r1, o1 = last_by_row(r_, o_); s = recall(eye(r1), o1, XE); d = sum(dev_of(s))
        if best is None or d > best[0]: best = (d, label, s)
    res['similar-board'] = dict(right=right(best[2], tests).tolist(), stored=best[1], dev=best[0])
    cues = eye(np.unique(np.concatenate([prior[0], *(t[1] for t in trials)]))); have = {c.tobytes() for c in cues}; hits = sum(x.tobytes() in have for x in XE)
    res['exact-recall'] = dict(right=[False] * len(tests), repeated_inputs=hits)
    same = sum(bool(np.array_equal(XE[g], XE[b])) or bool(np.array_equal(ZE[g], ZE[b])) for g, b in tests)
    groups = [t for t in TESTS[a.phase] for _ in where[t]]; info = [p for t in TESTS[a.phase] for p in read(t)]
    Path(a.out).parent.mkdir(parents=True, exist_ok=True); saved['test|pairs'] = tests; saved['test|ids'] = np.array(ids)
    np.savez_compressed(Path(a.out).with_suffix('.npz'), **saved)
    Path(a.out).write_text(json.dumps(dict(phase=a.phase, wiring=a.wiring, memory=a.memory, seed=a.seed, run=run + 1, trials=len(trials), groups=groups, kinds=[p.get('quietKind') for p in info],
        games=[p['gameId'] for p in info], twins_with_equal_input=same, arms=res)))
    print(a.phase, a.wiring, a.memory, a.seed, {k: sum(x['right']) for k, x in res.items()}, flush=True)


if __name__ == '__main__': main()
