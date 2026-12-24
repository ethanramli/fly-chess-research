"""stage_b88_fast.teach and delay against the plain loops of stage_b88_fixes.py on a small made-up problem. Needs Rust and numpy, no chess data.
Run: python -m pytest .codebase/tests/reasoning/test_stage_b88_fast.py -q"""
import os, shutil, sys
from pathlib import Path
import numpy as np
import pytest

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parents[1] / 'scripts' / 'reasoning')]

if not (shutil.which('rustc') or shutil.which('rustc', path=os.path.join(os.environ.get('CARGO_HOME', ''), 'bin'))):
    pytest.skip('needs Rust', allow_module_level=True)
import stage_b88_fast as fast  # noqa: E402

KC, CELLS, PASSES, T, ETA = 120, 9, 30, 1.0, .3


def problem(seed, fb='true'):
    r = np.random.default_rng(seed); boards, cats, Z = {}, {}, {}
    for b in range(8):
        n = int(r.integers(1, 40))  # a board with one legal move is legal too
        boards[b] = [(100 * b + i, f'm{i}') for i in range(n)]; cats[b] = [('safe', 'unsafe', 'quiet', None)[k] for k in r.integers(4, size=n)]
        z = r.normal(size=(n, KC)).astype(np.float32); Z[b] = (z, (z.astype(np.float64) ** 2).sum(1))
    Mk = (r.random((KC, CELLS)) < .3).astype(np.float32); v = np.where(r.random(CELLS) < .5, -1, 1).astype(np.float32)
    outcome = lambda c: {'safe': 1., 'unsafe': -1., 'quiet': -1.}.get(c)
    return dict(v=v, boards=boards, cats=cats, Mk=Mk, FB=fb, PASSES=PASSES, T=T, ETA=ETA, STRICT=True, Zc=Z.get, outcome=outcome, lessons=[[0, 1, 2, 3, 4]], pool=[5, 6, 7], DELAY=5000)


def slow_teach(g, r, Lb, Ws, permc):
    v, Mk, picks = g['v'], g['Mk'], []; Wf = np.zeros_like(Ws)
    for _ in range(PASSES):
        for t in r.permutation(len(Lb)):
            b = Lb[t]; Z, zz = g['Zc'](b); H = np.tanh(Z @ (Ws + Wf)); s = H @ v
            p = np.exp((s - s.max()) / T); p /= p.sum(); j = int(r.choice(len(s), p=p))
            o = g['outcome'](g['cats'][b][permc[b][j]] if g['FB'] == 'shuffle' else g['cats'][b][j]); picks.append((b, j))
            if o is None: continue
            if g['FB'] == 'swap': o = -o
            Wf += np.outer(Z[j] / zz[j], ETA * (o - np.tanh(H[j] @ v)) * v * (1 - np.abs(H[j]))).astype(np.float32) * Mk
    return Wf, picks


def slow_delay(g, r, Ws):
    W = np.zeros_like(Ws); pool = g['pool']
    for _ in range(g['DELAY']):
        b = pool[int(r.integers(len(pool)))]; m = int(r.integers(len(g['boards'][b])))
        if r.random() < .1:
            o = 1. if r.random() < .5 else -1.; Z, zz = g['Zc'](b)
            W += np.outer(Z[m] / zz[m], ETA * o * g['v']).astype(np.float32) * g['Mk']
    return W


@pytest.mark.parametrize('seed', range(12))
def test_teach_and_delay_match_the_plain_loops(seed, monkeypatch):
    monkeypatch.setattr(fast, 'rows_of', lambda g, bs: (*map(np.concatenate, zip(*map(g['Zc'], bs))), np.cumsum([0] + [len(g['boards'][b]) for b in bs]).astype(np.int32)))
    fb = ('true', 'swap', 'shuffle')[seed % 3]; g = problem(seed, fb); Lb = [0, 1, 2, 3, 4]; q = np.random.default_rng(seed)
    permc = {b: q.permutation(len(g['cats'][b])) for b in Lb}; Ws = (q.normal(0, .05, g['Mk'].shape) * g['Mk']).astype(np.float32)
    a, b, ev = np.random.default_rng(seed), np.random.default_rng(seed), []
    W1, picks = slow_teach(g, a, Lb, Ws, permc); W2 = fast.teach(g, b, Lb, Ws, ev, 0, {x: x for x in Lb}, permc)
    assert picks == [(e[2], e[3]) for e in ev]
    assert np.abs(W1 - W2).max() < 2e-5
    assert np.array_equal(slow_delay(g, a, Ws), fast.delay(g, b, Ws))
    assert a.random() == b.random(), 'the random stream moved'


def test_rows_drives_and_overlaps_match_the_direct_sums():
    r = np.random.default_rng(1); ZT = r.normal(size=(300, 48)).astype(np.float32); Mk = (r.random((300, 7)) < .4).astype(np.float32)
    assert np.abs(fast.overlaps(ZT, Mk) - np.einsum('em,ec,ek->mck', ZT, Mk, ZT)).max() < 1e-3
    X = (r.normal(size=(200, 60)) * np.r_[np.full(5, 9.), np.full(55, .1)]).astype(np.float32); mu, sd = X.mean(0, np.float64), X.std(0, dtype=np.float64) + .5
    A = (X - mu) / sd; lam, U = np.linalg.eigh(A.T @ A / 200); P = U[:, ::-1][:, :2].copy(); boards = {b: [(20 * b + i, '') for i in range(20)] for b in range(10)}
    codes = {b: (r.random((20, 60)) < .1).astype(np.uint8) for b in boards}
    whole = lambda w: (U * (np.sqrt(lam.clip(0).mean()) / np.sqrt(lam.clip(0) + w * lam.clip(0).mean()))) @ U.T
    for proj, w, both in ((None, 0, 0), (P, 0, 0), (None, .01, 0), (None, 1, 0), (None, 0, 1)):
        g = dict(X=X, boards=boards, MU=mu, SD=sd, P=proj, WHITEN=w, BOTH=both, SPW=1.7, codes01=codes, _white=w and fast.Whiten(lam, U, w), lessons=[[3, 1], [7, 5]])
        want = np.concatenate([A[[i for i, _ in boards[b]]] for b in (7, 5)])
        if proj is not None: want = want - want @ P @ P.T
        if w: want = want @ whole(w)
        if both: want = np.hstack([want, 1.7 * np.concatenate([codes[7], codes[5]])])
        z, zz, off = fast.rows_of(g, [7, 5]); assert np.abs(z - want).max() < 1e-5 * np.abs(want).max() and np.allclose(zz, (want ** 2).sum(1), rtol=1e-5) and list(off) == [0, 20, 40]
        g['Mk'] = Mk = (r.random((want.shape[1], 7)) < .4).astype(np.float32); W = (r.normal(size=Mk.shape) * Mk).astype(np.float32)
        for k in (1, 2): assert np.allclose(fast.drive(g, k * W, 5), np.tanh(want[20:] @ (k * W)), atol=1e-4)


def test_rows_reads_what_a_map_of_the_file_gives(tmp_path):
    x = np.random.default_rng(2).normal(size=(30, 7)).astype('<f4'); x.tofile(tmp_path / 'x.f32'); X = fast.Rows(tmp_path / 'x.f32', 30, 7)
    for rows in ([3], [4, 5, 6], [0, 9, 10, 29], [8, 2, 3, 3]): assert np.array_equal(X[rows], x[rows])
    with pytest.raises(AssertionError): X[[29, 30]]


def test_fast_scores_match_the_original_scorer():
    """Cells that hardly vary around a large average are the hard case: rounding that average alone moved scores by 0.08."""
    import score_twin_pairs as st
    import score_twin_pairs_fast as sf
    assert st.dense_scores is not sf.dense_scores  # the original stays unpatched
    r = np.random.default_rng(3); n = 60; spread = 10. ** r.uniform(-6, -1, n)
    X = np.ascontiguousarray((r.uniform(.1, 1, n) + r.normal(size=(40, n)) * spread).astype(np.float32)); mu, sd = X.mean(0, np.float64), X.std(0, dtype=np.float64) + 1e-9
    P = np.linalg.qr(r.normal(size=(n, 2)))[0]; tw = r.normal(size=(n, n)) / 8; c01 = (r.random((3, n)) < .1).astype(np.float64); v = np.where(r.random(7) < .5, -1, 1)
    mv = [(i, '') for i in (4, 31, 17)]
    for proj, white, both in ((None, None, None), (P, None, None), (None, tw, None), (None, None, c01)):
        W = (r.normal(size=(n * (2 if both is not None else 1), 7)) / 8).astype(np.float32)
        a, b = (f(W, v, X, mv, mu, sd, proj, white, both, 1.7) for f in (st.dense_scores, sf.dense_scores)); assert np.abs(a - b).max() < 1e-4
