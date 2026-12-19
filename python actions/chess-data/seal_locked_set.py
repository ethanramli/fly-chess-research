"""Builds one sealed locked set: selects games of one locked bucket from the Lichess puzzle database, fetches their
histories and runs seal-locked-pairs.mjs on them. It prints only counts and SHA256 codes, never a game id or board.
Run it once per locked set, after the experiment's rules, checkpoint and comparators are fixed.

Usage (repo root): python "python actions/chess-data/seal_locked_set.py" --csv PUZZLES.csv --old-ids old-game-ids.txt
       --exclusion-report report.json --bucket locked-a --count 1500 --out FRESH_DIR
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fetch_restart_game_pgns import fetch, select, sha, verify_exclusion  # noqa: E402

REPO = Path(__file__).resolve().parents[2]
SEALER = REPO / ".codebase" / "scripts" / "data" / "seal-locked-pairs.mjs"


def main(argv: list[str] | None = None) -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--csv", required=True, type=Path); p.add_argument("--old-ids", required=True, type=Path)
    p.add_argument("--exclusion-report", required=True, type=Path)
    p.add_argument("--bucket", required=True, choices=("locked-a", "locked-b", "locked-c1", "locked-c2"))
    p.add_argument("--count", required=True, type=int); p.add_argument("--out", required=True, type=Path)
    a = p.parse_args(argv)
    out = a.out.resolve()
    if out.exists():
        raise ValueError("Output already exists; a locked set is built once")
    verify_exclusion(a.exclusion_report, a.old_ids)
    old_bytes = a.old_ids.read_bytes()
    old_ids = {line.strip() for line in old_bytes.decode("utf-8").splitlines() if line.strip()}
    ids, counts, csv_sha = select(a.csv, old_ids, a.bucket, a.count)
    if len(ids) < a.count:
        raise ValueError(f"Only {len(ids)} eligible games for {a.count} requested")
    games_dir = out / "games"
    games_dir.mkdir(parents=True)
    games = fetch(ids, games_dir)
    (games_dir / "games.pgn").write_bytes(b"\n".join(games[i] for i in ids))
    (games_dir / "selection.json").write_text(json.dumps({
        "schema": "restart-game-selection-v1", "bucket": a.bucket, "count": a.count, "ids": ids, "counts": counts,
        "sampleRule": "first COUNT by sha256(fly-restart-sample-v1:id)", "csvSha256": csv_sha, "oldIdsSha256": sha(old_bytes),
    }, indent=1) + "\n", encoding="utf-8")
    result = subprocess.run(["node", str(SEALER), "--games", str(games_dir / "games.pgn"), "--bucket", a.bucket,
                             "--out", str(out / "pairs")], cwd=REPO, capture_output=True, text=True)
    if result.returncode:
        raise RuntimeError(f"sealer failed with exit {result.returncode}")  # stderr is kept out of the console on purpose
    print(json.dumps({"bucket": a.bucket, "gamesFetched": len(games), "gamesSha256": sha((games_dir / "games.pgn").read_bytes()),
                      "seal": json.loads(result.stdout.strip().splitlines()[-1])}))


if __name__ == "__main__":
    main()
