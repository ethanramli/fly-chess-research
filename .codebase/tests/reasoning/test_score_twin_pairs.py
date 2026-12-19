import json
import sys
from argparse import Namespace
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts" / "reasoning"))
import score_twin_pairs as st  # noqa: E402

CELLS, K, MOVES = 12, 3, ["e2e4", "d2d4", "g1f3"]
GOOD = "4k3/8/8/3p4/8/4N3/8/4K3 w - - 0 1"
BAD = "4k3/8/2p5/3p4/8/4N3/8/4K3 w - - 0 1"


def folder(path, boards, cats, rng):
    path.mkdir()
    rows = ["blank"] + [f"{b}|{m}" for b in boards for m in MOVES]
    rng.normal(size=(len(rows), CELLS)).astype("<f4").tofile(path / "kc-cache.f32")
    (path / "keys.json").write_text(json.dumps({"rows": rows}), encoding="utf8")
    lines = [json.dumps({"id": b, "uci": m, "category": cats[i % len(cats)]})
             for b in boards for i, m in enumerate(MOVES)]
    (path / "certificates.jsonl").write_text("\n".join(lines) + "\n", encoding="utf8")


def setup(tmp_path, monkeypatch, corrupt=False):
    monkeypatch.setattr(st, "KC_N", CELLS)
    monkeypatch.setattr(st, "K", K)
    monkeypatch.setattr(st, "TUNE_MIN", 1)
    rng = np.random.default_rng(3)
    train = [f"t{g}:{i}" for g in range(4) for i in range(2)]
    folder(tmp_path / "train", train, ["safe", "unsafe", "quiet"], rng)
    twins = ["gA:0-good", "gA:0-bad", "gB:1-good", "gB:1-bad"]
    folder(tmp_path / "twins", twins, ["safe", "unsafe", "quiet"], rng)
    (tmp_path / "twins" / "pairs-index.json").write_text(json.dumps([
        {"pair": 0, "game": "gA", "move": "e2e4", "good": "gA:0-good", "bad": "gA:0-bad"},
        {"pair": 1, "game": "gB", "move": "d2d4", "good": "gB:1-good", "bad": "gB:1-bad"}]), encoding="utf8")
    (tmp_path / "twins" / "boards.jsonl").write_text("\n".join(json.dumps({"id": b, "fen": GOOD if "good" in b else BAD})
                                                               for b in twins) + "\n", encoding="utf8")
    # Saved codes for two taught boards, built with the same arithmetic as stageB86.
    X, boards, _ = st.load(tmp_path / "train")
    fam = st.families(boards, 4)
    mu, sd = st.fit_stats(X, boards, [b for b in boards if fam[b] != "test"])
    taught = [b for b in boards if fam[b] == "test"][:2]
    idx = np.concatenate([st.cells(X, boards[b], mu, sd) for b in taught])
    if corrupt:
        idx[0, 0] = (idx[0, 0] + 1) % CELLS if (idx[0, 0] + 1) % CELLS not in idx[0] else (idx[0, 0] + 2) % CELLS
    W = rng.normal(size=(2, CELLS, 4))
    np.savez(tmp_path / "w.npz", W=W, v=np.array([1.0, -1.0, 0.5, 0.0]), boards=np.array(taught),
             mv_board=np.repeat(np.arange(2), len(MOVES)), mv_idx=idx)
    return Namespace(train_data=str(tmp_path / "train"), twins=str(tmp_path / "twins"), weights=str(tmp_path / "w.npz"),
                     snapshot="last", test_n=4), W


def test_scores_pairs_by_game_and_passes_code_check(tmp_path, monkeypatch):
    a, W = setup(tmp_path, monkeypatch)
    res = st.score(a)
    assert res["code_check"]["pass"]
    assert res["pairs"] == 2 and res["games"] == 2
    for r in res["rows"]:
        assert r["correct"] == (r["good"] > r["bad"])
        assert r["count_correct"]  # the bad twin holds one more black piece
    assert res["pair_accuracy"] == np.mean([r["correct"] for r in res["rows"]])
    assert res["count_reader_accuracy"] == 1.0


def test_first_snapshot_differs_from_last(tmp_path, monkeypatch):
    a, _ = setup(tmp_path, monkeypatch)
    last = st.score(a)
    a.snapshot = "first"
    first = st.score(a)
    assert [r["good"] for r in last["rows"]] != [r["good"] for r in first["rows"]]


def test_code_check_catches_a_changed_cell(tmp_path, monkeypatch):
    a, _ = setup(tmp_path, monkeypatch, corrupt=True)
    assert not st.score(a)["code_check"]["pass"]


def test_compare_bootstraps_per_game_lead(tmp_path):
    for name, vals in (("a", {"g1": 1.0, "g2": 1.0, "g3": 0.5}), ("b", {"g1": 0.5, "g2": 0.5, "g3": 0.5})):
        (tmp_path / f"{name}.json").write_text(json.dumps({"per_game": vals}), encoding="utf8")
    res = st.compare(Namespace(compare=[str(tmp_path / "a.json"), str(tmp_path / "b.json")], resamples=2000, seed=1))
    assert res["games"] == 3 and abs(res["lead"] - 1 / 3) < 1e-12
    assert 0 <= res["lower"] <= res["lead"] <= res["upper"] <= 0.5
