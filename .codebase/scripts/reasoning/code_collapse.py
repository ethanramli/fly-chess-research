"""usage: code_collapse.py OUT_DIR. Report: research/reports/code-collapse/README.md. Where on the way from the eyes to the Kenyon cells does the fly's code collapse onto few directions?
Uses the reader-ceiling activity: 1,583 twin pairs. For each wiring, view and cell group it takes good board minus bad board, scales each cell by its spread over all boards,
and counts effective directions (sum of eigenvalues squared over the sum of squared eigenvalues), the share of the largest one, and the share of cells that change at all.
Reading: the first group on the way where the fly has less than half the shuffled wirings' median count is where the loss begins. No answer is fitted and no verdict depends on this."""
import json, os, sys
from pathlib import Path
os.environ.update(OMP_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1'); import numpy as np
R = Path(__file__).resolve().parents[3]; os.chdir(R); sys.path.insert(0, '.codebase/scripts/reasoning'); O = Path(sys.argv[1]); O.mkdir(parents=True, exist_ok=True)
from read_visual_routes import GROUPS
from phase_checks import cell_types
C = Path('runs/reader-ceiling-2026-12-24'); P = json.loads((C / 'boards/pairs.json').read_text()); a = np.array([p['good'] for p in P]); b = np.array([p['bad'] for p in P])
T = cell_types(); visual = np.array([t in ('KCg-d', 'KCab-p') for t in T])
def code(X, cols):
    s = np.concatenate([np.asarray(X[:, c], np.float32).std(0) for c in np.array_split(cols, 8)]); on = s > 1e-9; cols, s = cols[on], s[on]; n = len(P); G = np.zeros((n, n)); moved = 0; top = None
    for c, q in zip(np.array_split(cols, 16), np.array_split(s, 16)):
        Y = np.asarray(X[:, c], np.float32); D = (Y[a] - Y[b]) / q; G += D @ D.T; moved += int((np.abs(D) > .01).any(0).sum())
    e = np.linalg.eigvalsh(G)[::-1]; e = np.maximum(e, 0)
    return dict(cells=int(len(on)), live=int(on.sum()), changing=moved, directions=float(e.sum() ** 2 / (e ** 2).sum()), largest=float(e[0] / e.sum()), size=float(np.sqrt(np.trace(G) / n / max(1, on.sum()))))
rows = []
for v in ('gaze', 'v2'):
    n = len(json.loads((C / f'caches/raw-{v}.f32.index.json').read_text())); r = code(np.memmap(C / f'caches/raw-{v}.f32', '<f4', 'r').reshape(-1, n), np.arange(n)); rows.append(dict(view=v, wiring='any', group='eyes', **r)); print(rows[-1], flush=True)
    for w in ('fly', 'eyes-straight', 'shuffled-1', 'shuffled-2', 'shuffled-3'):
        d = C / f'caches/{w}-{v}'; ix = json.loads((d / 'routes-index.json').read_text(encoding='utf8')); X = np.memmap(d / 'routes.f32', '<f4', 'r').reshape(-1, len(ix)); K = np.memmap(d / 'kc-cache.f32', '<f4', 'r').reshape(-1, 5177)
        for g, Z, cols in [(g, X, np.flatnonzero([GROUPS[g](c) for c in ix])) for g in ('visual projection', 'central complex')] + [('all Kenyon cells', K, np.arange(5177)), ('visual Kenyon cells', K, np.flatnonzero(visual)), ('other Kenyon cells', K, np.flatnonzero(~visual))]:
            rows.append(dict(view=v, wiring=w, group=g, **code(Z, cols))); print({k: round(x, 3) if isinstance(x, float) else x for k, x in rows[-1].items()}, flush=True)
(O / 'records.jsonl').write_text(''.join(json.dumps(r) + '\n' for r in rows))
