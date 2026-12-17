import os, sys, json, time
for _k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_k] = "2"
import numpy as np
from scipy.optimize import minimize
from scipy.special import expit

T0 = time.time()


def log(msg):
    print(f"[{time.time() - T0:7.1f}s] {msg}", flush=True)


DATA = sys.argv[1]
EYES = sys.argv[2]
LAMS = [1e-3, 1e-1]
MAT_VAL = {'p': 1, 'n': 3, 'b': 3, 'r': 5, 'q': 9, 'k': 100}
PIECES = 'pnbrqk'
D = None

pos = [json.loads(l) for l in open(os.path.join(DATA, 'positions.jsonl'), encoding='utf-8') if l.strip()]
keys = json.load(open(os.path.join(DATA, 'keys.json'), encoding='utf-8'))['rows']
assert keys[0] == 'blank'
N = len(keys)
rowidx = {k: i for i, k in enumerate(keys)}
D = 5177
mm = np.memmap(os.path.join(DATA, 'kc-cache.f32'), dtype='<f4', mode='r', shape=(N, D))
B = len(pos)
gid = [str(p['gameId']) for p in pos]
G = sorted(set(gid))
log(f"loaded {B} boards, {N} key rows, {len(G)} games")

eyes_doc = json.load(open(EYES, encoding='utf-8'))
eye_idx = eyes_doc['indices']
colof = {ix: j for j, ix in enumerate(eye_idx)}
eye_items = {}
for it in eyes_doc['items']:
    k = f"{it['board']}|{it['uci']}"
    assert k not in eye_items, f"duplicate eye item {k}"
    eye_items[k] = it['stim']
log(f"eyes.json: {len(eye_idx)} photoreceptor indices, {len(eye_items)} safe/unsafe items")


def fen_grid(fen):
    grid = {}
    for r_i, row in enumerate(fen.split()[0].split('/')):
        f = 0
        for ch in row:
            if ch.isdigit():
                f += int(ch)
            else:
                grid[(r_i, f)] = ch
                f += 1
    return grid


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


def onehot_row(A, mover_col, mover_uci, cap_r, cap_f, cap_t, after):
    # after: 8x8 board after the move (FEN row order, 0 = rank 8)
    x = np.zeros(12 * 64 + 6 * 64, np.float32)
    mirror = mover_col == 'b'
    for r in range(8):
        for f in range(8):
            ch = after[r][f]
            if ch == '.':
                continue
            c = 'w' if ch.isupper() else 'b'
            t = PIECES.index(ch.lower())
            ch_idx = t if c == mover_col else 6 + t
            rk = r if mirror else 7 - r
            x[ch_idx * 64 + rk * 8 + f] = 1.0
    rk = cap_r if mirror else 7 - cap_r
    x[12 * 64 + PIECES.index(cap_t) * 64 + rk * 8 + cap_f] = 1.0
    return x


cand_board, cand_row, cand_y, cand_mat, cand_mv, cand_cp = [], [], [], [], [], []
cand_key, cand_onehot = [], []
exp_rate = np.zeros(B)
board_all_rows = []
for b, p in enumerate(pos):
    bid = f"{gid[b]}:{p['ply']}"
    rows_all = []
    for m in p['moves']:
        k = f"{bid}|{m['uci']}"
        if k not in rowidx:
            raise SystemExit(f"missing key {k}")
        rows_all.append(rowidx[k])
    rows_all = np.array(rows_all)
    board_all_rows.append(rows_all)
    grid = fen_grid(p['fen'])
    A = fen_array(p['fen'])
    mover_col = p['fen'].split()[1]
    ns = nu = 0
    for m, r in zip(p['moves'], rows_all):
        if not m['capture'] or m['outcome'] not in ('safe', 'unsafe'):
            continue
        y = 1 if m['outcome'] == 'safe' else 0
        ns += y
        nu += 1 - y
        u = m['uci']
        f0, r0 = ord(u[0]) - 97, 8 - int(u[1])
        f1, r1 = ord(u[2]) - 97, 8 - int(u[3])
        mover = grid[(r0, f0)].lower()
        cap = grid.get((r1, f1))
        is_ep = (mover == 'p' and cap is None and f0 != f1)
        if is_ep:
            cap = 'p'
            cap_r, cap_f = r0, f1
        else:
            cap = cap.lower()
            cap_r, cap_f = r1, f1
        # board after the move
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
        cand_board.append(b)
        cand_row.append(r)
        cand_y.append(y)
        cand_key.append(f"{bid}|{u}")
        cand_mat.append(MAT_VAL[cap] - MAT_VAL[mover])
        cand_mv.append(PIECES.index(mover))
        cand_cp.append(PIECES.index(cap))
        cand_onehot.append(onehot_row(after, mover_col, u, cap_r, cap_f, cap, after))
    assert ns + nu > 0, f"board {bid} has no scoreable capture"
    exp_rate[b] = ns / (ns + nu)

cand_board = np.array(cand_board)
cand_row = np.array(cand_row)
y = np.array(cand_y, float)
C = len(y)
mat_score = np.array(cand_mat, float)
mv = np.array(cand_mv)
cp = np.array(cand_cp)
mat_X = np.zeros((C, 12))
mat_X[np.arange(C), mv] = 1
mat_X[np.arange(C), 6 + cp] = 1
group = [np.nonzero(cand_board == b)[0] for b in range(B)]
log(f"{C} scoreable capture candidates")

Xraw = np.asarray(mm[cand_row], dtype=np.float32)
# KC centred over all legal moves (unchanged reader)
board_mean = np.zeros((B, D), np.float64)
for b in range(B):
    board_mean[b] = np.asarray(mm[board_all_rows[b]], dtype=np.float64).mean(0)
Xcent = Xraw - board_mean[cand_board].astype(np.float32)
# KC centred over scoreable capture rows only
Xcaps = Xraw.copy()
for b in range(B):
    g = group[b]
    Xcaps[g] -= Xraw[g].mean(0)

# eyes: dense over the photoreceptor index list, 0 where absent
E = np.zeros((C, len(eye_idx)), np.float32)
for c, k in enumerate(cand_key):
    if k not in eye_items:
        raise SystemExit(f"missing eye item {k}")
    for ix, cur in eye_items[k]:
        E[c, colof[ix]] = cur
Ecent = E.copy()
for b in range(B):
    g = group[b]
    Ecent[g] -= E[g].mean(0)
OH = np.asarray(cand_onehot, dtype=np.float32)
log(f"features built: kc_centred {Xcent.shape}, eyes {E.shape}, onehot {OH.shape}")

perm = np.random.RandomState(2026).permutation(len(G))
gfold = {G[perm[i]]: i % 10 for i in range(len(G))}
board_fold = np.array([gfold[g] for g in gid])


def inner_board_folds(k):
    tg = [g for g in G if gfold[g] != k]
    pm = np.random.RandomState(2026).permutation(len(tg))
    ifo = {tg[pm[i]]: i % 3 for i in range(len(tg))}
    return np.array([ifo.get(g, -1) for g in gid])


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


outcomes = {}
outcomes['random'] = exp_rate.copy()
log("random done")


def run_fixed(Xall, lam):
    outc = np.full(B, np.nan)
    for k in range(10):
        tr_c = board_fold[cand_board] != k
        s = logit_fold(Xall, tr_c, lam)
        for b, v in picks(s, np.nonzero(board_fold == k)[0]).items():
            outc[b] = v
    return outc


outcomes['material_logit'] = run_fixed(mat_X, 1e-3)
log("material_logit done (lam fixed 1e-3, as in unseen_probe.py)")


def run_lam(Xall, name):
    outc = np.full(B, np.nan)
    chosen = []
    for k in range(10):
        ifo = inner_board_folds(k)
        ic = ifo[cand_board]
        tr_c = board_fold[cand_board] != k
        best_lam, best_rate = None, -1.0
        for lam in LAMS:
            hits, n = 0.0, 0
            for ik in range(3):
                mtr = tr_c & (ic != ik)
                s = logit_fold(Xall, mtr, lam)
                pk = picks(s, np.nonzero(ifo == ik)[0])
                hits += sum(pk.values())
                n += len(pk)
            rate = hits / n
            if rate > best_rate:
                best_rate, best_lam = rate, lam
        chosen.append(best_lam)
        s = logit_fold(Xall, tr_c, best_lam)
        for b, v in picks(s, np.nonzero(board_fold == k)[0]).items():
            outc[b] = v
    print(f"{name} chosen lams per outer fold: {chosen}", flush=True)
    log(f"{name} done")
    return outc


outcomes['kc_centred'] = run_lam(Xcent, 'kc_centred')
outcomes['kc_centred_caps'] = run_lam(Xcaps, 'kc_centred_caps')
outcomes['eyes_raw'] = run_lam(E, 'eyes_raw')
outcomes['eyes_centred'] = run_lam(Ecent, 'eyes_centred')
outcomes['onehot'] = run_lam(OH, 'onehot')

print()
names = ['random', 'material_logit', 'kc_centred', 'kc_centred_caps', 'eyes_raw', 'eyes_centred', 'onehot']
for nm in names:
    assert not np.isnan(outcomes[nm]).any(), nm
RS = np.random.RandomState(7)
idx = RS.randint(0, B, size=(2000, B))


def ci_of(v):
    m = v[idx].mean(1)
    return np.percentile(m, [2.5, 97.5])


for nm in names:
    v = outcomes[nm]
    lo, hi = ci_of(v)
    lab = " (expected)" if nm == 'random' else ""
    print(f"{nm}: mean pick-safe rate {v.mean():.4f}, boards {B}{lab}; 95% bootstrap CI [{lo:.4f}, {hi:.4f}]")
print()
pairs = [('kc_centred', 'eyes_raw'), ('kc_centred', 'eyes_centred'), ('kc_centred_caps', 'eyes_centred'), ('kc_centred', 'onehot')]
for a, bb in pairs:
    d = outcomes[a] - outcomes[bb]
    lo, hi = ci_of(d)
    print(f"paired {a} minus {bb}: mean {d.mean():+.4f}, 95% CI [{lo:+.4f}, {hi:+.4f}]")
log("all done")
