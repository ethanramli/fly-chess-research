import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts" / "reasoning"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import equal_count_readout as ec  # noqa: E402
from test_stage_readout import make_trace  # noqa: E402


def run_design(tmp_path, signal):
    rng = np.random.default_rng(3)
    train = make_trace(tmp_path / "train", 120, 2, rng, signal, signal, irrelevant=True)
    test = make_trace(tmp_path / "test", 70, 1, rng, signal, signal, irrelevant=True)
    out = tmp_path / "out.json"
    ec.main(["--train", str(train), "--test", str(test), "--out", str(out), "--resamples", "200"])
    return json.loads(out.read_text(encoding="utf-8"))


def test_signal_reads_beyond_the_count(tmp_path):
    # Fixture boards share one FEN, so every pair has equal opponent counts.
    r = run_design(tmp_path, 1.0)
    assert r["counts"]["test_pairs"] == 70
    assert r["views"]["v2"]["reading"] == "beyond the count"


def test_noise_leaves_the_count_open(tmp_path):
    r = run_design(tmp_path, 0.0)
    assert r["views"]["v2"]["reading"] == "count not ruled out"
