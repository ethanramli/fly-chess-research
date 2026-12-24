import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'scripts' / 'reasoning'))
import c1_score_check as c


def test_orders_hold_480_trials_of_each_idea():
    for o in ('1-2', '2-1', 'alternating'):
        b = c.blocks(o); assert len(b) == 960 and b.count(1) == b.count(2) == 480
    assert c.blocks('2-1')[0] == 2 and c.blocks('alternating')[95:97] == [1, 2]


def test_only_real_connections_change_and_feedback_moves_the_chosen_score():
    rng = np.random.default_rng(0); Mk = (rng.random((c.KC, 5)) > .5).astype(np.float32); v = np.array([1, -1, 1, -1, 1], np.float32)
    W = c.start(rng, Mk); Z = rng.standard_normal((1, c.KC), dtype=np.float32); before = c.score(W, v, Z)[0]
    c.trial(W, Mk, v, Z, (1.,), rng)
    assert c.score(W, v, Z)[0] > before and not W[Mk == 0].any()


def test_verdict_branches():
    p1 = lambda x: [dict(strength=s, shares=[x] * 3) for s in c.STRENGTHS for _ in range(3)]
    p2 = lambda full, summed: [dict(strength=s, pairs={'full': [full, 0], 'fixed-sum': [summed, 0]}) for s in c.STRENGTHS]
    assert c.verdicts(p1(.99), p2(50, 40))[:2] == ('can express', 'reachable')
    assert c.verdicts(p1(.5), p2(50, 48))[:2] == ('cannot express', 'out of reach')
    assert c.verdicts(p1(.8), p2(40, 30))[:2] == ('inconclusive', 'out of reach')
