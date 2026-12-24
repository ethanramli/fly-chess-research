import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'scripts' / 'reasoning'))
import read_visual_routes as rv


def recs(clean, noisy=None, group='ring'):
    rows = [dict(group=g, view=v, reader=r, noise=n, lead={w: [0.0, -.05, .05] for w in rv.WIRINGS[1:]})
            for g in rv.GROUPS for v in rv.VIEWS for r in ('linear 1', 'nonlinear 1') for n in (False, True)]
    for r in rows:
        if (r['group'], r['view'], r['reader']) == (group, 'gaze', 'linear 1'):
            r['lead'] = {w: (noisy or clean) if r['noise'] else clean for w in rv.WIRINGS[1:]}
    return rows


def test_each_verdict():
    assert rv.verdict(recs([.15, .05, .25]))[0] == 'Candidate'
    assert rv.verdict(recs([.15, .05, .25], [.02, -.05, .08]))[0] == 'Inconclusive'   # lost with noise
    assert rv.verdict(recs([.05, -.05, .15]))[0] == 'Inconclusive'
    assert rv.verdict(recs([0, -.05, .05]))[0] == 'Closed'
    assert rv.verdict(recs([.15, .05, .25], group='visual projection'))[0] == 'Closed'   # reference cells cannot win


def test_a_group_that_reads_only_on_the_fly_is_a_candidate(tmp_path):
    rng = np.random.default_rng(0); n = 80
    pairs = [{'game': f'g{i // 2}', 'good': 2 * i + 1, 'bad': 2 * i + 2} for i in range(n)]
    (tmp_path / 'pairs.json').write_text(json.dumps(pairs))
    cell = lambda cls, sup, t, h='': dict(cellClass=cls, superClass=sup, type=t, hemibrain=h)
    index = [cell('CX', 'central', 'ER2')] * 3 + [cell('CX', 'central', 'hDeltaA', 'FB4A')] * 3 + [cell('', 'visual_projection', 'LC4')] * 3
    for v in rv.VIEWS:
        for w in rv.WIRINGS:
            d = tmp_path / 'caches' / f'{w}-{v}'; d.mkdir(parents=True)
            X = rng.normal(size=(2 * n + 1, 9)).astype('<f4')
            if w == 'fly': X[[p['good'] for p in pairs], 0] += 6
            X.tofile(d / 'routes.f32'); (d / 'routes-index.json').write_text(json.dumps(index))
    rv.main(['--pairs', str(tmp_path / 'pairs.json'), '--caches', str(tmp_path / 'caches'), '--out', str(tmp_path / 'out')])
    s = json.loads((tmp_path / 'out/summary.json').read_text())
    assert s['verdict'] == 'Candidate' and ['ring', 'gaze', 'linear 1'] in s['wins']
    assert s['cells'] == {'ring': 3, 'fan-shaped': 3, 'central complex': 6, 'visual projection': 3}
