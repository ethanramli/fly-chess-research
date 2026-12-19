import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts" / "reasoning"))
import judge_split as js  # noqa: E402

GAMES = [f"g{i}" for i in range(200)]


def write(tmp_path, name, value):
    p = tmp_path / f"{name}.json"
    p.write_text(json.dumps({"per_game": {g: value(g) for g in GAMES}}))
    return f"{name}={p}"


def test_go_when_the_fly_clears_the_bar_and_the_margin(tmp_path):
    fly = write(tmp_path, "fly", lambda g: 0.9)
    arm = write(tmp_path, "nofb", lambda g: 0.5)
    js.main(["--half", "confirmation", "--fly", fly, "--arm", arm, "--out", str(tmp_path / "o.json"), "--resamples", "200"])
    r = json.loads((tmp_path / "o.json").read_text())
    assert r["branch"] == "go" and 0 < r["games"] < 200


def test_not_ahead_when_an_arm_matches_the_fly(tmp_path):
    fly = write(tmp_path, "fly", lambda g: 0.8)
    arm = write(tmp_path, "ctrl", lambda g: 0.8)
    js.main(["--half", "discovery", "--fly", fly, "--arm", arm, "--out", str(tmp_path / "o.json"), "--resamples", "200"])
    assert json.loads((tmp_path / "o.json").read_text())["branch"] == "not ahead"


def test_the_two_halves_partition_the_games():
    d = [g for g in GAMES if js.discovery(g)]
    assert 0 < len(d) < len(GAMES)
