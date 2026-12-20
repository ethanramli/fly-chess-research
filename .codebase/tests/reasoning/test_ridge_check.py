import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts" / "reasoning"))
import ridge_check as rc  # noqa: E402


def test_taught_moves_pool_events_per_row():
    ev = {"row": np.array([5, 5, 7, 5]), "o_used": np.array([1, -1, 1, 1]), "skipped": np.array([0, 0, 0, 1])}
    used, y, n = rc.taught_moves(ev)
    assert used.tolist() == [5, 7] and y.tolist() == [0.5, 1.0] and n.tolist() == [2.0, 1.0]


def test_fit_recovers_the_signal_feature():
    rng = np.random.default_rng(0)
    X = rng.normal(size=(400, 6)); y = (X[:, 2] > 0).astype(float)
    models, mu, sd = rc.fit(X, y, np.ones(400), [1.0, 1e6])
    w, _ = models[1.0]
    assert np.argmax(np.abs(w)) == 2
    assert np.abs(models[1e6][0]).max() < np.abs(w).max()  # a strong penalty shrinks the weights


def test_chunking_does_not_change_the_fit():
    rng = np.random.default_rng(2)
    X = rng.normal(size=(50, 4)); y = rng.random(50); wt = rng.integers(1, 4, 50).astype(float)
    rows = np.arange(10, 40)
    a, mu_a, _ = rc.fit(X, y[rows], wt[rows], [3.0], rows=rows, chunk=7)
    b, mu_b, _ = rc.fit(X[rows], y[rows], wt[rows], [3.0], chunk=1000)
    assert np.allclose(a[3.0][0], b[3.0][0]) and np.allclose(mu_a, mu_b)
