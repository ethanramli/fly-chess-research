import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'scripts/reasoning'))
import phase_checks as pc
import phase_trainer as pt


def test_replay_agrees_with_the_trainer_and_notices_a_changed_outcome():
    r = np.random.default_rng(0); mask = (r.random((40, 5)) < .5).astype(np.float32); v = np.array([1, -1, 1, -1, 1], np.float32); W0 = r.normal(0, .01, (40, 5)).astype(np.float32) * mask
    trials = [(r.normal(size=(3, 40)).astype(np.float32), np.array([1, -1, 1])) for _ in range(96)]
    (W, picks), = pt.train(W0, mask, v, trials, 1); Z = np.array([z[j] for (z, _), j in zip(trials, picks)]); o = np.array([y[j] for (_, y), j in zip(trials, picks)])
    assert np.abs(pc.replay(W0, mask, v, Z, o) - W).max() < 1e-5
    o[0] *= -1; assert np.abs(pc.replay(W0, mask, v, Z, o) - W).max() > 1e-3


def test_swapping_all_cells_reverses_every_answer_and_only_the_carrier_group_matters():
    r = np.random.default_rng(1); g, b = r.normal(size=(30, 20)), r.normal(size=(30, 20)); types = np.array(['a'] * 5 + ['b'] * 15); w = np.r_[r.normal(size=5), np.zeros(15)]
    out = pc.swap_test(lambda X: X @ w, g, b, types)
    assert out['all cells'] == 1.0 and out['groups']['a']['reversed'] == 1.0 and out['groups']['b']['reversed'] == 0.0


def test_reader_learns_a_linear_answer_and_stays_near_chance_on_noise():
    r = np.random.default_rng(2); X = r.normal(size=(300, 10)); w = r.normal(size=10); g, b = r.normal(size=(200, 10)), r.normal(size=(200, 10)); m = (g - b) @ w > 0; G, B = np.where(m[:, None], g, b), np.where(m[:, None], b, g)
    assert pc.reader(X, np.sign(X @ w), G, B)[0].mean() > .9
    assert abs(pc.reader(X, r.choice([-1., 1.], 300), G, B)[0].mean() - .5) < .35
