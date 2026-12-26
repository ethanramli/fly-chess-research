import importlib.util
import json
import math
import sys
import tempfile
import unittest
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parents[3]
SCRIPTS = REPO / ".codebase" / "scripts" / "neural-learning"
SIM = REPO / "runs" / "sparse-consolidating-memory-2026-11-28" / "v17" / "sim.py"
SETTINGS = REPO / "runs" / "sparse-consolidating-memory-2026-11-28" / "v17" / "v17e15.json"
sys.path.insert(0, str(SCRIPTS))

import sparse_memory_v17 as v17  # noqa: E402
from sparse_memory import FULL  # noqa: E402


def _state(nk=3, nt=2):
    U = np.zeros((nk, nt))
    NU = np.zeros(nk)
    Mi = np.ones(nk)
    E = np.ones((nk, nt), bool)
    return U, NU, Mi, E


class LocalTeachTest(unittest.TestCase):
    def setUp(self):
        self.p = v17.PARAMS
        self.VAL = np.array([1.0, -1.0])

    def _teach(self, U, NU, Mi, E, active, outcome=1.0, sc=0.0, VAL=None, arm="full"):
        v17.teach(U, NU, Mi, E, active, outcome, sc,
                  self.VAL if VAL is None else VAL, self.p, arm)

    def test_only_active_rows_change(self):
        U, NU, Mi, E = _state()
        active = np.array([1.0, 0.0, 1.0])
        self._teach(U, NU, Mi, E, active)
        self.assertTrue(np.all(U[1] == 0))
        self.assertTrue(np.all(NU[1] == 0))
        self.assertTrue(np.all(U[0] != 0))
        self.assertTrue(np.all(U[2] != 0))

    def test_other_rows_state_does_not_change_a_synapse(self):
        U, NU, Mi, E = _state()
        active = np.array([1.0, 0.0, 0.0])
        U2, NU2, Mi2, E2 = U.copy(), NU.copy(), Mi.copy(), E.copy()
        NU2[1:] = 5.0
        Mi2[1:] = 7.0
        U2[1:] = 0.3
        self._teach(U, NU, Mi, E, active, outcome=-1.0)
        self._teach(U2, NU2, Mi2, E2, active, outcome=-1.0)
        np.testing.assert_allclose(U2[0], U[0])

    def test_own_use_count_changes_the_synapse(self):
        U, NU, Mi, E = _state()
        NU[0] = 3.0
        active = np.array([1.0, 0.0, 0.0])
        self._teach(U, NU, Mi, E, active)
        U_b, NU_b, Mi_b, E_b = _state()
        self._teach(U_b, NU_b, Mi_b, E_b, active)
        self.assertFalse(np.allclose(U[0], U_b[0]))

    def test_own_Mi_scales_the_synapse(self):
        U, NU, Mi, E = _state()
        Mi[0] = 4.0
        active = np.array([1.0, 0.0, 0.0])
        self._teach(U, NU, Mi, E, active)
        U_b, NU_b, Mi_b, E_b = _state()
        self._teach(U_b, NU_b, Mi_b, E_b, active)
        np.testing.assert_allclose(U[0], U_b[0] / 4.0)

    def test_dopamine_enters_only_through_its_compartment(self):
        U, NU, Mi, E = _state()
        active = np.array([1.0, 0.0, 0.0])
        self._teach(U, NU, Mi, E, active, VAL=np.array([1.0, 1.0]))
        U_b, NU_b, Mi_b, E_b = _state()
        self._teach(U_b, NU_b, Mi_b, E_b, active, VAL=np.array([1.0, -1.0]))
        np.testing.assert_allclose(U[:, 0], U_b[:, 0])
        self.assertFalse(np.allclose(U[0, 1], U_b[0, 1]))

    def test_no_synapse_no_change(self):
        U, NU, Mi, E = _state()
        E[0, :] = False
        active = np.array([1.0, 0.0, 0.0])
        self._teach(U, NU, Mi, E, active)
        self.assertTrue(np.all(U[0] == 0))

    def test_off_arm_changes_nothing(self):
        U, NU, Mi, E = _state()
        self._teach(U, NU, Mi, E, np.array([1.0, 1.0, 1.0]), arm="off")
        self.assertTrue(np.all(U == 0))
        self.assertTrue(np.all(NU == 0))

    def test_er_uses_then_increments_use_count(self):
        NU = np.zeros(2)
        Mi = np.array([1.0, 2.0])
        a = np.array([1.0, 1.0])
        r1 = v17.er(a, NU, Mi, 8)
        np.testing.assert_allclose(r1, a / Mi)
        np.testing.assert_allclose(NU, a)
        r2 = v17.er(a, NU, Mi, 8)
        np.testing.assert_allclose(r2, a / (1 + a / 8) / Mi)

    def test_er_without_n0_skips_use_count(self):
        NU = np.zeros(2)
        v17.er(np.array([1.0, 0.0]), NU, 1.0, 0)
        self.assertTrue(np.all(NU == 0))


class TinyScheduleSmokeTest(unittest.TestCase):
    KEYS = ("acq_min", "acq_mean", "t1_maxdrop", "t1_mean", "delay_mean",
            "t2_maxdrop", "t2_mean", "final_mean", "faded_min", "faded_late_min",
            "faded_maxdrop", "faded_mean_drop", "sat", "u0mean", "touched")

    def test_each_arm_runs_and_returns_finite_metrics(self):
        if not Path(FULL).exists():
            self.skipTest(f"{FULL} is absent")
        for arm in v17.ARMS:
            with self.subTest(arm=arm), tempfile.TemporaryDirectory() as tmp:
                s = v17.run_arm(0, arm, tmp, L1=2, L2=2, delay=200, pairs=5, passes=2)
                for k in self.KEYS:
                    self.assertTrue(math.isfinite(s[k]), f"{arm} {k}")
                self.assertEqual(len(s["acq"]), 4)
                self.assertEqual(len(s["faded"]), 4)
                self.assertTrue((Path(tmp) / "records.jsonl").exists())
                self.assertEqual(
                    json.loads((Path(tmp) / "manifest.json").read_text())["status"],
                    "done")


def _load_reference():
    """Import the frozen sim.py. It reads data from an absolute scratchpad path."""
    spec = importlib.util.spec_from_file_location("v17_reference_sim", SIM)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class ParityWithReferenceTest(unittest.TestCase):
    SCHEDULE = dict(L1=2, L2=2, delay=500, pairs=5, passes=2)
    REQUIRED = ("acq_min", "acq_mean", "final_mean", "faded_min", "faded_maxdrop")

    @classmethod
    def setUpClass(cls):
        if not (SIM.exists() and SETTINGS.exists() and Path(FULL).exists()):
            raise unittest.SkipTest("v17 reference files or repo data absent")
        try:
            cls.ref = _load_reference()
        except (FileNotFoundError, OSError) as e:
            raise unittest.SkipTest(f"sim.py data not available: {e}")
        cls.p = json.loads(SETTINGS.read_text(encoding="utf8"))

    def _compare(self, ref_summary, port_summary, arm):
        for k in self.REQUIRED:
            self.assertIn(k, ref_summary, f"{arm}: sim.py lacks {k}")
            self.assertIn(k, port_summary, f"{arm}: port lacks {k}")
        shared = [k for k in ref_summary if k in port_summary and np.isscalar(ref_summary[k])]
        for k in shared:
            self.assertLessEqual(abs(float(ref_summary[k]) - float(port_summary[k])), 1e-9,
                                 f"{arm} {k}: sim.py {ref_summary[k]} port {port_summary[k]}")

    def _port(self, arm):
        with tempfile.TemporaryDirectory() as tmp:
            return v17.run_arm(0, arm, tmp, **self.SCHEDULE)

    def test_full_matches_reference(self):
        ref = self.ref.run(self.p, seed=0, arm="full", **self.SCHEDULE)
        self._compare(ref, self._port("full"), "full")

    def test_swap_matches_reference(self):
        ref = self.ref.run(self.p, seed=0, arm="swap", **self.SCHEDULE)
        self._compare(ref, self._port("swap"), "swap")

    def test_single_matches_reference_with_n0_zero(self):
        ref = self.ref.run(dict(self.p, n0=0), seed=0, arm="full", **self.SCHEDULE)
        self._compare(ref, self._port("single"), "single")


class ArmOverrideTest(unittest.TestCase):
    def test_single_and_plain_override_params(self):
        seen = {}
        original = v17.teach

        def spy_teach(U, NU, Mi, E, a, outcome, sc, VAL, p, arm):
            seen.setdefault(arm, (p["n0"], p["mnorm"]))
            return original(U, NU, Mi, E, a, outcome, sc, VAL, p, arm)

        v17.teach = spy_teach
        try:
            mats = {"types": np.array(["MBON01", "MBON22"]),
                    "KM": np.array([[1.0, 1.0], [1.0, 0.0]], np.float32),
                    "VAL": np.array([1.0, -1.0]),
                    "PK": np.random.default_rng(1).random((40, 2)).astype(np.float32)}
            for arm in ("single", "plain"):
                v17.simulate(mats, 0, arm, 1, 1, 0, 2, 1, lambda d: None)
        finally:
            v17.teach = original
        self.assertEqual(seen["single"], (0, 1))
        self.assertEqual(seen["plain"], (0, 0))


if __name__ == "__main__":
    unittest.main()
