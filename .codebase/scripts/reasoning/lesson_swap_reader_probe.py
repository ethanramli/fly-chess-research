# reader_probe.py (exploratory, 2026-12-22, Science Review of check 5): does the closed-form reader on the fly's
# scaled code fail because of its ridge strength? Lessons 0-3 of the fly's recorded events, several ridge strengths,
# with and without per-lesson centring. Reports taught-board score, training fit and eigenvalues above the ridge.
import importlib.util, json, os, sys
import numpy as np
mod, events, out = sys.argv[1], sys.argv[2], sys.argv[3]
spec = importlib.util.spec_from_file_location('b87', mod); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
with np.load(events) as f:
    ev = {k: f[k] for k in ('lesson', 'board', 'j', 'skipped', 'o_true')}
res = []
for L in range(4):
    sel = {}
    for i in np.nonzero((ev['lesson'] == L) & ~ev['skipped'].astype(bool))[0]:
        sel[(int(ev['board'][i]), int(ev['j'][i]))] = float(ev['o_true'][i])
    keys = sorted(sel)
    Zb = {m.fl[bi]: m.Zc(m.fl[bi])[0].astype(np.float64) for bi in {k[0] for k in keys}}
    Xt = np.stack([Zb[m.fl[bi]][j] for bi, j in keys]); y = np.array([sel[k] for k in keys])
    moves = sum(len(Zb[b]) for b in Zb)
    for centre in (False, True):
        mu = Xt.mean(0) if centre else 0
        X = Xt - mu; K = X @ X.T; eig = np.clip(np.linalg.eigvalsh(K), 0, None)
        for rel in (1e-3, 1e-6, 1e-9):
            lam = rel * np.trace(K) / len(y)
            al = np.linalg.solve(K + lam * np.eye(len(y)), y); w = X.T @ al
            fit = float(np.mean(np.sign(X @ w) == y))
            sc = [float(m.safe[b][(s := (Zb[b] - mu) @ w) == s.max()].mean()) for b in m.lessons[L]]
            r = dict(lesson=L, centre=centre, rel=rel, n=len(y), moves=moves, fit=fit, score=float(np.mean(sc)),
                     eig_above=int((eig > lam).sum()))
            res.append(r); print(json.dumps(r), flush=True)
json.dump(res, open(out, 'w'), indent=1)
