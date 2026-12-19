import json
import sys
from argparse import Namespace
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts" / "reasoning"))
import intervene_kc as iv  # noqa: E402
import score_twin_pairs as st  # noqa: E402

CELLS, K, MOVES = 20, 4, ["e2e4", "d2d4", "g1f3"]


def write(path, boards, X):
    path.mkdir()
    (path / "keys.json").write_text(json.dumps({"rows": ["blank"] + [f"{b}|{m}" for b in boards for m in MOVES]}))
    np.vstack([np.zeros((1, CELLS)), X]).astype("<f4").tofile(path / "kc-cache.f32")
    (path / "certificates.jsonl").write_text("\n".join(json.dumps({"id": b, "uci": m, "category": "safe"}) for b in boards for m in MOVES) + "\n")


def test_swap_of_the_differing_cells_reverses_and_sham_does_nothing(tmp_path, monkeypatch):
    monkeypatch.setattr(st, "KC_N", CELLS); monkeypatch.setattr(st, "K", K); monkeypatch.setattr(st, "TUNE_MIN", 1)
    rng = np.random.default_rng(5)
    train = [f"t{g}:{i}" for g in range(4) for i in range(2)]
    write(tmp_path / "train", train, rng.normal(size=(len(train) * 3, CELLS)))
    # Twin boards: identical rows except the move row (e2e4) in cells 0-2.
    G = rng.normal(size=(3, CELLS)); B = G.copy(); B[0, :3] = G[0, :3] + rng.normal(size=3) * 3
    write(tmp_path / "twins", ["gA:0-good", "gA:0-bad"], np.vstack([G, B]))
    (tmp_path / "twins" / "pairs-index.json").write_text(json.dumps([{"pair": 0, "game": "gA", "move": "e2e4", "good": "gA:0-good", "bad": "gA:0-bad"}]))
    (tmp_path / "cells.json").write_text(json.dumps({"cells": [0, 1, 2]}))
    np.savez(tmp_path / "w.npz", W=rng.normal(size=(1, CELLS, 3)), v=np.array([1.0, -0.5, 0.25]))
    a = Namespace(train_data=str(tmp_path / "train"), twins=str(tmp_path / "twins"), weights=str(tmp_path / "w.npz"),
                  cells=str(tmp_path / "cells.json"), snapshot="last", test_n=4, sham_seed=1, resamples=200, seed=1)
    res = iv.run(a)
    r = res["rows"][0]
    assert res["restore_exact"]
    assert abs(r["real_delta"] + 2 * r["base"]) < 1e-9  # the boards trade places
    assert r["sham_delta"] == 0.0
    assert not set(res["sham"]) & {0, 1, 2}


def test_discovery_split_is_fixed_and_disjoint():
    import discover_cells as dc
    games = [f"game{i}" for i in range(200)]
    first = [dc.discovery(g) for g in games]
    assert first == [dc.discovery(g) for g in games]
    assert 60 < sum(first) < 140
