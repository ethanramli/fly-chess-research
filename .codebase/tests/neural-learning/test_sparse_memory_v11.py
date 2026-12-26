import math
import sys
import tempfile
import unittest
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parents[3]
SCRIPTS = REPO / ".codebase" / "scripts" / "neural-learning"
sys.path.insert(0, str(SCRIPTS))

import sparse_memory_v11 as v11  # noqa: E402
from sparse_memory import FULL  # noqa: E402


def _state(nk=3, nt=2):
    U = np.zeros((nk, nt))
    F = np.zeros((nk, nt))
    NS = np.zeros((nk, nt))
    E = np.ones((nk, nt), bool)
    return U, F, NS, E


class LocalAvgUpdateTest(unittest.TestCase):
    def setUp(self):
        self.p = v11.PARAMS
        self.VAL = np.array([1.0, -1.0])

    def test_only_active_rows_change(self):
        U, F, NS, E = _state()
        active = np.array([1.0, 0.0, 1.0])
        v11.avg_update(U, F, NS, E, active, 1.0, self.VAL, self.p, 0.5)
        self.assertTrue(np.all(U[1] == 0))
        self.assertTrue(np.all(F[1] == 0))
        self.assertTrue(np.all(NS[1] == 0))
        self.assertTrue(np.all(U[0] != 0))
        self.assertTrue(np.all(U[2] != 0))

    def test_other_rows_state_does_not_change_a_synapse(self):
        U, F, NS, E = _state()
        active = np.array([1.0, 0.0, 0.0])
        U2, F2, NS2, E2 = U.copy(), F.copy(), NS.copy(), E.copy()
        U2[1:] = 0.7
        F2[1:] = 0.9
        NS2[1:] = 5.0
        v11.avg_update(U, F, NS, E, active, -1.0, self.VAL, self.p, 0.5)
        v11.avg_update(U2, F2, NS2, E2, active, -1.0, self.VAL, self.p, 0.5)
        np.testing.assert_allclose(U2[0], U[0])

    def test_own_state_changes_the_synapse(self):
        U, F, NS, E = _state()
        NS[0] = 3.0
        active = np.array([1.0, 0.0, 0.0])
        v11.avg_update(U, F, NS, E, active, 1.0, self.VAL, self.p, 0.5)
        U_b, F_b, NS_b, E_b = _state()
        NS_b[0] = 0.0
        v11.avg_update(U_b, F_b, NS_b, E_b, active, 1.0, self.VAL, self.p, 0.5)
        self.assertFalse(np.allclose(U[0], U_b[0]))

    def test_dopamine_enters_only_through_its_compartment(self):
        U, F, NS, E = _state()
        active = np.array([1.0, 0.0, 0.0])
        v11.avg_update(U, F, NS, E, active, 1.0, np.array([1.0, 1.0]), self.p, 0.5)
        U_b, F_b, NS_b, E_b = _state()
        v11.avg_update(U_b, F_b, NS_b, E_b, active, 1.0, np.array([1.0, -1.0]), self.p, 0.5)
        np.testing.assert_allclose(U[:, 0], U_b[:, 0])
        self.assertFalse(np.allclose(U[0, 1], U_b[0, 1]))

    def test_no_synapse_no_change(self):
        U, F, NS, E = _state()
        E[0, :] = False
        active = np.array([1.0, 0.0, 0.0])
        gated = v11.avg_update(U, F, NS, E, active, 1.0, self.VAL, self.p, 0.5)
        self.assertTrue(np.all(U[0] == 0))
        self.assertFalse(gated)


class TinyScheduleSmokeTest(unittest.TestCase):
    KEYS = ("acq_min", "acq_mean", "t1_maxdrop", "t1_mean", "delay_mean",
            "t2_maxdrop", "t2_mean", "final_mean", "cons_r", "cons_p",
            "n_r", "n_p", "sat", "u0mean", "touched")

    def test_each_arm_runs_and_returns_finite_metrics(self):
        if not Path(FULL).exists():
            self.skipTest(f"{FULL} is absent")
        for arm in v11.ARMS:
            with self.subTest(arm=arm), tempfile.TemporaryDirectory() as tmp:
                s = v11.run_arm(0, arm, tmp, L1=2, L2=1, delay=200, pairs=5, passes=2)
                for k in self.KEYS:
                    self.assertTrue(math.isfinite(s[k]), f"{arm} {k}")
                self.assertEqual(len(s["acq"]), 3)
                self.assertTrue((Path(tmp) / "records.jsonl").exists())
                self.assertEqual(
                    __import__("json").loads((Path(tmp) / "manifest.json").read_text())["status"],
                    "done")


if __name__ == "__main__":
    unittest.main()
