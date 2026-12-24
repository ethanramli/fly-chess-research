import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[2] / 'scripts/reasoning'))
from recount_possible_twins import possible, recount


def test_impossible_piece_counts():
    assert possible('rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1')
    assert not possible('rnbqkbnr/pp2pppp/2p5/8/r3p3/2N2N2/PPPP1PPP/R1BQKB1R w KQkq - 0 4')
    assert possible('4k3/8/8/8/8/8/PPPPPPP1/QQ2K3 w - - 0 1')


def test_recount_averages_games_and_counts_ties_as_wrong():
    rows = [dict(pair=0, game='a', good=2, bad=1), dict(pair=1, game='a', good=1, bad=1), dict(pair=2, game='b', good=0, bad=1)]
    r = recount({'rows': rows}, {0, 1})
    assert (r['pairs'], r['games'], r['pair_accuracy'], r['ties']) == (2, 1, 0.5, 1)
    assert r['all_pair_accuracy'] == 0.25
