"""centre_boards.py on a tiny made-up folder."""
import json, sys, tempfile, unittest
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'scripts' / 'reasoning'))
import centre_boards as cb


class CentreBoards(unittest.TestCase):
    def test_centres_each_board_and_keeps_differences(self):
        with tempfile.TemporaryDirectory() as t:
            src = Path(t) / 'a'; src.mkdir(); X = np.random.default_rng(1).normal(size=(6, cb.KC_N)).astype('<f4')
            (src / 'keys.json').write_text(json.dumps({'rows': ['blank', 'x|a', 'x|b', 'x|c', 'y|a', 'y|b']})); X.tofile(src / 'kc-cache.f32')
            (src / 'boards.jsonl').write_text('{}\n')
            cb.main([str(src), str(Path(t) / 'b')]); _, Y = cb.rows_of(Path(t) / 'b'); Y = np.array(Y)
            np.testing.assert_allclose(Y[1:4].mean(0), 0, atol=1e-6); np.testing.assert_allclose(Y[4:].mean(0), 0, atol=1e-6)
            np.testing.assert_allclose(Y[1] - Y[2], X[1] - X[2], atol=1e-5); self.assertTrue((Path(t) / 'b' / 'boards.jsonl').exists())
            cb.main([str(src), str(Path(t) / 'c'), '--noise', '0.01', '--no-centre']); _, Z = cb.rows_of(Path(t) / 'c'); d = np.array(Z)[1:] - X[1:]; del Z  # Windows cannot delete a file that is still mapped
            self.assertAlmostEqual(float((d.std() / X[1:].std())), 0.01, delta=0.002)


if __name__ == '__main__': unittest.main()
