import json
import os
import re
import sys
from pathlib import Path

import numpy as np

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")

SCRIPTS = Path(__file__).resolve().parents[2] / "scripts" / "neural-learning"
sys.path.insert(0, str(SCRIPTS))

import brain_viewer as bv  # noqa: E402


def make_snapshot(path):
    rng = np.random.default_rng(0)
    n_kc, n_out, K = 16, 3, 4
    W = rng.normal(0, 0.5, size=(3, n_kc, n_out)).astype(np.float32)
    W[0] = 0
    W_delay = rng.normal(0, 0.5, size=(n_kc, n_out)).astype(np.float32)
    lessons = np.array([["b1", "b2"], ["b3", "b4"]])
    boards = lessons.ravel()
    fen = np.array(["", "4k3/8/8/8/8/8/8/4K2R w - - 0 1", "", ""])
    mv_board = np.array([0, 0, 0, 1, 1, 2, 2, 3, 3, 3], dtype=np.int32)
    mv_uci = np.array(["e2e4", "a2a3", "h2h4", "g1g2", "h1h2", "d1d8", "c1c2", "a1a8", "b1b2", "c2c3"])
    mv_cat = np.array(["safe", "unsafe", "quiet", "safe", "quiet", "unsafe", "safe", "quiet", "safe", "safe"])
    mv_out = np.array([1, 0, 0, 0, 1, -1, 0, 0, 0, 0], dtype=np.float32)
    mv_idx = np.stack([rng.choice(n_kc, size=K, replace=False) for _ in range(10)]).astype(np.int32)
    mv_idx[5] = mv_idx[0]  # identical input to move 0, opposite outcome, on another board
    np.savez(
        path,
        W=W,
        W_delay=W_delay,
        delay_after_lesson=np.int64(1),
        seed=np.int64(7),
        T=np.float64(1.0),
        args=json.dumps({}),
        lessons=lessons,
        labs=np.array([[0, 1], [1, 0]], dtype=np.int32),
        boards=boards,
        fen=fen,
        mv_board=mv_board,
        mv_uci=mv_uci,
        mv_cat=mv_cat,
        mv_out=mv_out,
        mv_idx=mv_idx,
        v=np.array([1, -1, 1], dtype=np.float32),
        types=np.array(["MBON01", "MBON02", "MBON03"]),
    )
    return path


def test_score_matches_hand_computation():
    rng = np.random.default_rng(1)
    Wt = rng.normal(size=(16, 3))
    v = np.array([1.0, -1.0, 1.0])
    idx = np.array([2, 5, 9, 14])
    h = np.tanh(Wt[2] + Wt[5] + Wt[9] + Wt[14])
    expected = h * v
    assert np.allclose(bv.contributions(Wt, idx, v), expected)
    assert np.isclose(bv.move_score(Wt, idx, v), expected.sum())
    chances = bv.choice_chances([1.0, 0.0], 1.0)
    assert np.isclose(chances.sum(), 1.0)
    assert np.isclose(chances[0], np.exp(1) / (np.exp(1) + 1))


def test_matrix_route_matches_per_move_contributions(tmp_path):
    rng = np.random.default_rng(3)
    n_kc, n_out = 16, 3
    mv_idx = np.stack([rng.choice(n_kc, size=4, replace=False) for _ in range(10)])
    Wt = rng.normal(size=(n_kc, n_out)).astype(np.float32)
    v = np.array([1.0, -1.0, 1.0])
    A = bv.active_matrix(mv_idx, n_kc)
    fast = np.tanh(A @ Wt) * v
    for m in range(10):
        assert np.allclose(fast[m], bv.contributions(Wt, mv_idx[m], v), atol=1e-5)


def test_timeline_inserts_delay_after_lesson_d():
    rng = np.random.default_rng(2)
    W = rng.normal(size=(3, 16, 3))
    W_delay = rng.normal(size=(16, 3))
    labels, weights, delay_step = bv.build_timeline(W, W_delay, 1)
    assert labels == ["start", "after lesson 1", "after delay", "after lesson 2"]
    assert delay_step == 2
    assert np.array_equal(weights[2], W_delay)
    labels, _, delay_step = bv.build_timeline(W, np.zeros((0, 16, 3)), 1)
    assert labels == ["start", "after lesson 1", "after lesson 2"]
    assert delay_step is None


def test_lookalike_pair_found_with_overlap_one():
    mv_board = np.array([0, 0, 1, 1])
    mv_out = np.array([1.0, 0.0, -1.0, 0.0])
    mv_idx = np.array([[1, 2, 3, 4], [5, 6, 7, 8], [1, 2, 3, 4], [9, 10, 11, 12]])
    found = bv.find_lookalikes(mv_board, mv_out, mv_idx, 16)
    k, overlap = found[0]
    assert k == 2
    assert overlap == 1.0
    assert 1 not in found  # zero outcome gets no look-alike


def test_main_writes_self_contained_html(tmp_path):
    snap = make_snapshot(tmp_path / "snap.npz")
    out = tmp_path / "viewer.html"
    assert bv.main([str(snap), "--lessons", "all", "--out", str(out)]) == out
    text = out.read_text(encoding="utf-8")
    assert "b1" in text and "b3" in text
    payload = text.split("const DATA = ", 1)[1].split(";\n", 1)[0]
    data = json.loads(payload)
    assert [b["id"] for b in data["boards"]] == ["b1", "b2", "b3", "b4"]
    b1 = data["boards"][0]
    assert b1["moves"][0]["la"]["board"] == "b3"
    assert b1["moves"][0]["la"]["uci"] == "d1d8"
    assert b1["moves"][0]["la"]["overlap"] == 1.0
    assert not re.search(r"<(script|link)[^>]*(src|href)=[\"']?https?:", text)
    assert "http" not in text
