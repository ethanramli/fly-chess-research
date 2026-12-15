"""Tests for capacity_queue.py. Dry run only: nothing is started or killed."""
import json
import os
import shutil
import tempfile
import unittest

import capacity_queue as cq


def make_out(d, name, lost, t1=0, t2over=0):
    text = ("TEST1 seed 4 : drop mean +0.000 max +0.001 >0.10: %d\n"
            "END seed 4: right after mean 0.990 min 0.946 <0.90: 0; end mean 0.953 min 0.860 "
            "<0.90: %d; test2 drop mean +0.034 max +0.060 >0.15: %d; untaught mean 0.483\n"
            % (t1, lost, t2over))
    with open(os.path.join(d, name + ".out"), "w", encoding="utf-8") as f:
        f.write(text)


class Base(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()
        self.saved = {k: os.environ.get(k) for k in ("QWD", "QNOTE", "QDRY")}
        os.environ["QWD"] = self.d
        os.environ["QNOTE"] = os.path.join(self.d, "now.md")
        os.environ["QDRY"] = "1"

    def tearDown(self):
        for k, v in self.saved.items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v
        shutil.rmtree(self.d, ignore_errors=True)

    def log_text(self):
        p = os.path.join(self.d, cq.LOG_NAME)
        return open(p, encoding="utf-8").read() if os.path.exists(p) else ""

    def starts(self):
        return [line for line in self.log_text().splitlines() if "WOULD START" in line]

    def write_probe(self, pts):
        with open(os.path.join(self.d, "probe-gen500-s1.out"), "w", encoding="utf-8") as f:
            for epoch, train in pts:
                f.write(f"epoch {epoch}: train {train} test mean 0.844 min 0.559\n")

    def write_probe_manifest(self, pid):
        with open(os.path.join(self.d, "manifest-probe-gen500-s1.json"), "w", encoding="utf-8") as f:
            json.dump({"name": "probe-gen500-s1", "status": "running", "pid": pid}, f)


class ParseTest(Base):
    def test_fields(self):
        make_out(self.d, "b94-gate-ni100-s4", lost=7, t1=0, t2over=0)
        r = cq.parse("b94-gate-ni100-s4")
        self.assertEqual(r["lost"], 7)
        self.assertAlmostEqual(r["t2max"], 0.06)
        self.assertEqual(r["t2over"], 0)
        self.assertEqual(r["t1over"], 0)
        self.assertTrue(cq.ok(r))

    def test_test1_failure_is_not_ok(self):
        make_out(self.d, "x", lost=1, t1=1)
        r = cq.parse("x")
        self.assertEqual(r["t1over"], 1)
        self.assertFalse(cq.ok(r))

    def test_missing_end_and_file(self):
        with open(os.path.join(self.d, "partial.out"), "w", encoding="utf-8") as f:
            f.write("TEST1 seed 4 : drop mean +0.000 max +0.001 >0.10: 0\n")
        self.assertIsNone(cq.parse("partial"))
        self.assertIsNone(cq.parse("nope"))


class CycleTest(Base):
    def test_a_only_lobe_seed1_without_outputs(self):
        cq.cycle()
        self.assertEqual([n for n in self.starts() if "b96-lobe-ni100-s1" not in n], [])
        with open(os.environ["QNOTE"], encoding="utf-8") as f:
            note = f.read()
        self.assertIn("<!-- queue -->", note)
        self.assertIn("<!-- /queue -->", note)

    def test_b_stack_settings_from_gate_and_lobe(self):
        make_out(self.d, "b94-gate-ni100-s4", lost=5)
        make_out(self.d, "b94-gate-ni100-s1", lost=2)
        make_out(self.d, "b96-lobe-ni100-s4", lost=9)
        make_out(self.d, "b96-lobe-ni100-s1", lost=3)
        cq.cycle()
        lines = [x for x in self.starts() if "WOULD START b97-stack-ni100-s4 " in x]
        self.assertEqual(len(lines), 1)
        self.assertIn('"ONLINE": "2"', lines[0])
        self.assertIn('"LOBE": "0"', lines[0])
        self.assertIn('"K": "512"', lines[0])

    def test_b2_gate_decided_by_one_failing_seed(self):
        make_out(self.d, "b94-gate-ni100-s1", lost=4)
        make_out(self.d, "b96-lobe-ni100-s4", lost=7)
        make_out(self.d, "b96-lobe-ni100-s1", lost=3)
        cq.cycle()
        lines = [x for x in self.starts() if "WOULD START b97-stack-ni100-s4 " in x]
        self.assertEqual(len(lines), 1)
        self.assertIn('"ONLINE": "1"', lines[0])
        self.assertIn('"LOBE": "1"', lines[0])

    def test_c_stack_best_starts_ni75(self):
        make_out(self.d, "b94-gate-ni100-s4", lost=5)
        make_out(self.d, "b94-gate-ni100-s1", lost=2)
        make_out(self.d, "b96-lobe-ni100-s4", lost=9)
        make_out(self.d, "b96-lobe-ni100-s1", lost=3)
        make_out(self.d, "b97-stack-ni100-s4", lost=1)
        make_out(self.d, "b97-stack-ni100-s1", lost=0)
        cq.cycle()
        log = self.log_text()
        self.assertIn("DECIDE best stack", log)
        self.assertIn("WOULD START b98-stack-ni75-s4 ", log)
        self.assertIn("WOULD START b98-stack-ni75-s1 ", log)
        self.assertFalse(any("ni100" in x and "b98" in x for x in self.starts()))

    def _ni75_finals(self, lost_s53):
        make_out(self.d, "b94-gate-ni100-s4", lost=5)
        make_out(self.d, "b94-gate-ni100-s1", lost=2)
        make_out(self.d, "b96-lobe-ni100-s4", lost=9)
        make_out(self.d, "b96-lobe-ni100-s1", lost=3)
        make_out(self.d, "b97-stack-ni100-s4", lost=1)
        make_out(self.d, "b97-stack-ni100-s1", lost=0)
        make_out(self.d, "b98-stack-ni75-s4", lost=0)
        make_out(self.d, "b98-stack-ni75-s1", lost=0)
        for s in (51, 52, 53, 54, 55):
            make_out(self.d, f"b98-final-stack-ni75-s{s}", lost=lost_s53 if s == 53 else 0)
        cq.cycle()
        return self.log_text()

    def test_d_clean_ni75_finals_start_ni87(self):
        log = self._ni75_finals(lost_s53=0)
        self.assertIn("DECIDE ni87 for stack", log)
        self.assertIn("WOULD START b98-stack-ni87-s4 ", log)
        self.assertIn("WOULD START b98-stack-ni87-s1 ", log)

    def test_d2_clean_ni87_starts_ni87_finals(self):
        make_out(self.d, "b98-stack-ni87-s4", lost=0)
        make_out(self.d, "b98-stack-ni87-s1", lost=0)
        log = self._ni75_finals(lost_s53=0)
        self.assertIn("DECIDE finals ni87 for stack", log)
        self.assertIn("WOULD START b98-final-stack-ni87-s51 ", log)
        self.assertIn("WOULD START b98-final-stack-ni87-s52 ", log)
        self.assertNotIn("QUEUE DONE", log)

    def test_d3_lost_ni87_stops(self):
        make_out(self.d, "b98-stack-ni87-s4", lost=1)
        make_out(self.d, "b98-stack-ni87-s1", lost=0)
        log = self._ni75_finals(lost_s53=0)
        self.assertIn("DECIDE stop: ni87", log)
        self.assertNotIn("b98-final-stack-ni87", log)

    def test_e_failed_ni75_final_stops(self):
        log = self._ni75_finals(lost_s53=1)
        self.assertIn("DECIDE stop", log)
        self.assertNotIn("ni87", log)


class ProbeTest(Base):
    def test_flat_train_values_stop_probe(self):
        self.write_probe([(10, 0.842), (15, 0.860), (20, 0.861), (25, 0.862)])
        self.write_probe_manifest(4242)
        self.assertTrue(cq.probe_step())
        self.assertIn("WOULD KILL 4242", self.log_text())

    def test_rising_train_values_do_not_stop_probe(self):
        self.write_probe([(10, 0.80), (15, 0.84), (20, 0.86)])
        self.write_probe_manifest(4242)
        self.assertFalse(cq.probe_step())
        self.assertNotIn("WOULD KILL", self.log_text())


if __name__ == "__main__":
    unittest.main()
