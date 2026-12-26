import importlib.util
import tempfile
import unittest
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parents[3]
RUNNER = REPO / ".codebase" / "scripts" / "neural-learning" / "sparse_memory.py"
spec = importlib.util.spec_from_file_location("sparse_memory", RUNNER)
sm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sm)


class LocalUpdateTest(unittest.TestCase):
    def test_only_active_rows_and_true_columns_change(self):
        U = np.zeros((3, 2))
        active = np.array([1.0, 0.0, 1.0])
        D = np.array([1.0, -1.0])
        E = np.array([[True, False], [True, True], [False, False]])
        sm.local_update(U, active, D, 0.5, E)
        expected = np.zeros((3, 2))
        expected[0, 0] = 0.5
        expected[0, 1] = 0.0  # column not in E
        expected[2, :] = 0.0  # E false everywhere on row 2
        np.testing.assert_allclose(U, expected)

    def test_inactive_row_unchanged_even_with_dopamine(self):
        U = np.zeros((2, 2))
        E = np.ones((2, 2), bool)
        sm.local_update(U, np.array([0.0, 1.0]), np.array([1.0, 1.0]), 0.1, E)
        np.testing.assert_array_equal(U[0], np.zeros(2))
        self.assertTrue(np.all(U[1] != 0))

    def test_clip_to_bounds(self):
        U = np.zeros((1, 1))
        E = np.ones((1, 1), bool)
        for _ in range(5):
            sm.local_update(U, np.ones(1), np.array([10.0]), 0.5, E)
        self.assertEqual(U[0, 0], sm.CLIP)


@unittest.skipUnless(sm.FULL.exists() and sm.ANN.exists(),
                     "needs .cache/full.npz and the annotations tsv (laptop-only files)")
class TinyRunTest(unittest.TestCase):
    def test_tiny_end_to_end(self):
        with tempfile.TemporaryDirectory() as d:
            s = sm.run_arm(0, "full", d, L1=2, L2=1, delay=10, pairs=3, passes=1)
            self.assertIn("acq", s)
            self.assertEqual(len(s["acq"]), 3)
            out = Path(d)
            self.assertTrue((out / "summary.json").exists())
            self.assertTrue((out / "records.jsonl").exists())
            self.assertIn('"status": "done"', (out / "manifest.json").read_text(encoding="utf8"))


if __name__ == "__main__":
    unittest.main()
