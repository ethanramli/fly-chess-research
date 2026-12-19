import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts" / "reasoning"))
import shrink_measure as sm  # noqa: E402

NAMES = [f"s{s}-x{x}-row" for s in (8, 16, 32) for x in (0.25, 1, 4)] + ["s8-x1-global"]


def grid(tmp_path, twin_scale):
    rng = np.random.default_rng(0)
    for name in NAMES:
        base = rng.normal(size=(40, sm.KC))
        step = twin_scale.get(name, 0.01)
        rows = np.empty((80, sm.KC), np.float32)
        rows[0::2], rows[1::2] = base, base + step * rng.normal(size=base.shape)
        rows.tofile(tmp_path / f"{name}.f32")


def test_identical_settings_point_to_the_wiring(tmp_path):
    grid(tmp_path, {})
    sm.main(["--grid", str(tmp_path), "--out", str(tmp_path / "o.json")])
    r = json.loads((tmp_path / "o.json").read_text())
    assert r["branches"] == ["wiring"]
    assert r["settings"]["s8-x1-row"]["tie_share"] < 1.0


def test_more_steps_that_widen_the_twin_gap_are_named(tmp_path):
    grid(tmp_path, {"s32-x1-row": 0.1})
    sm.main(["--grid", str(tmp_path), "--out", str(tmp_path / "o.json")])
    assert json.loads((tmp_path / "o.json").read_text())["branches"] == ["too few steps"]


def test_a_control_folder_is_measured_without_branches(tmp_path):
    rng = np.random.default_rng(1)
    rows = rng.normal(size=(80, sm.KC)).astype(np.float32)
    rows.tofile(tmp_path / "s8-x1-row.f32")
    sm.main(["--grid", str(tmp_path), "--out", str(tmp_path / "o.json")])
    r = json.loads((tmp_path / "o.json").read_text())
    assert r["branches"] is None and "s8-x1-row" in r["settings"]
