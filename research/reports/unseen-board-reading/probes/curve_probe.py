import os, sys, json, time
for _k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_k] = "2"
import numpy as np
from scipy.optimize import minimize
from scipy.special import expit

T0 = time.time()


def log(msg):
    print(f"[{time.time() - T0:7.1f}s] {msg}", flush=True)


SP = os.path.dirname(os.path.abspath(__file__))
DATA = "C:/Users/ethan/Documents/fly-chess-research/runs/restart-data-2026-12-09/boards-train-1201-1600"
COLS = 5177
PIECES = 'pnbrqk'
FRACS = [0.25, 0.5, 1.0]
PCA_K = 300

# lam per feature set: the value chosen by every outer fold in gaze_kc_probe.out
# (gaze8_onehot 0.001, gaze_eyes_centred 0.1, gaze_kc_centred_caps 0.001, kc_centred_caps 0.001).
# gaze_kc_pca is not in gaze_kc_probe.out; it uses 0.001, the lam of its source gaze_kc_centred_caps.
LAM = {"gaze8_onehot": 1e-3, "gaze_eyes_centred": 1e-1, "gaze_kc_centred_caps": 1e-3,
       "kc_centred_caps": 1e-3, "gaze_kc_pca": 1e-3}

# ---- positions and candidates (copied from gaze_probe.py / gaze_kc_probe.py) ----
pos = [json.loads(l) for l in open(os.path.join(DATA, 'positions.jsonl'), encoding='utf-8') if l.strip()]
B = len(pos)
gid = [str(p['gameId']) for p in pos]
G = sorted(set(gid))
log(f"loaded {B} boards, {len(G)} games")


def fen_array(fen):
    A = [['.'] * 8 for _ in range(8)]
    for r_i, row in enumerate(fen.split()[0].split('/')):
        f = 0
        for ch in row:
            if ch.isdigit():
                f += int(ch)
            else:
                A[r_i][f] = ch
                f += 1
    return A


def view_map(after, mover_col):
    # occupied squares in mover's view: (file, rank_view) -> (piece index 0..11, type 0..5)
    mirror = mover_col == 'b'
    V = {}
    for r in range(8):
        for f in range(8):
            ch = after[r][f]
            if ch == '.':
                continue
            c = 'w' if ch.isupper() else 'b'
            t = PIECES.index(ch.lower())
            ci = t if c == mover_col else 6 + t
            rk = r if mirror else 7 - r
            V[(f, rk)] = (ci, t)
    return V


def win_row(V, lf, lr, cap_t):
    # gaze8_onehot: seat (sf, sr) shows view square (lf + sf - 3, lr + sr - 3); 64 seats x 12 piece types + captured type 6
    x = np.zeros(64 * 12 + 6, np.float32)
    for (f, rk), (ci, t) in V.items():
        sf, sr = f - lf + 3, rk - lr + 3
        if 0 <= sf < 8 and 0 <= sr < 8:
            x[(sr * 8 + sf) * 12 + ci] = 1.0
    x[64 * 12 + PIECES.index(cap_t)] = 1.0
    return x


cand_board, cand_y, cand_key, cand_win = [], [], [], []
for b, p in enumerate(pos):
    bid = f"{gid[b]}:{p['ply']}"
    A = fen_array(p['fen'])
    mover_col = p['fen'].split()[1]
    ns = nu = 0
    for m in p['moves']:
        if not m['capture'] or m['outcome'] not in ('safe', 'unsafe'):
            continue
        y = 1 if m['outcome'] == 'safe' else 0
        ns += y
        nu += 1 - y
        u = m['uci']
        f0, r0 = ord(u[0]) - 97, 8 - int(u[1])
        f1, r1 = ord(u[2]) - 97, 8 - int(u[3])
        mover = A[r0][f0].lower()
        capch = A[r1][f1]
        is_ep = (mover == 'p' and capch == '.' and f0 != f1)
        if is_ep:
            cap = 'p'
            cap_r, cap_f = r0, f1
        else:
            cap = capch.lower()
            cap_r, cap_f = r1, f1
        after = [row[:] for row in A]
        mover_ch = A[r0][f0]
        promo = u[4] if len(u) == 5 else None
        after[r0][f0] = '.'
        if promo:
            after[r1][f1] = promo.upper() if mover_ch.isupper() else promo.lower()
        else:
            after[r1][f1] = mover_ch
        if is_ep:
            after[r0][f1] = '.'
        if mover == 'k' and abs(f1 - f0) == 2:
            if f1 > f0:
                after[r0][5] = after[r0][7]
                after[r0][7] = '.'
            else:
                after[r0][3] = after[r0][0]
                after[r0][0] = '.'
        V = view_map(after, mover_col)
        mirror = mover_col == 'b'
        lr = r1 if mirror else 7 - r1
        cand_board.append(b)
        cand_y.append(y)
        cand_key.append(f"{bid}|{u}")
        cand_win.append(win_row(V, f1, lr, cap))
    assert ns + nu > 0, f"board {bid} has no scoreable capture"

cand_board = np.array(cand_board)
y = np.array(cand_y, float)
C = len(y)
assert C == 2582, C
cand_game = np.array([gid[b] for b in cand_board])
log(f"{C} scoreable capture candidates")

# ---- feature sets --------------------------------------------------
def center_caps(X):
    X = np.asarray(X, dtype=np.float32).copy()
    for b in range(B):
        g = np.nonzero(cand_board == b)[0]
        X[g] -= X[g].mean(0)
    return X


GW = np.asarray(cand_win, dtype=np.float32)

# original v8-style KC rows from DATA
dkeys = json.load(open(os.path.join(DATA, "keys.json"), encoding="utf-8"))["rows"]
dmap = {k: i for i, k in enumerate(dkeys)}
mm = np.memmap(os.path.join(DATA, "kc-cache.f32"), dtype="<f4", mode="r").reshape(-1, COLS)
orig_rows = np.array([dmap[k] for k in cand_key])
KC_ORIG = np.asarray(mm[orig_rows], dtype=np.float32)
del mm

# gaze KC rows from SP
gk = json.load(open(os.path.join(SP, "gaze_kc_keys.json"), encoding="utf-8"))["rows"]
gmap = {k: i for i, k in enumerate(gk)}
gm = np.fromfile(os.path.join(SP, "gaze_kc.f32"), dtype="<f4").reshape(-1, COLS)
assert gm.shape[0] == len(gk) == 2582
gaze_rows = np.array([gmap[k] for k in cand_key])
KC_GAZE = np.asarray(gm[gaze_rows], dtype=np.float32)
del gm

# gaze eyes dense over the photoreceptor index list
ge = json.load(open(os.path.join(SP, "gaze_eyes.json"), encoding="utf-8"))
gcol = {ix: j for j, ix in enumerate(ge["indices"])}
gitem = {f"{it['board']}|{it['uci']}": it["stim"] for it in ge["items"]}
E_GAZE = np.zeros((C, len(ge["indices"])), np.float32)
for c, k in enumerate(cand_key):
    for ix, cur in gitem[k]:
        E_GAZE[c, gcol[ix]] = cur
del ge, gitem

FEAT = {
    "gaze8_onehot": GW,
    "gaze_eyes_centred": center_caps(E_GAZE),
    "gaze_kc_centred_caps": center_caps(KC_GAZE),
    "kc_centred_caps": center_caps(KC_ORIG),
}
del E_GAZE, KC_ORIG
log("feature sets built: " + ", ".join(f"{k} {v.shape}" for k, v in FEAT.items()))

# ---- splits, readers (copied from gaze_probe.py) -----------------------
group = [np.nonzero(cand_board == b)[0] for b in range(B)]
perm = np.random.RandomState(2026).permutation(len(G))
gfold = {G[perm[i]]: i % 10 for i in range(len(G))}
board_fold = np.array([gfold[g] for g in gid])


def fit_logit(X, yy, lam):
    n, d = X.shape

    def obj(th):
        w = th[:d]
        b = th[d]
        z = X @ w + b
        loss = np.mean(np.logaddexp(0, z) - yy * z) + lam * np.dot(w, w)
        g = (expit(z) - yy) / n
        return loss, np.append(X.T @ g + 2 * lam * w, g.sum())

    r = minimize(obj, np.zeros(d + 1), jac=True, method='L-BFGS-B', options={'maxiter': 500})
    return r.x[:d], r.x[d]


def logit_fold(Xall, mtr, lam):
    Xtr = Xall[mtr].astype(np.float64)
    mu = Xtr.mean(0)
    sd = np.maximum(Xtr.std(0), 1e-6)
    Z = (Xall.astype(np.float64) - mu) / sd
    w, b = fit_logit(Z[mtr], y[mtr], lam)
    return Z @ w + b


def picks(scores, boards):
    return {b: y[group[b][np.argmax(scores[group[b]])]] for b in boards}


def pca_feats(Xc, mtr, n):
    # PCA fit on training rows only; projects every row of Xc
    Xtr = Xc[mtr].astype(np.float64)
    mu = Xtr.mean(0)
    assert n <= min(Xtr.shape)
    _, _, Vt = np.linalg.svd(Xtr - mu, full_matrices=False)
    return (Xc.astype(np.float64) - mu) @ Vt[:n].T


def get_X(name, mtr):
    if name == "gaze_kc_pca":
        return pca_feats(FEAT["gaze_kc_centred_caps"], mtr, PCA_K)
    return FEAT[name]


# ---- learning curve ---------------------------------------------------
def curve(nm, f):
    outc = np.full(B, np.nan)
    train_out = np.full(B, np.nan)
    n_games, n_cands = [], []
    for k in range(10):
        tr_games = [g for g in G if gfold[g] != k]
        p = np.random.RandomState(100 + k).permutation(len(tr_games))
        n_sub = int(round(f * len(tr_games)))
        chosen = [tr_games[p[i]] for i in range(n_sub)]
        mtr = np.isin(cand_game, chosen)
        X = get_X(nm, mtr)
        s = logit_fold(X, mtr, LAM[nm])
        n_games.append(n_sub)
        n_cands.append(int(mtr.sum()))
        for b, v in picks(s, np.nonzero(board_fold == k)[0]).items():
            outc[b] = v
        if f == 1.0:
            for b, v in picks(s, np.nonzero(board_fold != k)[0]).items():
                train_out[b] = v
    assert not np.isnan(outc).any()
    return outc, n_games, n_cands, train_out


RS = np.random.RandomState(7)
idx = RS.randint(0, B, size=(2000, B))


def ci_of(v):
    m = v[idx].mean(1)
    return np.percentile(m, [2.5, 97.5])


rows = []
for nm in ["gaze8_onehot", "gaze_eyes_centred", "gaze_kc_centred_caps", "kc_centred_caps", "gaze_kc_pca"]:
    fracs = [1.0] if nm == "gaze_kc_pca" else FRACS
    for f in fracs:
        outc, ng, nc, tro = curve(nm, f)
        lo, hi = ci_of(outc)
        rows.append((nm, f, outc.mean(), lo, hi, np.mean(ng), np.mean(nc), tro.mean() if f == 1.0 else None))
        log(f"{nm} f={f} done: pick-safe {outc.mean():.4f}")

print()
print(f"reader: logistic, lam per set {LAM}; 10 outer folds grouped by game; bootstrap 2000 resamples of boards, RandomState(7)")
print(f"PCA: gaze_kc_pca = PCA({PCA_K}) of gaze_kc_centred_caps fit on training rows of each fold")
print()
hdr = f"{'feature set':<22} {'f':>5} {'train games/fold':>17} {'train cands/fold':>17} {'pick-safe':>10} {'95% CI':>20} {'train-fold pick-safe':>21}"
print(hdr)
print("-" * len(hdr))
for nm, f, mean, lo, hi, ng, nc, tr in rows:
    tr_s = f"{tr:.4f}" if tr is not None else "-"
    print(f"{nm:<22} {f:>5.2f} {ng:>17.1f} {nc:>17.1f} {mean:>10.4f} {f'[{lo:.4f}, {hi:.4f}]':>20} {tr_s:>21}")
print()
print("check at f=1.0 vs gaze_kc_probe.out (same lam, same folds, should match): "
      "gaze8_onehot 0.9237, gaze_eyes_centred 0.8171, gaze_kc_centred_caps 0.7434, kc_centred_caps 0.7039")
log("all done")
