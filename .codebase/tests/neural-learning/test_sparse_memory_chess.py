import contextlib
import importlib.util
import io
import json
import os
import sys
import tempfile
import unittest
from collections import Counter, OrderedDict
from pathlib import Path
from unittest import mock

import numpy as np

REPO = Path(__file__).resolve().parents[3]
SCRIPTS = REPO / ".codebase" / "scripts" / "neural-learning"
sys.path.insert(0, str(SCRIPTS))
import sparse_memory as sm  # noqa: E402

spec = importlib.util.spec_from_file_location("sparse_memory_chess", SCRIPTS / "sparse_memory_chess.py")
smc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(smc)

HAVE_DATA = smc.DATA.is_dir() and sm.FULL.exists()


@unittest.skipUnless(HAVE_DATA, "v8 cache folder or .cache/full.npz is absent")
class ChessRunnerTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.X, cls.boards, cls.cert = smc.load_data()
        cls.fam, cls.walk, cls.counts = smc.make_families(cls.boards)

    def test_families_disjoint_by_game_and_cover_all_boards(self):
        self.assertEqual(set(self.fam), set(self.boards))
        self.assertEqual(len(self.boards), 560)
        by_game = {}
        for b, f in self.fam.items():
            by_game.setdefault(b.split(":")[0], set()).add(f)
        self.assertTrue(all(len(v) == 1 for v in by_game.values()))
        counts = Counter(self.fam.values())
        self.assertGreaterEqual(counts["tune"], 60)
        self.assertGreaterEqual(counts["test"], 400)
        self.assertEqual(sum(counts.values()), 560)

    def test_shuffle_keeps_each_boards_category_counts(self):
        cats = {b: [self.cert.get((b, u), (None,))[0] for _, u in mv]
                for b, mv in self.boards.items()}
        shuffled = smc.shuffled_categories(cats, np.random.default_rng(0))
        for b in cats:
            self.assertEqual(Counter(shuffled[b]), Counter(cats[b]))

    def test_tiny_tune_run_writes_summary(self):
        with tempfile.TemporaryDirectory() as tmp, contextlib.redirect_stdout(io.StringIO()):
            smc.main(["--family", "tune", "--L1", "1", "--L2", "0", "--passes", "1",
                      "--arm", "full", "--seed", "0", "--out", tmp])
            summary = json.loads((Path(tmp) / "summary.json").read_text(encoding="utf8"))
        self.assertEqual(len(summary["acq"]), 1)


class ChessDataEnvTest(unittest.TestCase):
    """Small fixture folder: 'blank' plus 3 rows over 2 boards. Needs no laptop-only files."""
    B1, B2 = "pxRVYzrz:16", "3hHnsBJZ:29"

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        d = Path(self.tmp.name)
        rows = ["blank", f"{self.B1}|e2e4", f"{self.B1}|d2d4", f"{self.B2}|g1f3"]
        (d / "keys.json").write_text(json.dumps({"rows": rows}), encoding="utf8")
        np.arange(4 * smc.KC_N, dtype="<f4").reshape(4, smc.KC_N).tofile(d / "kc-cache.f32")
        lines = [{"header": True}, {"id": self.B1, "uci": "e2e4", "category": "safe"},
                 {"id": self.B1, "uci": "d2d4", "category": "unsafe"},
                 {"id": self.B2, "uci": "g1f3", "category": "quiet"}]
        text = "".join(json.dumps(x) + "\n" for x in lines)
        (d / "certificates.jsonl").write_text(text, encoding="utf8")
        self.folder = d

    def tearDown(self):
        self.tmp.cleanup()

    def load_module(self):
        with mock.patch.dict(os.environ, {"CHESS_DATA": str(self.folder)}):
            spec = importlib.util.spec_from_file_location("sparse_memory_chess_fixture", SCRIPTS / "sparse_memory_chess.py")
            mod = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(mod)
        return mod

    def test_loads_both_boards_from_chess_data(self):
        mod = self.load_module()
        X, boards, cert = mod.load_data()
        self.assertEqual(list(boards), [self.B1, self.B2])
        self.assertEqual(boards[self.B1], [(1, "e2e4"), (2, "d2d4")])
        self.assertEqual(cert[(self.B2, "g1f3")][0], "quiet")

class MakeFamiliesTest(unittest.TestCase):
    def test_test_min_argument_sets_test_family_size(self):
        boards = OrderedDict((f"g{g}:0:{i}", [(0, "e2e4")]) for g in range(300) for i in range(2))
        fam, _, counts = smc.make_families(boards, test_min=500)
        self.assertGreaterEqual(counts["test"], 500)
        self.assertEqual(sum(counts.values()), len(boards))
        self.assertEqual(set(fam.values()), {"tune", "test", "delay"})


if __name__ == "__main__":
    unittest.main()
