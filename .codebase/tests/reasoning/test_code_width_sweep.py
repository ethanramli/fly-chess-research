import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts" / "reasoning"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import code_width_sweep as cw  # noqa: E402
from test_stage_readout import make_trace  # noqa: E402


def test_top_k_forms():
    Z = np.array([[3.0, -1.0, 2.0, 0.5]])
    assert cw.top_k(Z, 2, "graded").tolist() == [[3.0, 0.0, 2.0, 0.0]]
    assert cw.top_k(Z, 2, "onoff").tolist() == [[1.0, 0.0, 1.0, 0.0]]


def test_sweep_runs_and_picks_a_code_for_a_strong_signal(tmp_path):
    rng = np.random.default_rng(5)
    train = make_trace(tmp_path / "train", 120, 2, rng, 1.0, 3.0, irrelevant=True)
    test = make_trace(tmp_path / "test", 70, 1, rng, 1.0, 3.0, irrelevant=True)
    out = tmp_path / "out.json"
    cw.main(["--train", str(train), "--test", str(test), "--out", str(out), "--resamples", "200"])
    r = json.loads(out.read_text(encoding="utf-8"))
    assert set(r["views"]["gaze"]) == {"kc"} | {f"{f}-{k}" for f in ("graded", "onoff") for k in cw.WIDTHS}
    assert r["views"]["gaze"]["kc"]["all"]["point"] > 0.9
    assert r["counts"]["equal_pairs"] == 70
