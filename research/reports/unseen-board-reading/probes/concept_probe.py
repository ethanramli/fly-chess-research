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
EYES = sys.argv[2]
CONC = sys.argv[3]
LAMS = [1e-3, 1e-1]
MAT_VAL = {'p': 1, 'n': 3, 'b': 3, 'r': 5, 'q': 9, 'k': 100}
PIECES = 'pnbrqk'
D = 5177

pos = [json.loads(l) for l in open(os.path.join(DATA, 'positions.jsonl'), encoding='utf-8') if l.strip()]
keys = json.load(open(os.path.join(DATA, 'keys.json'), encoding='utf-8'))['rows']
assert keys[0] == 'blank'
N = len(keys)
rowidx = {k: i for i, k in enumerate(keys)}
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

conc_doc = json.load(open(CONC, encoding='utf-8'))
conc = {}
for it in conc_doc['items']:
    k = f"{it['board']}|{it['uci']}"
    assert k not in conc, f"duplicate concept item {k}"
    conc[k] = it
log(f"concepts.json: {len(conc)} items")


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


cand_board, cand_row, cand_y = [], [], []
cand_key, cand_onehot = [], []
exp_rate = np.zeros(B)
for b, p in enumerate(pos):
    bid = f"{gid[b]}:{p['ply']}"
    rows_all = []
    for m in p['moves']:
        k = f"{bid}|{m['uci']}"
        if k not in rowidx:
            raise SystemExit(f"missing key {k}")
        rows_all.append(rowidx[k])
    rows_all = np.array(rows_all)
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
        cand_onehot.append(onehot_row(after, mover_col, u, cap_r, cap_f, cap, after))
    assert ns + nu > 0, f"board {bid} has no scoreable capture"
    exp_rate[b] = ns / (ns + nu)

cand_board = np.array(cand_board)
cand_row = np.array(cand_row)
y = np.array(cand_y, float)
C = len(y)
group = [np.nonzero(cand_board == b)[0] for b in range(B)]
log(f"{C} scoreable capture candidates")

# concept arrays aligned to candidate order
cit = [conc[k] for k in cand_key]
for c, it in enumerate(cit):
    assert it['outcome'] == ('safe' if y[c] == 1 else 'unsafe'), cand_key[c]
ATT = np.array([1.0 if it['attacked'] else 0.0 for it in cit])
CHEAP = np.array([float(it['cheapest']) for it in cit])
DEF = np.array([it['defended'] for it in cit])
assert all(d is not None for d in DEF), "defended null present"
DEF = DEF.astype(float)
MOV = np.array([float(it['moverValue']) for it in cit])
CAP = np.array([float(it['capturedValue']) for it in cit])
GAIN = np.array([float(it['gain']) for it in cit])
GT = (GAIN >= 0).astype(float)
assert np.all(GAIN == CAP - MOV)

# feature sets (same construction as unseen_probe2.py)
Xraw = np.asarray(mm[cand_row], dtype=np.float32)
Xcaps = Xraw.copy()
for b in range(B):
    g = group[b]
    Xcaps[g] -= Xraw[g].mean(0)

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
FEATS = {'kc_centred_caps': Xcaps, 'eyes_centred': Ecent, 'onehot': OH}
log(f"features: kc_centred_caps {Xcaps.shape}, eyes_centred {Ecent.shape}, onehot {OH.shape}")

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


def fit_z(Xall, mtr, target, lam):
    Xtr = Xall[mtr].astype(np.float64)
    mu = Xtr.mean(0)
    sd = np.maximum(Xtr.std(0), 1e-6)
    Z = (Xall.astype(np.float64) - mu) / sd
    w, b = fit_logit(Z[mtr], target[mtr], lam)
    return Z @ w + b


def board_pick(scores):
    # per board: label of the argmax candidate (first move wins ties)
    return np.array([y[group[b][np.argmax(scores[group[b]])]] for b in range(B)], float)


def cv(Xall, target, mode):
    """Outer 10 grouped folds. mode 'll': lam by inner held-out log-likelihood of target.
    mode 'pick': lam by inner held-out pick-safe rate (as in unseen_probe2). Returns OOF logits."""
    z_oof = np.full(C, np.nan)
    chosen = []
    for k in range(10):
        ifo = inner_board_folds(k)
        ic = ifo[cand_board]
        tr_c = board_fold[cand_board] != k
        best_lam, best_sc = None, -np.inf
        for lam in LAMS:
            tot, n = 0.0, 0
            for ik in range(3):
                mtr = tr_c & (ic != ik)
                te = tr_c & (ic == ik)
                z = fit_z(Xall, mtr, target, lam)
                if mode == 'll':
                    tot += np.sum(np.logaddexp(0, z[te]) - target[te] * z[te])
                    n += int(te.sum())
                else:
                    sc = np.array([target[group[b][np.argmax(z[group[b]])]] for b in np.nonzero(ifo == ik)[0]])
                    tot += sc.sum()
                    n += len(sc)
            sc = (-tot / n) if mode == 'll' else (tot / n)
            if sc > best_sc:
                best_sc, best_lam = sc, lam
        chosen.append(best_lam)
        z = fit_z(Xall, tr_c, target, best_lam)
        z_oof[~tr_c] = z[~tr_c]
    return z_oof, chosen


def auc(score, lab):
    r = rankdata(score)
    n1 = lab.sum()
    n0 = len(lab) - n1
    return (r[lab == 1].sum() - n1 * (n1 + 1) / 2) / (n1 * n0)


# ---------- (a) oracle rules ----------
print("=== (a) oracle rules, no learning ===", flush=True)
R1 = 1.0 - ATT
R2 = np.maximum(1.0 - ATT, GT)
net = CAP - MOV + np.where(DEF == 1, CHEAP, 0.0)
R3 = np.where(ATT == 0, np.inf, net)
rules = {
    'R1 not attacked': (R1, R1 == 1),
    'R2 not attacked or gain>=0': (R2, R2 >= 1),
    'R3 not attacked, else capturedValue-moverValue+(cheapest if defended)': (R3, (ATT == 0) | (net >= 0)),
}
RS = np.random.RandomState(7)
idx = RS.randint(0, B, size=(2000, B))


def ci_of(v):
    m = v[idx].mean(1)
    return np.percentile(m, [2.5, 97.5])


outs = {}
for nm, (sc, says_safe) in rules.items():
    v = board_pick(sc)
    outs[nm] = v
    lo, hi = ci_of(v)
    acc = np.mean(says_safe.astype(float) == y)
    print(f"{nm}: pick-safe {v.mean():.4f} CI [{lo:.4f}, {hi:.4f}]; label accuracy over {C} items {acc:.4f}")
print(f"random (expected) pick-safe {exp_rate.mean():.4f}")
print()

# ---------- (b) concept decoders ----------
print("=== (b) concept decoders, out-of-fold ===", flush=True)
oof = {}  # (concept, F) -> logits
for fname, Xf in FEATS.items():
    for cname, tgt in (('attacked', ATT), ('gain>=0', GT)):
        z, ch = cv(Xf, tgt, 'll')
        oof[(cname, fname)] = z
        p = expit(z)
        acc = np.mean((p >= 0.5) == (tgt == 1))
        print(f"{fname} | concept {cname}: OOF AUC {auc(z, tgt):.4f}, accuracy {acc:.4f}, lam per outer fold {ch}", flush=True)
        log(f"{fname} {cname} done")
print()

# ---------- (c) composed picker ----------
print("=== (c) composed picker ===", flush=True)
# (d) direct reader is computed here too so paired diffs can be printed
direct = {}
for fname, Xf in FEATS.items():
    z, ch = cv(Xf, y, 'pick')
    direct[fname] = board_pick(z)
    log(f"{fname} direct done, lam per outer fold {ch}")

comp = {}
comp_true = {}
for fname in FEATS:
    pA = expit(oof[('attacked', fname)])
    pG = expit(oof[('gain>=0', fname)])
    comp[fname] = board_pick(1.0 - pA * (1.0 - pG))
    comp_true[fname] = board_pick(1.0 - pA * (1.0 - GT))

print()
print("=== (d) direct reader (safe label, lam by pick rate) ===")
for fname in FEATS:
    v = direct[fname]
    lo, hi = ci_of(v)
    print(f"direct {fname}: pick-safe {v.mean():.4f} CI [{lo:.4f}, {hi:.4f}]")
print()
for fname in FEATS:
    v = comp[fname]
    lo, hi = ci_of(v)
    print(f"composed {fname} (pG learned): pick-safe {v.mean():.4f} CI [{lo:.4f}, {hi:.4f}]")
    v = comp_true[fname]
    lo, hi = ci_of(v)
    print(f"composed {fname} (true G): pick-safe {v.mean():.4f} CI [{lo:.4f}, {hi:.4f}]")
print()
for fname in FEATS:
    d = comp[fname] - direct[fname]
    lo, hi = ci_of(d)
    print(f"paired composed minus direct {fname}: mean {d.mean():+.4f}, 95% CI [{lo:+.4f}, {hi:+.4f}]")
    d = comp_true[fname] - direct[fname]
    lo, hi = ci_of(d)
    print(f"paired composed(true G) minus direct {fname}: mean {d.mean():+.4f}, 95% CI [{lo:+.4f}, {hi:+.4f}]")
log("all done")
