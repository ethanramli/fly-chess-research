# stageB88 (2026-12-22, Volume 3 chapter 4): stageB87 plus the Phase A step-2 code fixes PROJ, WHITEN and CODE=both. With PROJ=0, WHITEN=0 and CODE=dense or sparse it equals stageB87.
# stageB87 (2026-12-20, Volume 3 chapter 4): stageB86 plus CODE=dense, which replaces each move's 256-cell on/off code with its
# graded activity over all 5,177 Kenyon cells, scaled by mean and spread over all rows of tune and delay boards (no per-board
# centring). Output-cell drive is Z @ W instead of the sum of 256 weight rows; each update is the outer product of the move's
# activity, divided by its squared length, with the same output-cell vector, masked by the Kenyon-to-output wiring. CODE=sparse
# (default) is stageB86 unchanged. Rules: research/reports/dense-memory/README.md.
# stageB86 (2026-12-06): stageB85 plus DOP=global|gate|lin dopamine gain per compartment from that compartment's own output (same as bound86).
# and Kenyon-cell scaling (mean, spread) fitted on tune and delay boards only, so test boards do not shape any code.
# Outside review test 5, findings 1 and 3.
# stageB78: bound78 learner (one lesson at a time, each consolidated by answer-free rest replay) run on the real
# chess move codes from sparse_memory_chess.py (problem-solving-v18, 2026-12-05).
# Env: FB true|swap|shuffle|off, SINGLE=1 (single-store control), FAMILY (test|tune|delay), NL1, NL2, PASSES,
#      DELAY (default -1 = 10*NL1*PASSES*BPL pulsed steps; 0 = none).
# CLI: python -u stageB78.py <seed> [...]
import os, sys, json, time, hashlib
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, r'C:\Users\ethan\Documents\fly-chess-research\.codebase\scripts\neural-learning')
import sparse_memory_chess as smc

K, ETA, T, CC, NN, ETA_R = 256, 0.5, 0.3, int(os.environ.get('CC', 10000)), 20000, 0.5
ETA = float(os.environ.get('ETA', ETA))
T = float(os.environ.get('T', T))  # 2026-12-05: chess has ~38 moves per board; tune-family probe fastB.py showed T 0.3 stalls
SHRINK = float(os.environ.get('SHRINK', '1'))  # 2026-12-05: multiply the slow store by this at the end of every rest (sleep downscaling probe)
INITS = float(os.environ.get('INITS', '1'))  # 2026-12-07 diagnostic: scale of the random starting weights of the slow store
NEG = os.environ.get('NEG', 'random')  # 2026-12-05: replay negative = random other legal move, or 'hard' = current best other move
FB = os.environ.get('FB', 'true')
SINGLE = os.environ.get('SINGLE', '0') == '1'
FAMILY = os.environ.get('FAMILY', 'test')
TEST_N = int(os.environ.get('TEST_N', smc.TEST_MIN))  # 2026-12-09: test family size (default = module TEST_MIN)
DELAY_N = int(os.environ.get('DELAY_N', '0'))  # 2026-12-09: delay boards used (0 = all)
STRICT = os.environ.get('STRICT', '0') == '1'  # 2026-12-09: stop on short lists; per-board records
CHESS_EXCLUDE = os.environ.get('CHESS_EXCLUDE') or None  # 2026-12-09: JSON {"boards": [...]}; removes boards from taught and delay sets only
SAVEW = os.environ.get('SAVEW', '')  # 2026-12-09: save slow-store weights after every lesson for the brain viewer
NL1 = int(os.environ.get('NL1', '10'))
NL2 = int(os.environ.get('NL2', '10'))
BPL = int(os.environ.get('BPL', '20'))  # 2026-12-06: boards per lesson; tuning at 20 lessons needs fewer boards per lesson (only 159 non-test boards)
PASSES = int(os.environ.get('PASSES', '200'))
DELAY_ENV = os.environ.get('DELAY')
DELAY = int(DELAY_ENV) if DELAY_ENV is not None else -1
if DELAY == -1:
    DELAY = 10 * NL1 * PASSES * BPL

# ---- data ----
X, boards, cert = smc.load_data()
fam, walk, counts = smc.make_families(boards, test_min=TEST_N)
RULE = os.environ.get('RULE', 'local')


def post(hh):
    return (1 - hh * hh) if RULE == 'deriv' else 1.
WMAX = float(os.environ.get('WMAX', 0))  # 0 = no bound (same as bound84/stageB84)
DOP = os.environ.get('DOP', 'global')  # 'global' | 'gate' | 'lin'
GATE = float(os.environ.get('GATE', '0.9'))
GLO = float(os.environ.get('GLO', '0.5'))
CODE = os.environ.get('CODE', 'sparse')  # 2026-12-20: 'sparse' = stageB86; 'dense' = graded activity of every Kenyon cell; 2026-12-22: 'both' = dense plus sparse on/off codes appended
assert CODE in ('sparse', 'dense', 'both')
DENSE = CODE in ('dense', 'both')
BOTH = CODE == 'both'
PROJ = int(os.environ.get('PROJ', 0))  # 2026-12-22: remove the top PROJ principal directions of a label-free fit sample (needs DENSE)
WHITEN = float(os.environ.get('WHITEN', 0))  # 2026-12-22: partial whitening strength of the dense code (needs DENSE)
assert not (PROJ and WHITEN), 'PROJ and WHITEN are exclusive'
if PROJ or WHITEN: assert DENSE, 'PROJ and WHITEN need CODE=dense or both'
if DENSE: assert float(os.environ.get('WMAX', 0)) == 0, 'CODE=dense supports WMAX=0 only'
def gain(hh):
    # Per-compartment dopamine gain from that compartment's own output (MBON-to-DAN feedback). Not the slope 1 - hh^2.
    if DOP == 'gate': return np.where(np.abs(hh) > GATE, GLO, 1.0)
    if DOP == 'lin': return 1.0 - np.abs(hh)
    return 1.0
def bounded(W, a, dW):
    # Soft bound on each connection, using only that connection's own value (allowed by test 3):
    # increases scale by (1 - w/WMAX), decreases by (1 + w/WMAX); result clipped to [-WMAX, WMAX].
    if WMAX <= 0:
        W[a] += dW
        return
    w = W[a]
    W[a] = np.clip(w + dW * np.where(dW > 0, 1 - w / WMAX, 1 + w / WMAX), -WMAX, WMAX)


def build_codes_fit(X, boards, k, fit):
    # As smc.build_codes(hom=True, dense=False), but mean and spread come only from boards in `fit`.
    n, s1 = 0, np.zeros(smc.KC_N)
    for bb in fit:
        s1 += smc.centred(X, [i for i, _ in boards[bb]]).sum(0); n += len(boards[bb])
    mu = s1 / n; ss = np.zeros(smc.KC_N)
    for bb in fit:
        ss += ((smc.centred(X, [i for i, _ in boards[bb]]) - mu) ** 2).sum(0)
    sd = np.sqrt(ss / n) + 1e-9; out = {}
    for bb, mv in boards.items():
        D = (smc.centred(X, [i for i, _ in mv]) - mu) / sd
        C = np.zeros(D.shape, np.uint8); np.put_along_axis(C, np.argsort(-D, 1)[:, :k], 1, 1); out[bb] = C
    return out


_fit = [bb for bb in boards if fam[bb] != 'test']
P = TW = None
SPW = 0.0
if DENSE:
    # Mean and spread over every row of the tune and delay boards, without per-board centring.
    _n, _s1, _s2 = 0, np.zeros(smc.KC_N), np.zeros(smc.KC_N)
    for bb in _fit:
        _A = np.asarray(X[[i for i, _ in boards[bb]]], np.float64); _n += len(_A); _s1 += _A.sum(0); _s2 += (_A * _A).sum(0)
    MU = _s1 / _n; SD = np.sqrt(np.maximum(_s2 / _n - MU * MU, 0)) + 1e-9
    if PROJ or WHITEN or BOTH:
        # 2026-12-22: label-free sample of fit rows (20,000 rows at most), drawn with its own rng so no other random stream moves.
        _rows = sorted(i for bb in _fit for i, _ in boards[bb])
        _pick = np.sort(np.random.default_rng(20261222).choice(len(_rows), size=min(20000, len(_rows)), replace=False))
        _sel = [_rows[k] for k in _pick]
        S = np.empty((len(_sel), smc.KC_N))
        for c0 in range(0, len(_sel), 2000):  # chunked read keeps the memmap reads small
            S[c0:c0 + 2000] = (np.asarray(X[_sel[c0:c0 + 2000]], np.float64) - MU) / SD
        if PROJ or WHITEN:
            C = S.T @ S / len(S)
            lam, U = np.linalg.eigh(C)
            del C
            if PROJ: P = U[:, ::-1][:, :PROJ].copy()
            if WHITEN:
                lp = lam.clip(0)
                TW = ((U * (np.sqrt(lp.mean()) / np.sqrt(lp + WHITEN * lp.mean()))) @ U.T).astype(np.float64)
        if BOTH:
            SPW = float(np.sqrt((S ** 2).sum(1).mean() / K))  # sparse part gets the same average squared length as the dense part
        del S
    if BOTH:
        codes01 = build_codes_fit(X, boards, K, _fit)
    _zc = {}
    def Zc(b):
        if b not in _zc:
            _A = (np.asarray(X[[i for i, _ in boards[b]]], np.float64) - MU) / SD
            if PROJ: _A = _A - (_A @ P) @ P.T
            if WHITEN: _A = _A @ TW
            if BOTH: _A = np.hstack([_A, SPW * codes01[b].astype(np.float64)])
            _A = _A.astype(np.float32)
            _zc[b] = (_A, (_A.astype(np.float64) ** 2).sum(1))
        return _zc[b]
else:
    codes01 = build_codes_fit(X, boards, K, _fit)
z = np.load(os.path.normpath(os.path.join(os.path.dirname(smc.__file__), '..', '..', '..', '.cache', 'sparse-memory-matrices.npz')))  # repo .cache, wherever this file runs
keep = z['types'] != 'MBON22'
KM = z['KM'][:, keep]
Mk = (KM > 0).astype(np.float32)
if BOTH: Mk = np.vstack([Mk, Mk])  # 2026-12-22: each Kenyon cell has a dense copy and a sparse copy, both with its real output wiring
v = z['VAL'][keep].astype(np.float32)

idx, cats, safe = {}, {}, {}
for b, mv in boards.items():
    if not DENSE:
        idx[b] = np.nonzero(codes01[b])[1].reshape(len(mv), K).astype(np.int32)
    cl = []
    for _, uci in mv:
        e = cert.get((b, uci))
        cl.append(None if e is None else e[0])
    cats[b] = cl
    safe[b] = np.array([c == 'safe' for c in cl], dtype=bool)


def outcome(c):
    if c == 'safe':
        return 1.
    if c in ('unsafe', 'quiet'):
        return -1.
    return None


# ---- lessons ----
excl = set(json.load(open(CHESS_EXCLUDE))['boards']) if CHESS_EXCLUDE else set()
fl = [b for b in walk if fam[b] in FAMILY.split(',') and b not in excl]
if STRICT and len(fl) < (NL1 + NL2) * BPL:
    raise SystemExit(f'STRICT: {len(fl)} usable boards, need {(NL1 + NL2) * BPL} for {NL1 + NL2} lessons of {BPL}')
if STRICT:
    fl = fl[:(NL1 + NL2) * BPL]
nL = min(len(fl) // BPL, NL1 + NL2)
if nL < NL1 + NL2:
    NL2 = min(NL2, max(nL - NL1, 0))
    NL1 = min(NL1, nL)
nL = NL1 + NL2
lessons = [fl[BPL * i:BPL * i + BPL] for i in range(nL)]
_used = {b for Lb_ in lessons for b in Lb_}
pool = [b for b in walk if fam[b] == 'delay' and b not in _used and b not in excl]  # 2026-12-05: tuning runs teach delay boards too; keep delay pulses off taught boards
if STRICT and DELAY_N > 0 and len(pool) < DELAY_N:
    raise SystemExit(f'STRICT: delay pool has {len(pool)} boards, need DELAY_N={DELAY_N}')
if DELAY_N > 0:
    pool = pool[:DELAY_N]
print(f'lessons {nL} delay pool {len(pool)} boards', flush=True)


# ---- model ----
def hm(W, b):
    if DENSE:
        return np.tanh(Zc(b)[0] @ W)
    return np.tanh(W[idx[b]].sum(1))


def hrow(W, b, m):
    # Output-cell activity for one move (CODE=dense or both only).
    return np.tanh(Zc(b)[0][m] @ W)


def push(W, b, m, vec):
    # CODE=dense update for one move: its activity over its squared length, times the output-cell vector, masked by wiring.
    z_, zz_ = Zc(b)
    W += np.outer(z_[m] / zz_[m], vec).astype(np.float32) * Mk


def board_score(W, b):
    s = hm(W, b) @ v
    best = s == s.max()
    return float(safe[b][best].mean())


def lesson_score(W, L):
    return float(np.mean([board_score(W, b) for b in lessons[L]]))


def rec_end(phase, seed, L, bb, W):
    # One record line: the board's pick under weights W, and whether that pick is safe.
    j = int(np.argmax(hm(W, bb) @ v))
    return dict(seed=seed, phase=phase, lesson=L + 1, board=bb, end_pick=boards[bb][j][1], end_safe=bool(safe[bb][j]))


def hashes():
    h = hashlib.sha256()
    if DENSE:
        h.update(MU.tobytes()); h.update(SD.tobytes())
        if PROJ: h.update(P.tobytes())
        if WHITEN: h.update(TW.tobytes())
        if BOTH:
            h.update(np.float64(SPW).tobytes())
            for bb in walk:
                h.update(codes01[bb].tobytes())
    for bb in ([] if DENSE else walk):
        h.update(idx[bb].tobytes())
    return dict(families_sha256=hashlib.sha256(json.dumps(sorted(fam.items())).encode()).hexdigest(),
                codes_sha256=h.hexdigest(),
                data_sha256=dict(keys=smc.sm.sha256(smc.DATA / 'keys.json'),
                                 certificates=smc.sm.sha256(smc.DATA / 'certificates.jsonl'),
                                 kc_cache=smc.kc_cache_sha256(smc.DATA / 'kc-cache.f32')))


def other_of(rng, n, lab):
    o = int(rng.integers(n - 1))
    return o + 1 if o >= lab else o


def pairs_for(rng, b, lab, W=None):
    n = len(boards[b])
    out = [(lab, 1.)]
    if n > 1:
        if NEG == 'hard' and W is not None:
            sc = hm(W, b) @ v; sc[lab] = -np.inf; out.append((int(np.argmax(sc)), -1.))
        else:
            out.append((other_of(rng, n, lab), -1.))
    return out


def apply(W, b, pairs, st):
    for m, o in pairs:
        if DENSE:
            hh = hrow(W, b, m)
            push(W, b, m, st * (o - np.tanh(hh @ v)) * v * post(hh) * gain(hh))
            continue
        a = idx[b][m]
        hh = np.tanh(W[a].sum(0))
        bounded(W, a, st / K * (o - np.tanh(hh @ v)) * v * post(hh)*gain(hh) * Mk[a])


def delay_phase(seed, Ws, Lc, labs_):
    # Pulsed random smells into a fresh fast store Wd; then one rest with the pulsed items (or SINGLE: straight in).
    rd_ = np.random.default_rng(8000 + seed)
    Wd = np.zeros_like(Ws)
    dl = []
    for _ in range(DELAY):
        b = pool[int(rd_.integers(len(pool)))]
        m = int(rd_.integers(len(boards[b])))
        if rd_.random() < 0.1:
            o = 1. if rd_.random() < 0.5 else -1.
            if DENSE:
                hh = np.tanh(Zc(b)[0][m] @ (Ws + Wd))
                push(Wd, b, m, ETA * o * v * post(hh))
                dl.append((b, m))
                continue
            a = idx[b][m]
            hh = np.tanh((Ws[a] + Wd[a]).sum(0))
            bounded(Wd, a, ETA / K * o * v * post(hh) * Mk[a])
            dl.append(a)
    if SINGLE:
        Ws += Wd
    else:
        Wn = Ws + Wd
        Rr = CC * Lc + NN
        for i in range(Rr):
            st = ETA_R * (1 - i / Rr) + 0.02 * ETA_R
            if dl and rd_.random() < NN / Rr:
                if DENSE:
                    b, m = dl[int(rd_.integers(len(dl)))]
                    p = 1. if hrow(Wn, b, m) @ v > 0 else -1.
                    hh = hrow(Ws, b, m)
                    push(Ws, b, m, st * (p - np.tanh(hh @ v)) * v * post(hh) * gain(hh))
                    continue
                a = dl[int(rd_.integers(len(dl)))]
                p = 1. if np.tanh(Wn[a].sum(0)) @ v > 0 else -1.
                hh = np.tanh(Ws[a].sum(0))
                bounded(Ws, a, st / K * (p - np.tanh(hh @ v)) * v * post(hh)*gain(hh) * Mk[a])
            else:
                j = int(rd_.integers(Lc))
                bb = lessons[j][int(rd_.integers(len(lessons[j])))]
                apply(Ws, bb, pairs_for(rd_, bb, labs_[j][bb], Ws), st)
        Ws *= SHRINK
    return np.array([lesson_score(Ws, i) for i in range(Lc)])


def run(seed):
    t0 = time.time()
    r = np.random.default_rng(seed)
    rf = np.random.default_rng(5000 + seed)
    Ws = r.normal(0, 0.1 / np.sqrt(K), Mk.shape).astype(np.float32) * Mk * INITS
    snaps = [Ws.copy()] if SAVEW else None
    w_delay = None
    acq, fast, labs, recs = [], [], [], []
    # Pinned shuffle control (sparse-consolidating-memory.md): each board's outcome labels permuted once across its legal moves.
    permc = {b: rf.permutation(len(cats[b])) for Lb_ in lessons for b in Lb_} if FB == 'shuffle' else None
    t1 = td = None
    # 2026-12-09: per-teaching-event records (STRICT only). Reads values already computed; no RNG draws.
    ev = []  # (lesson, pass, board index in fl, j, KC row, unaided top, s_j, s_top, p_j, o_true, o_used, skipped)
    bpos = {bb: i for i, bb in enumerate(fl)}
    for L in range(nL):
        Lb = lessons[L]
        if STRICT:  # unaided picks: slow store before this lesson's teaching; no RNG used
            unaided = {bb: int(np.argmax(hm(Ws, bb) @ v)) for bb in Lb}
        Wf = np.zeros_like(Ws)
        npos = ntot = 0
        if FB != 'off':
            for ps_ in range(PASSES):
                for t in r.permutation(len(Lb)):
                    b = Lb[t]
                    H = hm(Ws + Wf, b)
                    s = H @ v
                    p = np.exp((s - s.max()) / T)
                    p /= p.sum()
                    j = int(r.choice(len(s), p=p))
                    ot = outcome(cats[b][permc[b][j]] if FB == 'shuffle' else cats[b][j])
                    if STRICT:
                        sk = ot is None
                        ev.append((L, ps_, bpos[b], j, boards[b][j][0], int(np.argmax(s)), float(s[j]), float(s.max()), float(p[j]),
                                   0 if outcome(cats[b][j]) is None else int(outcome(cats[b][j])),
                                   0 if sk else int(-ot if FB == 'swap' else ot), int(sk), boards[b][j][1]))
                    if ot is None:
                        continue
                    o = -ot if FB == 'swap' else ot
                    npos += ot > 0
                    ntot += 1
                    hh = H[j]
                    if DENSE:
                        push(Wf, b, j, ETA * (o - np.tanh(hh @ v)) * v * post(hh) * gain(hh))
                        continue
                    a = idx[b][j]
                    bounded(Wf, a, ETA / K * (o - np.tanh(hh @ v)) * v * post(hh)*gain(hh) * Mk[a])
        fast.append(lesson_score(Ws + Wf, L))
        if SINGLE:
            Ws += Wf
        elif FB != 'off':
            Wn = Ws + Wf
            topn = {bb: int(np.argmax(hm(Wn, bb) @ v)) for bb in Lb}
            Rr = CC * L + NN
            for i in range(Rr):
                st = ETA_R * (1 - i / Rr) + 0.02 * ETA_R
                if L == 0 or r.random() < NN / Rr:
                    jj = L
                else:
                    jj = int(r.integers(L))
                if jj < L:
                    bb = lessons[jj][int(r.integers(len(lessons[jj])))]
                    lab = labs[jj][bb]
                else:
                    bb = Lb[int(r.integers(len(Lb)))]
                    lab = topn[bb]
                apply(Ws, bb, pairs_for(r, bb, lab, Ws), st)
            Ws *= SHRINK
        acq.append(lesson_score(Ws, L))
        labs.append({bb: int(np.argmax(hm(Ws, bb) @ v)) for bb in Lb})
        if STRICT:
            for bb in Lb:
                j0, j1 = unaided[bb], labs[L][bb]
                recs.append(dict(seed=seed, lesson=L + 1, board=bb, moves=[u for _, u in boards[bb]], outcomes=cats[bb],
                                 certificateSha256=[(cert.get((bb, u)) or (None, None))[1] for _, u in boards[bb]],
                                 unaided_pick=boards[bb][j0][1], unaided_safe=bool(safe[bb][j0]),
                                 after_rest_pick=boards[bb][j1][1], after_rest_safe=bool(safe[bb][j1])))
        if SAVEW: snaps.append(Ws.copy())
        _aw = np.abs(Ws[Mk > 0]); _p50, _p99 = np.percentile(_aw, [50, 99])
        print(f'seed {seed} lesson {L + 1}: fast {fast[-1]:.3f} after rest {acq[-1]:.3f} |w| p50 {_p50:.4f} p99 {_p99:.4f} max {_aw.max():.4f}', flush=True)
        if L + 1 == NL1:
            t1 = np.array([lesson_score(Ws, i) for i in range(NL1)])
            d1 = np.array(acq[:NL1]) - t1
            print(f'TEST1 seed {seed} : drop mean {d1.mean():+.3f} max {d1.max():+.3f} >0.10: {(d1 > 0.10).sum()}', flush=True)
            agree = [float(np.mean([int(np.argmax(hm(Ws, bb) @ v)) == labs[i][bb] for bb in lessons[i]])) for i in range(NL1)]
            labsafe = [float(np.mean([safe[bb][labs[i][bb]] for bb in lessons[i]])) for i in range(NL1)]
            print('LABELS agree ' + ' '.join(f'{x:.2f}' for x in agree) + ' | label score ' + ' '.join(f'{x:.2f}' for x in labsafe), flush=True)
            print('LOST1', [bb for bb in lessons[0] if int(np.argmax(hm(Ws, bb) @ v)) != labs[0][bb]], flush=True)
            for bb in ([] if DENSE else lessons[0]):
                j0 = labs[0][bb]
                j1 = int(np.argmax(hm(Ws, bb) @ v))
                if j1 == j0:
                    continue
                A = set(idx[bb][j0].tolist())
                best = (0., None)
                for LL in range(1, NL1):
                    for b2 in lessons[LL]:
                        for j2, row in enumerate(idx[b2]):
                            if outcome(cats[b2][j2]) is None or outcome(cats[b2][j2]) == outcome(cats[bb][j0]):
                                continue
                            ovl = len(A & set(row.tolist())) / K
                            if ovl > best[0]:
                                best = (ovl, (LL + 1, b2, j2))
                print('LOSTD', bb, 'label', j0, cats[bb][j0], 'now', j1, cats[bb][j1], 'max opposite overlap later', round(best[0], 3), best[1], flush=True)
            if DELAY > 0 and FB != 'off':
                td = delay_phase(seed, Ws, NL1, labs)
                if STRICT:
                    recs += [rec_end('after_delay', seed, LL, bb, Ws) for LL in range(NL1) for bb in lessons[LL]]
                if SAVEW: w_delay = Ws.copy()  # delay_phase changes Ws in place
                dd = np.array(acq[:NL1]) - td
                print(f'DELAY seed {seed} : {DELAY} steps, first {NL1} drop from right after mean {dd.mean():+.3f} max {dd.max():+.3f}', flush=True)

    e = np.array([lesson_score(Ws, i) for i in range(nL)])
    if STRICT:
        recs += [rec_end('end', seed, LL, bb, Ws) for LL in range(nL) for bb in lessons[LL]]
    a = np.array(acq)
    d2 = a[:NL1] - e[:NL1]
    print(f'END seed {seed}: right after mean {a.mean():.3f} min {a.min():.3f} <0.60: {(a < 0.6).sum()}; '
          f'end mean {e.mean():.3f} min {e.min():.3f}; test2 drop mean {d2.mean():+.3f} max {d2.max():+.3f} '
          f'>0.15: {(d2 > 0.15).sum()}; wall {time.time() - t0:.0f}s', flush=True)

    tag = f'sB86-s{seed}-{RULE}' if not DENSE else f'sB88-{CODE}-s{seed}-{RULE}'  # 2026-12-22: prefix sB88 and the code name (dense, both)
    if PROJ: tag += f'-proj{PROJ}'
    if WHITEN: tag += f'-whiten{WHITEN:g}'
    if WMAX > 0: tag += f'-wmax{WMAX}'
    if DOP!='global': tag+=f'-dop{DOP}'
    if DOP=='gate': tag+=f'-g{GATE}-{GLO}'
    if BPL != 20: tag += f'-bpl{BPL}'
    if SINGLE:
        tag += '-single'
    if FB != 'true':
        tag += f'-fb{FB}'
    if os.environ.get('CHESS_DATA'):
        tag += '-' + os.path.basename(os.environ['CHESS_DATA'])
    if T != 0.3:
        tag += f'-T{T}'
    if CC != 10000:
        tag += f'-cc{CC}'
    if NEG != 'random':
        tag += f'-neg{NEG}'
    if SHRINK != 1:
        tag += f'-sh{SHRINK}'
    if INITS != 1:
        tag += f'-init{INITS}'
    if ETA != 0.5:
        tag += f'-eta{ETA}'
    if FAMILY != 'test':
        tag += f"-{FAMILY.replace(',', '+')}"
    if (NL1, NL2, PASSES) != (10, 10, 200):
        tag += f'-L{NL1}-{NL2}-p{PASSES}'
    if DELAY_ENV is not None:
        tag += f'-delay{DELAY}'
    if STRICT:
        tag += '-strict'
    ex = CHESS_EXCLUDE
    args = dict(chess_data=str(smc.DATA), chess_exclude=ex,
                chess_exclude_sha256=smc.sm.sha256(smc.Path(ex)) if ex else None,
                seed=seed, dop=DOP, gate=GATE, glo=GLO, FB=FB, SINGLE=SINGLE, FAMILY=FAMILY, NL1=NL1, NL2=NL2, BPL=BPL, PASSES=PASSES, DELAY=DELAY,
                K=K, CODE=CODE, PROJ=PROJ, WHITEN=WHITEN, ETA=ETA, T=T, CC=CC, NN=NN, ETA_R=ETA_R, nL=nL, SHRINK=SHRINK, INITS=INITS, NEG=NEG, WMAX=WMAX,
                TEST_N=TEST_N, DELAY_N=DELAY_N, STRICT=STRICT, RULE=RULE, SAVEW=SAVEW)
    with open(os.path.join(HERE, tag + '.json'), 'w') as f:
        json.dump(dict(args=args, acq=[float(x) for x in acq], fast=[float(x) for x in fast],
                       t1=None if t1 is None else t1.tolist(), td=None if td is None else td.tolist(),
                       e=e.tolist(), lesson_boards=lessons, delay_pool=pool, **hashes()), f)
    if STRICT:
        with open(os.path.join(HERE, tag + '.records.jsonl'), 'w') as f:
            for r_ in recs:
                f.write(json.dumps(r_) + '\n')
        # 2026-12-09: teaching events (one row per draw in the teaching loop, skipped draws included with skipped=1).
        c_ = list(zip(*ev)) if ev else [[]] * 13
        np.savez_compressed(os.path.join(HERE, tag + '.events.npz'),
            lesson=np.array(c_[0], dtype=np.int16), pass_idx=np.array(c_[1], dtype=np.int16),
            board=np.array(c_[2], dtype=np.int32), j=np.array(c_[3], dtype=np.int16),
            row=np.array(c_[4], dtype=np.int32), top=np.array(c_[5], dtype=np.int16),
            s_j=np.array(c_[6], dtype=np.float32), s_top=np.array(c_[7], dtype=np.float32),
            p_j=np.array(c_[8], dtype=np.float32), o_true=np.array(c_[9], dtype=np.int8),
            o_used=np.array(c_[10], dtype=np.int8), skipped=np.array(c_[11], dtype=np.int8),
            uci=np.array(c_[12], dtype=str), board_ids=np.array(fl, dtype=str))
    if SAVEW:  # several seeds on one CLI call overwrite this same file
        # 2026-12-09: self-contained npz for the viewer. fen = first certificate rootFen per board id ('' if none).
        flat = [bb for L_ in lessons for bb in L_]
        fen_of = {}
        with open(smc.DATA / 'certificates.jsonl', encoding='utf8') as f:
            for line in f:
                o = json.loads(line)
                if 'uci' in o and not fen_of.get(o['id']):
                    fen_of[o['id']] = o.get('proof', {}).get('certificate', {}).get('rootFen', '') or ''
        mv_board, mv_uci, mv_cat, mv_out = [], [], [], []
        for bi, bb in enumerate(flat):
            assert len(boards[bb]) == len(cats[bb]) and (DENSE or len(idx[bb]) == len(boards[bb]))
            for j, (_, uci) in enumerate(boards[bb]):
                mv_board.append(bi); mv_uci.append(uci); mv_cat.append(cats[bb][j] or '')
                mv_out.append(outcome(cats[bb][j]) or 0.0)
        np.savez_compressed(SAVEW, W=np.stack(snaps).astype(np.float32),
            W_delay=(w_delay if w_delay is not None else np.zeros((0,) + Ws.shape, np.float32)),
            lessons=np.array(lessons, dtype=str), labs=np.array([[labs[i][bb] for bb in lessons[i]] for i in range(nL)], dtype=np.int32),
            args=json.dumps(args), seed=seed, delay_after_lesson=NL1,
            boards=np.array(flat, dtype=str), fen=np.array([fen_of.get(bb, '') for bb in flat], dtype=str),
            mv_board=np.array(mv_board, dtype=np.int32), mv_uci=np.array(mv_uci, dtype=str), mv_cat=np.array(mv_cat, dtype=str),
            mv_out=np.array(mv_out, dtype=np.float32),
            mv_idx=(np.zeros((0, K), np.int32) if DENSE else np.concatenate([idx[bb] for bb in flat]).astype(np.int32)),
            code=CODE, mu=(MU.astype(np.float64) if DENSE else np.zeros(0)), sd=(SD.astype(np.float64) if DENSE else np.zeros(0)),
            proj=(P if PROJ else np.zeros((0, 0))), whiten=(TW if WHITEN else np.zeros((0, 0))),
            spw=np.float64(SPW if BOTH else 0.0), K=np.int64(K),
            v=v.astype(np.float32), types=z['types'][keep].astype(str), T=float(T))
        print('SAVEW', SAVEW, flush=True)


if __name__ == '__main__':
    seeds = [int(x) for x in sys.argv[1:]] or [1, 2]
    for sd in seeds:
        run(sd)
