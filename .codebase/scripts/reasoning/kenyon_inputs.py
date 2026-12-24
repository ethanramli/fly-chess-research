"""Exploratory. Who feeds the Kenyon cells in the wiring map? Share of input synapses by kind of source cell, and the single cells that reach the most Kenyon cells.
usage: kenyon_inputs.py OUT.json. Report: research/reports/code-collapse/README.md. The saved matrix has one row per receiving cell."""
import csv, json, sys
from pathlib import Path
import numpy as np
R = Path(__file__).resolve().parents[3]; sys.path.insert(0, str(R / '.codebase/scripts/reasoning')); from phase_checks import cell_types
z = np.load(R / '.cache/full.npz'); ids, ptr, col, syn, sgn = (z[k] for k in ('root_ids', 'csr_indptr', 'csr_indices', 'syn_count', 'sign')); n = len(ids)
row = np.repeat(np.arange(n, dtype=np.int32), np.diff(ptr)); src, dst = col, row
at = {int(r): i for i, r in enumerate(ids)}; sup, cls, typ = (np.full(n, '', dtype=object) for _ in range(3))
with open(R / '.cache/flywire-annotations-v2.1.0.tsv', encoding='utf8') as f:
    for r in csv.DictReader(f, delimiter='\t'):
        i = at.get(int(r['root_id']))
        if i is not None: sup[i], cls[i], typ[i] = r['super_class'], r['cell_class'], r['cell_type'] or r['hemibrain_type']
kc = np.flatnonzero(cls == 'Kenyon_Cell'); T = cell_types(); vis = np.zeros(n, bool); vis[kc[np.isin(T, ['KCg-d', 'KCab-p'])]] = True; oth = np.zeros(n, bool); oth[kc] = True; oth &= ~vis
def kind(i):
    if cls[i] == 'Kenyon_Cell': return 'visual Kenyon cells' if vis[i] else 'other Kenyon cells'
    if sup[i] in ('visual_projection', 'optic', 'sensory') and cls[i] != 'olfactory': return {'visual_projection': 'visual projection', 'optic': 'optic lobe', 'sensory': 'other senses'}[sup[i]]
    if typ[i] in ('APL', 'DPM'): return typ[i]
    return {'ALPN': 'antennal-lobe projection (smell)', 'DAN': 'dopamine', 'MBON': 'mushroom-body output'}.get(cls[i], 'other central')
K = {i: kind(i) for i in np.unique(src[vis[dst] | oth[dst]])}; out = {}
for name, m in (('visual Kenyon cells', vis), ('other Kenyon cells', oth)):
    e = m[dst]; tot = syn[e].sum(); s = {}; [s.__setitem__(K[i], s.get(K[i], 0) + w) for i, w in zip(src[e], syn[e])]
    fed = lambda k: int(len(np.unique(dst[e][[K[i] == k for i in src[e]]]))); reach = np.bincount(src[e], minlength=n); wt = np.bincount(src[e], syn[e], n); top = np.argsort(-reach)[:6]
    out[name] = dict(cells=int(m.sum()), synapses=float(tot), share={k: round(float(v / tot), 4) for k, v in sorted(s.items(), key=lambda x: -x[1])}, cells_with_visual_projection_input=fed('visual projection'),
                     visual_projection_sources=int(len(np.unique(src[e][[K[i] == 'visual projection' for i in src[e]]]))), widest=[dict(type=str(typ[i]), kind=K[i], reaches=int(reach[i]), share=round(float(wt[i] / tot), 4), sign=int(sgn[src == i][0])) for i in top])
Path(sys.argv[1]).write_text(json.dumps(out, indent=1)); print(json.dumps(out, indent=1))
