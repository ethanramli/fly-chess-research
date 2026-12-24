"""score_twin_pairs.py with the repeated work kept: same command line, same output file.
The JSON files are read once, and the training scaling and the 600 MB file hash come from .cache. The spread, the removed directions and the
whitening go into the weights once instead of into every board, so scores agree to about 0.0001, not bit for bit."""
import functools, importlib.util, os, sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path[:0] = [os.environ.get('B88_DIR') or str(HERE), str(HERE), str(Path(os.environ.get('B88_DIR') or HERE).parent / 'neural-learning')]
import sparse_memory_chess as smc
import stage_b88_fast as fast

spec = importlib.util.find_spec('score_twin_pairs'); st = importlib.util.module_from_spec(spec); spec.loader.exec_module(st)  # a private copy: the original stays unpatched

sha, read, fit_stats, FOLD = st.sha, st.load, st.fit_stats, [None] * 4


@functools.lru_cache(None)
def load(folder):
    X, boards, cert = read(folder); return fast.Rows(X.filename, *X.shape), boards, cert


def dense_stats(X, boards, fit):
    return fast.scaling(smc, X, boards, fit, data=Path(X.filename).parent)


def sparse_stats(X, boards, fit):
    return fast.cached(smc, 'sparse-scaling', lambda: fit_stats(X, boards, fit), fit, data=Path(X.filename).parent)


def cells(X, mv, mu, sd, k=st.K):
    """The same k highest cells, unsorted: every caller sums over them or sorts them itself."""
    return np.argpartition((mu - st.centred(X, [i for i, _ in mv])) / sd, k - 1, 1)[:, :k]


def dense_scores(W, v, X, mv, mu, sd, proj=None, tw=None, c01=None, spw=0.0):
    if FOLD[0] is not W:
        F = W[:len(mu)] if tw is None else tw @ W[:len(mu)]
        if proj is not None: F = F - proj @ (proj.T @ F)
        F, m = F / sd[:, None], mu.astype(np.float32)
        FOLD[:] = [W, np.pad(F, ((0, 0), (0, 32 - F.shape[1]))).astype(np.float32), m, (m - mu) @ F]  # last: what rounding the mean moves, up to 0.05
    o = np.empty((len(mv), 32), np.float32); x = np.ascontiguousarray(X[[i for i, _ in mv]], np.float32)
    fast.KERN.drive_raw(fast.ptr(x), len(x), len(mu), *map(fast.ptr, (FOLD[2], FOLD[1], o)))
    o = o[:, :W.shape[1]] + FOLD[3]
    if c01 is not None: o += c01 @ (spw * W[len(mu):])
    return np.tanh(o) @ v


st.load, st.dense_stats, st.fit_stats, st.cells, st.dense_scores = load, dense_stats, sparse_stats, cells, dense_scores
st.sha = lambda p: smc.kc_cache_sha256(Path(p)) if Path(p).name == 'kc-cache.f32' else sha(p)
if __name__ == '__main__': st.main()
