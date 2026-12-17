import os, sys, json, time
for _k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_k] = "2"
import numpy as np
from scipy.optimize import minimize
from scipy.special import expit
from scipy.stats import rankdata

T0 = time.time()


def log(msg):
    print(f"[{time.time() - T0:7.1f}s] {msg}", flush=True)


DATA = sys.argv[1]
CONC = sys.argv[2]
LAMS = [1e-3, 1e-1]
MAT_VAL = {'p': 1, 'n': 3, 'b': 3, 'r': 5, 'q': 9, 'k': 100}
PIECES = 'pnbrqk'
KN = [(1, 2), (2, 1), (-1, 2), (-2, 1), (1, -2), (2, -1), (-1, -2), (-2, -1)]  # (df, drank)
QD = [(1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (1, -1), (-1, 1), (-1, -1)]    # (df, drank), view coords

pos = [json.loads(l) for l in open(os.path.join(DATA, 'positions.jsonl'), encoding='utf-8') if l.strip()]
B = len(pos)
gid = [str(p['gameId']) for p in pos]
G = sorted(set(gid))
log(f"loaded {B} boards, {len(G)} games")

conc = json.load(open(CONC, encoding='utf-8'))['items']
conc_key = {f"{it['board']}|{it['uci']}": it for it in conc}
log(f"concepts.json: {len(conc)} items")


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
    # identical to unseen_probe2.py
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


def gaze_row(V, lf, lr, cap_t):
    x = np.zeros(15 * 15 * 12 + 6, np.float32)
    for (f, rk), (ci, t) in V.items():
        dx, dy = f - lf, rk - lr
        x[((dx + 7) * 15 + (dy + 7)) * 12 + ci] = 1.0
    x[15 * 15 * 12 + PIECES.index(cap_t)] = 1.0
    return x


def gaze_near_row(V, lf, lr, cap_t):
    x = np.zeros(5 * 5 * 12 + 6, np.float32)
    for (f, rk), (ci, t) in V.items():
        dx, dy = f - lf, rk - lr
        if abs(dx) <= 2 and abs(dy) <= 2:
            x[((dx + 2) * 5 + (dy + 2)) * 12 + ci] = 1.0
    x[5 * 5 * 12 + PIECES.index(cap_t)] = 1.0
    return x


def rays_row(V, lf, lr, cap_t):
    x = np.zeros(8 * 13 + 8 * 13 + 6, np.float32)
    for d, (df, dr) in enumerate(QD):
        f, rk = lf + df, lr + dr
        hit = 12
        while 0 <= f < 8 and 0 <= rk < 8:
            if (f, rk) in V:
                hit = V[(f, rk)][0]
                break
            f, rk = f + df, rk + dr
        x[d * 13 + hit] = 1.0
    for k, (df, dr) in enumerate(KN):
        f, rk = lf + df, lr + dr
        v = 12
        if 0 <= f < 8 and 0 <= rk < 8 and (f, rk) in V:
            v = V[(f, rk)][0]
        x[104 + k * 13 + v] = 1.0
    x[208 + PIECES.index(cap_t)] = 1.0
    return x


def attackers(after, r1, f1, mover_col):
    # opponent piece types attacking (r1,f1) on the post-move board, pins ignored
    opp = 'b' if mover_col == 'w' else 'w'
    out = []
    for r in range(8):
        for f in range(8):
            ch = after[r][f]
            if ch == '.':
                continue
            c = 'w' if ch.isupper() else 'b'
            if c != opp:
                continue
            t = ch.lower()
            dr, df = r1 - r, f1 - f
            if t == 'n':
                if (abs(dr), abs(df)) in ((1, 2), (2, 1)):
                    out.append('n')
            elif t == 'k':
                if max(abs(dr), abs(df)) == 1:
                    out.append('k')
            elif t == 'p':
                step = -1 if opp == 'w' else 1
                if dr == step and abs(df) == 1:
                    out.append('p')
            elif t in 'brq':
                dirs = []
                if t in 'rq':
                    dirs += [(1, 0), (-1, 0), (0, 1), (0, -1)]
                if t in 'bq':
                    dirs += [(1, 1), (1, -1), (-1, 1), (-1, -1)]
                for sr, sf in dirs:
                    rr, ff = r + sr, f + sf
                    ok = False
                    while 0 <= rr < 8 and 0 <= ff < 8:
                        if rr == r1 and ff == f1:
                            ok = True
                            break
                        if after[rr][ff] != '.':
                            break
                        rr += sr
                        ff += sf
                    if ok:
                        out.append(t)
                        break
    return out


# ---- build candidates -------------------------------------------------
cand_board, cand_y, cand_key, cand_mat, cand_cp = [], [], [], [], []
cand_onehot, cand_gaze, cand_near, cand_rays, cand_att = [], [], [], [], []
exp_rate = np.zeros(B)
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
        cand_mat.append(MAT_VAL[cap] - MAT_VAL[mover])
        cand_cp.append(PIECES.index(cap))
        cand_onehot.append(onehot_row(A, mover_col, u, cap_r, cap_f, cap, after))
        cand_gaze.append(gaze_row(V, f1, lr, cap))
        cand_near.append(gaze_near_row(V, f1, lr, cap))
        cand_rays.append(rays_row(V, f1, lr, cap))
        cand_att.append(attackers(after, r1, f1, mover_col))
    assert ns + nu > 0, f"board {bid} has no scoreable capture"
    exp_rate[b] = ns / (ns + nu)

cand_board = np.array(cand_board)
y = np.array(cand_y, float)
C = len(y)
log(f"{C} scoreable capture candidates (expected 2582)")
OH = np.asarray(cand_onehot, dtype=np.float32)
GZ = np.asarray(cand_gaze, dtype=np.float32)
GN = np.asarray(cand_near, dtype=np.float32)
RY = np.asarray(cand_rays, dtype=np.float32)
GR = np.concatenate([GZ, RY], axis=1)
log(f"feature shapes: onehot {OH.shape}, gaze {GZ.shape}, gaze_near {GN.shape}, rays {RY.shape}, gaze+rays {GR.shape}")
log(f"gaze nonzero features in data: {(GZ.sum(0) > 0).sum()} of {GZ.shape[1]}")

# ---- concepts agreement ----------------------------------------------
missing = [k for k in cand_key if k not in conc_key]
if missing:
    raise SystemExit(f"{len(missing)} candidates missing from concepts.json, e.g. {missing[:3]}")
c_att = np.array([bool(conc_key[k]['attacked']) for k in cand_key])
c_out = np.array([conc_key[k]['outcome'] for k in cand_key])
my_att = np.array([len(a) > 0 for a in cand_att])
assert ((c_out == 'safe') == (y == 1)).all(), "outcome mismatch with concepts.json"
agree = (my_att == c_att).mean()
print(f"attacked agreement (ignoring pins vs concepts.json): {agree * 100:.2f}% over {C} items; "
      f"mine=True {my_att.sum()}, concepts=True {c_att.sum()}, "
      f"mine=True&concepts=False {(my_att & ~c_att).sum()}, mine=False&concepts=True {(~my_att & c_att).sum()}")
for lab in ('safe', 'unsafe'):
    sel = c_out == lab
    print(f"  {lab}: agreement {(my_att[sel] == c_att[sel]).mean() * 100:.2f}% over {sel.sum()} items")
print()

# ---- splits, readers (same as unseen_probe2.py) -----------------------
group = [np.nonzero(cand_board == b)[0] for b in range(B)]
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


def auc(score, lab):
    r = rankdata(score)
    n1 = lab.sum()
    n0 = len(lab) - n1
    return (r[lab == 1].sum() - n1 * (n1 + 1) / 2) / (n1 * n0)


def run_set(X, name):
    outc = np.full(B, np.nan)
    oof = np.full(C, np.nan)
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
                s = logit_fold(X, mtr, lam)
                pk = picks(s, np.nonzero(ifo == ik)[0])
                hits += sum(pk.values())
                n += len(pk)
            rate = hits / n
            if rate > best_rate:
                best_rate, best_lam = rate, lam
        chosen.append(best_lam)
        s = logit_fold(X, tr_c, best_lam)
        for b, v in picks(s, np.nonzero(board_fold == k)[0]).items():
            outc[b] = v
        te = board_fold[cand_board] == k
        oof[te] = s[te]
    print(f"{name} chosen lams per outer fold: {chosen}", flush=True)
    log(f"{name} done")
    return outc, oof


outcomes = {'random': exp_rate.copy()}
aucs = {}
for nm, X in [('onehot', OH), ('gaze', GZ), ('gaze_near', GN), ('rays', RY), ('gaze+rays', GR)]:
    outcomes[nm], oof = run_set(X, nm)
    aucs[nm] = auc(oof, y)
print()

RS = np.random.RandomState(7)
idx = RS.randint(0, B, size=(2000, B))


def ci_of(v):
    m = v[idx].mean(1)
    return np.percentile(m, [2.5, 97.5])


names = ['random', 'onehot', 'gaze', 'gaze_near', 'rays', 'gaze+rays']
for nm in names:
    v = outcomes[nm]
    assert not np.isnan(v).any(), nm
    lo, hi = ci_of(v)
    lab = " (expected)" if nm == 'random' else ""
    auc_s = "" if nm == 'random' else f"; out-of-fold AUC (safe label, {C} items) {aucs[nm]:.4f}"
    print(f"{nm}: mean pick-safe rate {v.mean():.4f}, boards {B}{lab}; 95% bootstrap CI [{lo:.4f}, {hi:.4f}]{auc_s}")
print()
pairs = [('gaze', 'onehot'), ('gaze_near', 'onehot'), ('rays', 'gaze')]
for a, bb in pairs:
    d = outcomes[a] - outcomes[bb]
    lo, hi = ci_of(d)
    print(f"paired {a} minus {bb}: mean {d.mean():+.4f}, 95% CI [{lo:+.4f}, {hi:+.4f}]")
print()

# ---- gaze reader split by unsafe-capture attacker type ----------------
cls = []
for i in range(C):
    if y[i] == 1:
        cls.append('safe')
    elif any(t in 'nkp' for t in cand_att[i]):
        cls.append('nonslider')
    elif any(t in 'brq' for t in cand_att[i]):
        cls.append('slider_only')
    else:
        cls.append('unattacked')
cls = np.array(cls)
bgroup = {}
for b in range(B):
    c = set(cls[group[b]])
    if 'nonslider' in c:
        bgroup[b] = 'G1 unsafe capture attacked by >=1 non-slider'
    elif 'slider_only' in c:
        bgroup[b] = 'G2 unsafe captures all attacked only by sliders (B,R,Q)'
    elif 'unattacked' in c:
        bgroup[b] = 'G3 unsafe capture with no attacker (ignoring pins)'
    else:
        bgroup[b] = 'G4 no unsafe capture on board'
for g in sorted(set(bgroup.values())):
    bs = [b for b in range(B) if bgroup[b] == g]
    gr = outcomes['gaze'][bs].mean()
    orr = outcomes['onehot'][bs].mean()
    print(f"{g}: boards {len(bs)}, gaze pick-safe {gr:.4f} ({int(round(gr * len(bs)))}/{len(bs)}), onehot pick-safe {orr:.4f}")
nsl = int((cls == 'nonslider').sum())
sl = int((cls == 'slider_only').sum())
una = int((cls == 'unattacked').sum())
print(f"unsafe items by attacker class: nonslider {nsl}, slider_only {sl}, unattacked {una}; safe items {int((cls == 'safe').sum())}")
log("all done")
