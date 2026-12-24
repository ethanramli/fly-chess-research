"""Fast path for stage_b88_fixes.py: same env settings, same command line, same output files, much less work.
It loads the original source and swaps the slow blocks, so every other line stays the original's. An edit to a swapped block stops this script
with an assert. Settings it does not cover run the original unchanged. Results agree to float rounding, not bit for bit, and
rounding can flip a borderline pick, after which a run takes another path.
  set ARM_DIR=<output folder>; python stage_b88_fast.py 37
Why it is fast:
  - each output cell reads a few hundred of the 5,177 Kenyon cells, and an update only matters through its overlap with the moves of the same
    lesson, so one lesson needs one overlap table, and groups of inputs that several output cells share are multiplied once;
  - the delay pulses never read the weights, so that phase is one running sum per Kenyon cell;
  - scaling, board lists and the eigenvectors are the same for every arm of a wiring, so they are kept in .cache/b88-fast."""
import ctypes, hashlib, json, os, pickle, shutil, subprocess, sys
from ctypes import c_float as F32, c_size_t as N, c_void_p as P
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
SRC = Path(os.environ.get('B88_SRC') or HERE / 'stage_b88_fixes.py')


def kernel():
    src, dll = HERE / 'stage_b88_kernel.rs', HERE / '__pycache__' / 'stage_b88_kernel.dll'; dll.parent.mkdir(exist_ok=True)
    if not dll.exists() or dll.stat().st_mtime < src.stat().st_mtime:
        rustc = shutil.which('rustc') or shutil.which('rustc', path=os.path.join(os.environ.get('CARGO_HOME', ''), 'bin'))
        if not rustc: raise SystemExit('rustc not found: install Rust from https://rustup.rs, or set CARGO_HOME')
        tmp = dll.with_suffix(f'.{os.getpid()}.dll')
        subprocess.run([rustc, '--edition=2021', '--crate-type=cdylib', '-Copt-level=3', '-Ctarget-cpu=haswell', '-Cpanic=abort', '-Cstrip=symbols', '-o', str(tmp), str(src)], check=True)
        try: os.replace(tmp, dll)
        except PermissionError: tmp.unlink()  # another run built and loaded it first
        (dll.parent / f'lib{tmp.name}.a').unlink(missing_ok=True)
    k = ctypes.CDLL(str(dll))
    k.teach.argtypes = [N] * 4 + [P] * 7 + [F32] * 2 + [P] * 7
    k.delay.argtypes = [P, N, N, P, N, P, P, ctypes.c_double, P]
    k.pack.argtypes = [P, N, N, P, P, P]
    k.drive.argtypes = [P, N, N, N, P, P, P, P]
    k.drive_raw.argtypes = [P, N, N, P, P, P]
    k.overlaps.argtypes = [P, N, N, N, P, P, P, P, P]
    k.scaled.argtypes = [P, N, N, P, P, P, N, P, P]
    for f in (k.teach, k.delay, k.scaled, k.overlaps, k.drive, k.drive_raw): f.restype = None
    return k


KERN = kernel()
ptr = lambda a: a.__array_interface__['data'][0]  # only an address: the caller keeps the array in a variable until the call is over


MEM = {}


def cached(smc, name, make, *key, data=None, keep=True):
    """make(), kept in memory and on disk under the data's own hash, so changed data can never reuse an old result."""
    d = smc.sm.REPO / '.cache' / 'b88-fast'; d.mkdir(parents=True, exist_ok=True)
    k = hashlib.sha256(repr((smc.kc_cache_sha256(Path(data or smc.DATA) / 'kc-cache.f32'), key)).encode()).hexdigest()[:16]
    f = d / f'{name}-{k}.pkl'
    if f in MEM: return MEM[f]
    if f.exists():
        with open(f, 'rb') as h: x = pickle.load(h)
    else:
        x = make(); tmp = f.with_suffix(f'.{os.getpid()}')
        with open(tmp, 'wb') as h: pickle.dump(x, h, protocol=5)
        os.replace(tmp, f)
    if keep: MEM[f] = x
    return x


def stamp(smc): return [((smc.DATA / f).stat().st_size, (smc.DATA / f).stat().st_mtime_ns) for f in ('keys.json', 'certificates.jsonl')]


class Rows:
    """The rows of a data file, read when asked for. Mapping the file kept up to 1.7 GB of it in this process's memory."""
    def __init__(s, path, n, width): s.file, s.filename, s.n, s.width = open(path, 'rb'), path, n, width
    def __len__(s): return s.n
    def __getitem__(s, rows):
        rows = np.asarray(rows); out = np.empty((len(rows), s.width), '<f4'); cut = [0, *(np.flatnonzero(np.diff(rows) != 1) + 1), len(rows)]
        for i, j in zip(cut, cut[1:]):  # neighbouring rows in one read
            s.file.seek(int(rows[i]) * s.width * 4); assert s.file.readinto(out[i:j]) == (j - i) * s.width * 4, f'{s.filename} is too short'
        return out


def load_data(smc):
    n, boards, cert = cached(smc, 'boards', lambda: (lambda X, b, c: (len(X), b, c))(*smc.load_data()), stamp(smc))
    return Rows(smc.DATA / 'kc-cache.f32', n, smc.KC_N), boards, cert


def fens(smc):
    """First position text of every board id, as the original collects it for SAVEW."""
    def make():
        out = {}
        for line in open(smc.DATA / 'certificates.jsonl', encoding='utf8'):
            o = json.loads(line)
            if 'uci' in o and not out.get(o['id']): out[o['id']] = o.get('proof', {}).get('certificate', {}).get('rootFen', '') or ''
        return out
    return cached(smc, 'fens', make, stamp(smc))


def scaling(smc, X, boards, fit, data=None):
    def make():
        n, s1, s2 = 0, np.zeros(smc.KC_N), np.zeros(smc.KC_N)
        for b in fit:
            A = np.asarray(X[[i for i, _ in boards[b]]], np.float64); n += len(A); s1 += A.sum(0); s2 += (A * A).sum(0)
        mu = s1 / n
        return mu, np.sqrt(np.maximum(s2 / n - mu * mu, 0)) + 1e-9
    return cached(smc, 'scaling', make, fit, data=data)


def spectrum(smc, X, sel, mu, sd, K):
    """Eigenvalues, eigenvectors and the sparse-part scale of the label-free sample."""
    def make():
        S, q = np.empty((len(sel), len(mu))), np.empty(len(sel))
        for i in range(0, len(sel), 2000):
            S[i:i + 2000] = (np.asarray(X[sel[i:i + 2000]], np.float64) - mu) / sd; q[i:i + 2000] = (S[i:i + 2000] ** 2).sum(1)
        C = S.T @ S / len(S); del S  # 800 MB, not needed for the slow step
        return (*np.linalg.eigh(C), float(np.sqrt(q.mean() / K)))
    return cached(smc, 'spectrum', make, sel, K, keep=False)  # 200 MB


class Whiten:
    """The whitening matrix is c times identity minus something small in nearly every direction, so only the others are multiplied. What is left
    out is below 1e-7 of the total, about the rounding of the single-precision rows it makes. The product cancels most of its input, so it runs in
    double precision: rounding the input first leaves errors a hundred times larger."""
    def __init__(s, lam, U, w):
        lp = lam.clip(0); f = np.sqrt(lp.mean()) / np.sqrt(lp + w * lp.mean()); s.c = 1 / np.sqrt(w)
        o = np.argsort(-lp); left = np.sqrt(np.cumsum(((f - s.c) ** 2 * lp)[o][::-1])[::-1] / (f * f * lp).sum()); o = o[left > 1e-7]
        V = U[:, o] * np.sqrt(s.c - f[o]); s.full = -(V @ V.T); s.full[np.diag_indices(len(U))] += s.c; s.v = V
    def apply(s, A): return (s.c * A - (A @ s.v) @ s.v.T).astype(np.float32)


def scaled(X, rows, mu, sd, proj=None):
    """The rows' scaled activity without the directions in proj, in single precision, and its squared lengths."""
    x, z, zz = np.ascontiguousarray(X[rows], np.float32), np.empty((len(rows), len(mu)), np.float32), np.empty(len(rows))
    p = np.empty((0, len(mu))) if proj is None else np.ascontiguousarray(proj.T, np.float64)
    KERN.scaled(ptr(x), len(rows), len(mu), ptr(mu), ptr(sd), ptr(p), len(p), ptr(z), ptr(zz))
    return z, zz


def rows_of(g, bs):
    """Zc of the original for several boards at once: move rows, squared lengths, and where each board starts."""
    rows = [i for b in bs for i, _ in g['boards'][b]]
    if g['WHITEN']: z = np.concatenate([g['_white'].apply((np.asarray(g['X'][rows[i:i + 1000]], np.float64) - g['MU']) / g['SD']) for i in range(0, len(rows), 1000)])
    else: z, zz = scaled(g['X'], rows, g['MU'], g['SD'], g['P'])
    if g['BOTH']: z = np.hstack([z, (g['SPW'] * np.concatenate([g['codes01'][b] for b in bs])).astype(np.float32)])
    if g['WHITEN'] or g['BOTH']: zz = np.einsum('ij,ij->i', z, z, dtype=np.float64)
    return z, zz, np.cumsum([0] + [len(g['boards'][b]) for b in bs]).astype(np.int32)


def lesson(g, L):
    """One lesson's moves: inputs x moves padded to a multiple of 16 moves, squared lengths, where each board starts."""
    c = g.setdefault('_lessons', {})
    if L not in c: z, zz, off = rows_of(g, g['lessons'][L]); c[L] = np.pad(z, ((0, -len(z) % 16), (0, 0))).T.copy(), zz, off
    return c[L]


def of_mask(name, make):
    """make(Mk), done once per wiring mask."""
    def get(Mk):
        old = MEM.get(name)
        if old is None or old[0] is not Mk: MEM[name] = old = Mk, old[1] if old and np.array_equal(old[0], Mk) else make(Mk)
        return old[1]
    return get


def groups(Mk, add=4):
    """Output cells share most of their inputs, so groups of inputs are multiplied once and added up. Returns the arrays the Rust side reads: the
    inputs of every set and the later sets it adds. The output cells come first. add: the cost of one addition, counted in inputs multiplied."""
    S = Mk.T > 0; parts = [[] for _ in S]
    while True:
        n = S.astype(np.float32) @ S.T.astype(np.float32); np.fill_diagonal(n, 0); i, j = np.unravel_index(n.argmax(), n.shape)
        if n[i, j] <= 2 * add: break
        both = S[i] & S[j]; S[i] &= ~both; S[j] &= ~both; parts[i].append(len(S)); parts[j].append(len(S)); parts.append([]); S = np.vstack([S, both])
    arr = lambda x: np.asarray(x, np.int32); ends = lambda n: arr(np.cumsum([0, *n]))
    return arr(np.nonzero(S)[1]), ends(S.sum(1)), arr(sum(parts, [])), ends(map(len, parts))


shared = of_mask('shared', groups)


def overlaps(ZT, Mk):
    """g[m][c][k]: overlap of move rows m and k over the inputs of output cell c. The next call reuses the memory."""
    R, C = ZT.shape[1], Mk.shape[1]; idx, ends, part, start = shared(Mk)
    if MEM.get('table', np.empty(0)).size < R * C * R: MEM['table'] = np.empty(R * C * R, np.float32)
    KERN.overlaps(ptr(ZT), R, len(ends) - 1, C, *map(ptr, (idx, ends, part, start, MEM['table'])))
    return MEM['table'][:R * C * R].reshape(R, C, R)


SEEN = [None, {}]  # the last weights drives() saw, and its answers for them
reach = of_mask('reach', lambda Mk: (np.nonzero(Mk)[1].astype(np.int32), np.concatenate([[0], (Mk > 0).sum(1).cumsum()]).astype(np.int32)))


def drives(g, W, L):
    """Z @ W for one lesson as cells x moves, remembered while the weights stay the same: the original asks board by board, several times in a row."""
    ZT = lesson(g, L)[0]; cell, at = reach(g['Mk'])
    if SEEN[0] is None or len(SEEN[0]) != len(cell): SEEN[0] = np.full(len(cell), np.nan, np.float32)
    if KERN.pack(ptr(W), *W.shape, ptr(cell), ptr(at), ptr(SEEN[0])): SEEN[1] = {}
    if L not in SEEN[1]:
        SEEN[1][L] = o = np.empty((W.shape[1], ZT.shape[1]), np.float32); KERN.drive(ptr(ZT), *ZT.shape, len(o), ptr(cell), ptr(at), ptr(SEEN[0]), ptr(o))
    return SEEN[1][L]


def drive(g, W, b):
    """tanh(Z @ W) for one board."""
    L, i = next((L, bs.index(b)) for L, bs in enumerate(g['lessons']) if b in bs); a = drives(g, W, L); off = lesson(g, L)[2]
    return np.tanh(a[:, off[i]:off[i + 1]].T)


def teach(g, r, Lb, Ws, ev, L, bpos, permc):
    """The teaching loop of one lesson. Returns the fast store and appends the same event rows."""
    v, boards, cats, Mk, FB, PASSES = (g[k] for k in ('v', 'boards', 'cats', 'Mk', 'FB', 'PASSES'))
    ZT, zz, off = lesson(g, L); R, RP, C = len(zz), ZT.shape[1], Mk.shape[1]; A = drives(g, Ws, L).copy()
    G = overlaps(ZT, Mk)
    true = [[0 if g['outcome'](x) is None else int(g['outcome'](x)) for x in cats[b]] for b in Lb]
    used = [[t[permc[b][j]] for j in range(len(t))] if FB == 'shuffle' else t for b, t in zip(Lb, true)]
    out = np.zeros(RP, np.int8); out[:R] = [(-o if FB == 'swap' else o) for t in used for o in t]
    zz = np.pad(zz, (0, RP - R), constant_values=1.)
    bd, u = np.empty((PASSES, len(Lb)), np.int32), np.empty((PASSES, len(Lb)))
    for p in range(PASSES):
        bd[p] = r.permutation(len(Lb)); u[p] = r.random(len(Lb))  # choice() draws one number per step
    n = bd.size; J, TOP = np.empty(n, np.int32), np.empty(n, np.int32); SJ, ST, PJ = (np.empty(n, np.float32) for _ in range(3))
    coef = np.zeros((RP, C)); bd, u = bd.ravel(), u.ravel()
    KERN.teach(n, len(Lb), C, RP, *map(ptr, (bd, u, off, G, zz, A, v)), g['T'], g['ETA'], *map(ptr, (out, coef, J, TOP, SJ, ST, PJ)))
    if g['STRICT']:
        for t, (b, j, top, sj, st, pj) in enumerate(zip(bd.tolist(), J.tolist(), TOP.tolist(), SJ.tolist(), ST.tolist(), PJ.tolist())):
            o, m = int(out[off[b] + j]), boards[Lb[b]][j]
            ev.append((L, t // len(Lb), bpos[Lb[b]], j, m[0], top, sj, st, pj, true[b][j], o, int(o == 0), m[1]))
    return ZT @ (coef / zz[:, None]).astype(np.float32) * Mk


def delay(g, rd, Ws):
    pool, v = g['pool'], g['v']
    assert set(np.abs(v)) == {1}, 'the delay shortcut needs output signs of +1 or -1'
    z, zz, off = rows_of(g, pool); acc = np.zeros(len(Ws), np.float32)
    KERN.delay(rd.bit_generator.ctypes.bit_generator, g['DELAY'], len(pool), ptr(off), len(Ws), ptr(z), ptr(zz), float(np.float32(g['ETA'])), ptr(acc))
    return acc[:, None] * v * g['Mk']


SWAPS = [  # (first text of the block, first text after it, what runs instead)
    ('X, boards, cert = smc.load_data()\n', 'fam, walk', 'X, boards, cert = _fast.load_data(smc)\n'),
    ('    _n, _s1, _s2 = 0, np', '    if BOTH:\n        codes01', '''    MU, SD = _fast.scaling(smc, X, boards, _fit)
    if PROJ or WHITEN or BOTH:
        _rows = sorted(i for bb in _fit for i, _ in boards[bb])
        _pick = np.sort(np.random.default_rng(20261222).choice(len(_rows), size=min(20000, len(_rows)), replace=False))
        lam, U, _spw = _fast.spectrum(smc, X, [_rows[k] for k in _pick], MU, SD, K)
        if PROJ: P = U[:, ::-1][:, :PROJ].copy()
        if WHITEN: _white = _fast.Whiten(lam, U, WHITEN); TW = _white.full
        if BOTH: SPW = _spw
        del U
'''),
    ('np.argsort(-D, 1)[:, :k]', ', 1, 1); out[bb]', 'np.argpartition(-D, k - 1, 1)[:, :k]'),  # the same k highest cells, unsorted
    ('        return np.tanh(Zc(b)[0] @ W)\n', '    return np.tanh(W[idx', '        return _fast.drive(globals(), W, b)\n'),
    ('        Wf = np.zeros_like(Ws)\n        npos', '        fast.append(', '        Wf = _fast.teach(globals(), r, Lb, Ws, ev, L, bpos, permc)\n'),
    ('    Wd = np.zeros_like(Ws)\n', '    if SINGLE:\n', '    Wd = _fast.delay(globals(), rd_, Ws)\n'),
    ('        fen_of = {}\n', '        mv_board, mv_uci', '        fen_of = _fast.fens(smc)\n'),
    ('        np.savez_compressed(SAVEW, ', 'W=np.stack', '        np.savez(SAVEW, '),  # same content, larger file
]


def load(src=SRC):
    """The original as a namespace with the slow blocks swapped, read under the current env."""
    text, e = Path(src).read_text(encoding='utf-8'), os.environ.get
    if e('SINGLE') == '1' and e('CODE') in ('dense', 'both') and e('DOP') == 'lin' and e('RULE', 'local') == 'local' and e('FB', 'true') != 'off':
        for a, b, new in SWAPS:
            assert text.count(a) == 1, f'the original changed, update SWAPS: {a[:60]!r}'
            i = text.index(a); text = text[:i] + new + text[text.index(b, i + len(a)):]
    g = {'__name__': 'stage_b88', '__file__': str(Path(e('ARM_DIR', '.')).resolve() / 'x'), '_fast': sys.modules[__name__]}
    exec(compile(text, str(src), 'exec'), g)
    return g


if __name__ == '__main__':
    g = load()
    for sd in [int(x) for x in sys.argv[1:]] or [1, 2]: g['run'](sd)
