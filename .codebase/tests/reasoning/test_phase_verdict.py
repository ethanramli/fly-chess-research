import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'scripts' / 'reasoning'))
import phase_verdict as pv

RULES = ('overall', 'groups', 'margins', 'retention', 'inputs')
def run(*failed): return {'rules': {k: k not in failed for k in RULES}, 'pass': not failed}


def test_three_runs():
    assert pv.verdict([run()] * 3) == 'meets the cutoffs'
    assert pv.verdict([run('margins'), run('margins', 'overall'), run('margins')]) == 'does not meet them'
    assert pv.verdict([run('margins'), run('overall'), run()]) == 'inconclusive'
    assert pv.verdict([run()] * 2) == 'unfinished'


def test_a_pass_needs_a_replay_that_agrees():
    for n in (3, 5):
        assert pv.verdict([run()] * n, 'differs') == 'inconclusive'
        assert pv.verdict([run()] * n, 'not run for every seed') == 'waiting for the replay'
    assert pv.verdict([run('margins')] * 3, 'differs') == 'does not meet them'


def test_a_driving_group_beats_random_groups_of_its_size():
    assert pv.drives({'reversed': .8, 'random_max': .3})
    assert not pv.drives({'reversed': .8, 'random_max': .9})
    assert not pv.drives({'reversed': .4, 'random_max': .1})
    assert not pv.drives({'reversed': None, 'random_max': .1})


def test_five_runs_go_by_majority():
    assert pv.verdict([run()] * 3 + [run('margins')] * 2) == 'meets the cutoffs'
    assert pv.verdict([run()] * 2 + [run('margins')] * 3) == 'does not meet them'


def test_lead_and_its_range():
    games = [f'g{i}' for i in range(60)]
    assert pv.lead([1] * 60, [0] * 60, games) == [60, 60, 60]
    m, lo, hi = pv.lead([1] * 30 + [0] * 30, [0] * 20 + [1] * 20 + [0] * 20, games)
    assert m == 10 and lo < 10 < hi
    assert pv.lead([1] * 30 + [0] * 30, [0] * 60, ['a'] * 60) == [30, 30, 30]


def test_learned_reads_the_snapshot():
    s = {'arms': {'full': {'checkpoint': 192, 'dev': [{'dev-idea-1': 48}, {'dev-idea-1': 24}, {'dev-idea-1': 0}]}}}
    assert pv.learned(s) == {'idea-1': 0.5}
