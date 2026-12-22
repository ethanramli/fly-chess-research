# lesson_swap.py (Volume 3 ch4, Phase A step 1): swap-lessons, code-similarity and reader checks on the dense memory.
# Rules: research/reports/lesson-swap/README.md. Imports stage_b87_dense.py (not modified); its env vars must be set by the caller.
# CLI: python lesson_swap.py --memory NAME --weights W.npz --own-fast ARM.json --events SRC=PATH.events.npz [...] --out OUT.json
import argparse, hashlib, importlib.util, json
import numpy as np

MOD_PATH = r'C:\Users\ethan\Documents\fly-chess-research\.codebase\scripts\reasoning\stage_b87_dense.py'


def sha(path):
    with open(path, 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


def stats(xs):
    xs = np.asarray(xs, np.float64)
    return dict(n=len(xs), median=float(np.median(xs)), q25=float(np.percentile(xs, 25)), q75=float(np.percentile(xs, 75)))


def sigmoid(z):
    e = np.exp(-np.abs(z))  # stable: never exponentiates a large positive number
    return np.where(z >= 0, 1 / (1 + e), e / (1 + e))


def fit_reader(X, y):
    # Logistic reader on rows of X (intercept column added here). Loss: mean cross-entropy + 0.5*1e-3*||w||^2 (intercept not penalised).
    n = len(X)
    X = np.hstack([X, np.ones((n, 1))])
    vec = np.ones(X.shape[1])
    for _ in range(30):  # power iteration for the largest eigenvalue of X'X/n
        vec = X.T @ (X @ vec) / n
        vec /= np.linalg.norm(vec)
    lam = float(vec @ (X.T @ (X @ vec)) / n)
    lr = 1.0 / (0.25 * lam + 1e-3)
    reg = np.ones(X.shape[1])
    reg[-1] = 0.0
    w = np.zeros(X.shape[1])
    for _ in range(500):
        p = sigmoid(X @ w)
        w -= lr * (X.T @ (p - y) / n + 1e-3 * reg * w)
    return w


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--memory', required=True)
    ap.add_argument('--weights', required=True)
    ap.add_argument('--own-fast', required=True)
    ap.add_argument('--events', action='append', required=True)
    ap.add_argument('--out', required=True)
    a = ap.parse_args()

    spec = importlib.util.spec_from_file_location('b87', MOD_PATH)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)

    with np.load(a.weights) as z:
        W, Wd = z['W'], z['W_delay']
    events = {}
    for s in a.events:
        src, path = s.split('=', 1)
        with np.load(path) as f:
            ev = {k: f[k] for k in f.files}  # read once; np.load re-reads the zip on every access
        assert list(ev['board_ids']) == list(m.fl), f'{src}: board_ids differ from module fl'
        events[src] = (path, ev)
    assert a.memory in events, 'the --memory name must also be given as an --events source'

    # Check 1: swap lessons. Each lesson relearns from its own slow store, but makes the moves in the events file.
    check1, lesson_fast = {}, {}
    for src, (path, ev) in events.items():
        fast = []
        for L in range(m.nL):
            Ws = (Wd if L == m.NL1 else W[L]).copy()
            Wf = np.zeros_like(Ws)
            for i in np.nonzero(ev['lesson'] == L)[0]:
                b = m.fl[int(ev['board'][i])]
                j = int(ev['j'][i])
                assert m.boards[b][j][1] == str(ev['uci'][i]), f'{src}: move mismatch at event {i}'
                o = m.outcome(m.cats[b][j])
                if o is None:
                    continue
                hh = m.hm(Ws + Wf, b)[j]
                m.push(Wf, b, j, m.ETA * (o - np.tanh(hh @ m.v)) * m.v * m.post(hh) * m.gain(hh))
            fast.append(m.lesson_score(Ws + Wf, L))
            print(f'check1 src={src} lesson {L + 1} fast {fast[-1]:.3f}', flush=True)
        check1[src] = dict(per_lesson=fast, mean=float(np.mean(fast)))

    # Replay check: the memory given its own choices must reproduce its recorded per-lesson scores.
    with open(a.own_fast) as f:
        own = json.load(f)
    diff = float(np.max(np.abs(np.array(check1[a.memory]['per_lesson']) - np.array(own['fast']))))

    # Check 2: how alike are the moves on one board (no events used).
    shared, safe_cos = [], []
    for b in m.fl:
        Z = m.Zc(b)[0].astype(np.float64)
        mu = Z.mean(0)
        shared.append(float((mu @ mu) / np.mean((Z * Z).sum(1))))
        s = m.safe[b]
        if s.any() and (~s).any():
            U = Z / np.linalg.norm(Z, axis=1, keepdims=True)
            safe_cos.append(float(np.mean(U[s] @ U[~s].T)))

    # Check 3: the same events, read by a logistic reader on each lesson's tried moves.
    check3 = {}
    for src, (path, ev) in events.items():
        scores, npairs, nsafe, stried = [], [], [], []
        for L in range(m.nL):
            seen = {}
            for i in np.nonzero(ev['lesson'] == L)[0]:
                b = m.fl[int(ev['board'][i])]
                j = int(ev['j'][i])
                if m.outcome(m.cats[b][j]) is not None:
                    seen.setdefault((b, j), None)  # unique pairs, first-seen order
            pairs = list(seen)
            assert pairs, f'{src}: lesson {L + 1} has no labelled pairs'
            y = np.array([1.0 if m.cats[b][j] == 'safe' else 0.0 for b, j in pairs])
            X = np.stack([m.Zc(b)[0][j] for b, j in pairs]).astype(np.float64)
            w = fit_reader(X, y)
            bs = []
            for b in m.lessons[L]:
                s = m.Zc(b)[0].astype(np.float64) @ w[:-1] + w[-1]
                best = s == s.max()
                bs.append(float(m.safe[b][best].mean()))
            scores.append(float(np.mean(bs)))
            npairs.append(len(pairs))
            nsafe.append(int(y.sum()))
            tried = {b for b, j in pairs if m.cats[b][j] == 'safe'}
            stried.append(len(set(m.lessons[L]) & tried))
            print(f'check3 src={src} lesson {L + 1} reader {scores[-1]:.3f}', flush=True)
        check3[src] = dict(per_lesson=scores, mean=float(np.mean(scores)), n_pairs=npairs, n_safe_pairs=nsafe, safe_tried_boards=stried)

    out = dict(memory=a.memory, module_sha256=sha(MOD_PATH), weights_sha256=sha(a.weights),
               events_sha256={src: sha(p) for src, (p, _) in events.items()},
               check1=check1, replay_max_abs_diff=diff, replay_ok=bool(diff <= 0.001),
               check2=dict(shared=stats(shared), safe_cos=stats(safe_cos)), check3=check3)
    with open(a.out, 'w') as f:
        json.dump(out, f, indent=1)
    print(f'replay_max_abs_diff {diff:.6f} replay_ok {diff <= 0.001}', flush=True)


if __name__ == '__main__':
    main()
