import json
import subprocess
import sys
from pathlib import Path

import numpy as np

SCRIPT = Path(__file__).resolve().parents[2] / "scripts" / "reasoning" / "raw_learner.py"
sys.path.insert(0, str(SCRIPT.parent))
import raw_learner as rl  # noqa: E402


def write_eyes(path, X):
    X.astype("<f4").tofile(path)
    Path(f"{path}.index.json").write_text(json.dumps(list(range(X.shape[1]))))


def test_learns_the_taught_feature_and_scores_pairs(tmp_path):
    rng = np.random.default_rng(0)
    # Training rows: feature 0 is high on safe moves. Row 0 is the blank row.
    X = rng.normal(size=(201, 6))
    y = rng.integers(0, 2, 201)
    X[:, 0] += 2 * y
    write_eyes(tmp_path / "train.f32", X)
    rows = np.arange(1, 201)
    np.savez(tmp_path / "ev.npz", row=rows, o_used=np.where(y[1:] == 1, 1, -1), skipped=np.zeros(200, int))
    twins = tmp_path / "twins"; twins.mkdir()
    keys = ["blank", "g1:0-good|e2e4", "g1:0-bad|e2e4", "g2:1-good|d2d4", "g2:1-bad|d2d4"]
    (twins / "keys.json").write_text(json.dumps({"rows": keys}))
    T = np.zeros((5, 6)); T[1, 0] = T[3, 0] = 3; T[2, 0] = T[4, 0] = -3
    write_eyes(tmp_path / "twins.f32", T)
    (twins / "pairs-index.json").write_text(json.dumps([
        {"pair": 0, "game": "g1", "move": "e2e4", "good": "g1:0-good", "bad": "g1:0-bad"},
        {"pair": 1, "game": "g2", "move": "d2d4", "good": "g2:1-good", "bad": "g2:1-bad"}]))
    out = tmp_path / "out.json"
    subprocess.run([sys.executable, str(SCRIPT), "--events", str(tmp_path / "ev.npz"), "--train-eyes", str(tmp_path / "train.f32"),
                    "--twin-eyes", str(tmp_path / "twins.f32"), "--twins", str(twins), "--lr", "0.05", "--out", str(out)], check=True)
    res = json.loads(out.read_text())
    assert res["events"] == 200 and res["games"] == 2
    assert res["pair_accuracy"] == 1.0


def test_board_centring_subtracts_each_boards_own_mean():
    X = np.array([[0, 0], [1, 2], [3, 4], [10, 10]], np.float32)
    get = rl.board_centred(X, ['blank', 'b1|a', 'b1|b', 'b2|a'])
    assert get(1).tolist() == [-1.0, -1.0] and get(2).tolist() == [1.0, 1.0] and get(3).tolist() == [0.0, 0.0]


def test_columns_read_only_the_listed_features(tmp_path):
    rng = np.random.default_rng(1)
    # Feature 3 carries the answer; reading only feature 3 still learns it, reading only feature 1 cannot.
    X = rng.normal(size=(201, 5)); y = rng.integers(0, 2, 201); X[:, 3] += 2 * y
    write_eyes(tmp_path / "train.f32", X)
    np.savez(tmp_path / "ev.npz", row=np.arange(1, 201), o_used=np.where(y[1:] == 1, 1, -1), skipped=np.zeros(200, int))
    twins = tmp_path / "twins"; twins.mkdir()
    (twins / "keys.json").write_text(json.dumps({"rows": ["blank", "g1:0-good|e2e4", "g1:0-bad|e2e4"]}))
    T = np.zeros((3, 5)); T[1, 3] = 3; T[2, 3] = -3
    write_eyes(tmp_path / "twins.f32", T)
    (twins / "pairs-index.json").write_text(json.dumps([{"pair": 0, "game": "g1", "move": "e2e4", "good": "g1:0-good", "bad": "g1:0-bad"}]))
    acc = {}
    for c in (3, 1):
        (tmp_path / f"cols{c}.json").write_text(json.dumps([c]))
        out = tmp_path / f"out{c}.json"
        subprocess.run([sys.executable, str(SCRIPT), "--events", str(tmp_path / "ev.npz"), "--train-eyes", str(tmp_path / "train.f32"),
                        "--twin-eyes", str(tmp_path / "twins.f32"), "--twins", str(twins), "--lr", "0.05", "--out", str(out),
                        "--columns", str(tmp_path / f"cols{c}.json")], check=True)
        acc[c] = json.loads(out.read_text())["pair_accuracy"]
    assert acc[3] == 1.0 and acc[1] == 0.0
