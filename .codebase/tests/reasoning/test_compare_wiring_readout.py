import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts" / "reasoning"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import compare_wiring_readout as cw  # noqa: E402
from test_stage_readout import make_trace  # noqa: E402


def test_a_stronger_control_signal_reads_better(tmp_path):
    rows = {}
    for name, sig in (("real", 0.0), ("control", 1.0)):
        rng = np.random.default_rng(4)  # same base boards for both wirings
        rows[name] = (make_trace(tmp_path / f"{name}-train", 120, 2, rng, sig, sig, irrelevant=True),
                      make_trace(tmp_path / f"{name}-test", 70, 1, rng, sig, sig, irrelevant=True))
    out = tmp_path / "o.json"
    cw.main(["--real-train", str(rows["real"][0]), "--real-test", str(rows["real"][1]),
             "--control-train", str(rows["control"][0]), "--control-test", str(rows["control"][1]),
             "--out", str(out), "--resamples", "200"])
    r = json.loads(out.read_text())["results"]
    assert r["gaze.kc.all"]["reading"] == "control better"
