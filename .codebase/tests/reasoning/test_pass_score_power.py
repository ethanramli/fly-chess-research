import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'scripts' / 'reasoning'))
import pass_score_power as pp


def test_answers_have_the_asked_accuracy_and_share_difficulty():
    A = pp.answers(np.array([.8, .5]), .5, np.random.default_rng(0), 4000)
    assert np.allclose(A.mean((0, 2)), [.8, .5], atol=.01)
    assert np.corrcoef(A[:, 0].ravel(), A[:, 1].ravel())[0, 1] > .15


def test_a_perfect_fly_passes_and_an_equal_fly_does_not():
    T = pp.margin_table()
    assert not T[6, 6] and T[20, 0]
    assert pp.chance('C1', .999, .5, 0., T, 500) > .95
    assert pp.chance('C1', .7, .7, 0., T, 500) < .01
