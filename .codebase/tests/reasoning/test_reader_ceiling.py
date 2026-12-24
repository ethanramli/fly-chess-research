import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'scripts' / 'reasoning'))
import reader_ceiling as rc


def data(rule, games=40, per=4, dim=6, seed=0):
    rng, X, pairs = np.random.default_rng(seed), [], []
    for g in range(games):
        for _ in range(per):
            while True:
                a, b = rng.normal(size=(2, dim))
                if rule(a) > rule(b) + 0.5:
                    break
            pairs.append({'game': f'g{g}', 'good': len(X), 'bad': len(X) + 1})
            X += [a, b]
    return np.array(X), pairs


def test_linear_rule_is_read_and_noise_is_not(monkeypatch):
    monkeypatch.setattr(rc, 'SIZES', {'1': 1})
    X, pairs = data(lambda x: x[0])
    assert rc.run(X, pairs)['linear 1']['accuracy'] > 0.9
    noise = np.random.default_rng(1).normal(size=X.shape)
    assert abs(rc.run(noise, pairs)['linear 1']['accuracy'] - 0.5) < 0.15


def test_only_the_nonlinear_reader_reads_a_product(monkeypatch):
    monkeypatch.setattr(rc, 'SIZES', {'1': 1})
    X, pairs = data(lambda x: x[0] * x[1], games=60, dim=3)
    r = rc.run(X, pairs)
    assert r['nonlinear 1']['accuracy'] > 0.8 > 0.65 > r['linear 1']['accuracy']


def test_equal_rows_count_as_wrong_and_folds_keep_games_together(monkeypatch):
    monkeypatch.setattr(rc, 'SIZES', {'1': 1})
    X, pairs = data(lambda x: x[0])
    X[[p['bad'] for p in pairs]] = X[[p['good'] for p in pairs]]
    assert rc.run(X, pairs)['linear 1']['accuracy'] == 0
    games = np.array(['a', 'a', 'b', 'c', 'c', 'd'])
    f = rc.folds_by_game(games, 2, np.random.default_rng(0))
    assert f[0] == f[1] and f[3] == f[4]
