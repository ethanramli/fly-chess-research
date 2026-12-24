import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'scripts/reasoning'))
import phase_trainer as pt


def test_schedules_follow_the_protocol_orders():
    two, three = ['a', 'b'], ['a', 'b', 'c']
    firsts = lambda s: [x for i, x in enumerate(s) if i == 0 or s[i - 1] != x]
    assert firsts(pt.schedule(two, 0, 480)) == ['a', 'b'] and firsts(pt.schedule(two, 1, 480)) == ['b', 'a']
    assert firsts(pt.schedule(three, 1, 480)) == ['c', 'a', 'b']
    alt = pt.schedule(two, 2, 480)
    assert firsts(alt) == ['a', 'b'] * 5 and alt.count('a') == alt.count('b') == 480


def test_practice_boards_always_hold_a_good_and_a_bad_move():
    t = pt.board_trials([[(1, True), (2, False)], [(3, True), (4, True)], [(5, False), (6, True)]], 5, np.random.default_rng(0))
    assert len(t) == 5 and all(set(o) == {1, -1} for _, o in t) and not any(3 in r for r, _ in t)


def test_snapshot_takes_the_earliest_best_and_bars_a_big_drop():
    assert pt.snapshot([[10], [20], [20]]) == 1
    assert pt.snapshot([[20, 10], [17, 30], [17, 28]]) == 2  # checkpoint 1 lost 15% of the first set
    assert pt.snapshot([[30], [20]]) == 0


def test_a_tie_is_wrong():
    assert pt.right(np.array([1., 1., 2., 1.]), np.array([[0, 1], [2, 3], [3, 2]])).tolist() == [False, True, False]


def test_training_learns_a_simple_fact_and_plasticity_off_changes_nothing():
    r = np.random.default_rng(1); Mk = (r.random((60, 8)) < .5).astype(np.float32); v = np.array([1, -1] * 4, np.float32); W = r.normal(0, .01, Mk.shape).astype(np.float32) * Mk
    fact = r.normal(size=60)
    trials = []
    for _ in range(480):
        o = r.permutation([1, -1]); trials.append(((r.normal(size=(2, 60)) + np.outer(o, fact)).astype(np.float32), o))
    steps = list(pt.train(W, Mk, v, trials, 3)); final = steps[-1][0]
    assert len(steps) == 5 and len(steps[-1][1]) == 480 and np.all(final[Mk == 0] == 0)
    X = r.normal(size=(200, 60)); up, down = (np.tanh((X + k * fact) @ final) @ v for k in (1, -1))
    assert np.mean(up > down) > .95
    assert np.array_equal(list(pt.train(W, Mk, v, trials, 3, plastic=False))[-1][0], W)


def test_logistic_keeps_a_last_short_block():
    X = np.ones((100, 2)); assert len(list(pt.logistic(X, np.ones(100), .01, range(100)))) == 2


def test_recall_returns_the_answer_of_the_nearest_cue():
    assert pt.recall(np.array([[1., 0], [0, 1.]]), np.array([1, -1]), np.array([[3., 1], [1, 5]])).tolist() == [1, -1]
    rows, o = pt.last_by_row(np.array([4, 5, 4]), np.array([1, 1, -1])); assert dict(zip(rows, o)) == {4: -1, 5: 1}
