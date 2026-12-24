# Puzzle data tools

These scripts prepare and audit bounded Lichess puzzle data. They write candidate data only; they do not authorize graph training or neural updates.

- [Prepare lessons](prepare-lichess-lessons.mjs): restore source-game history and prepare checked lesson batches.
- [Prepare lessons version 2](prepare-lichess-lessons-v2.mjs): prepare the version 2 lesson batch format.
- [Audit API lessons](audit-lichess-api-lessons.mjs): replay a prepared batch against its raw source PGN.
- [Audit CSV lessons](audit-lichess-csv-lessons.mjs): verify source-game prefixes, displayed history and legal-action certificates.
- [Audit source candidates](audit-lichess-source-candidates.mjs): check pinned CSV membership, splits, piece limits and extraction identities.
- [Curate puzzles](curate-lichess-puzzles.mjs): stream the unchanged archive and publish a bounded, seeded candidate sample.
- [Generate twin pairs](generate-twin-pairs.mjs): build restart train or development twin pairs from an approved PGN file. Task `quiet` builds Phase B quiet-move pairs with recapture edits only.
- [Sort quiet pairs](sort-quiet-pairs.mjs): drop Phase B pairs with a pinned attacker and label the rest with their kind.
- [Seal locked pairs](seal-locked-pairs.mjs): build one locked set (30 familiar and 6 of each new kind, one pair per game) and print only counts and a SHA256 code. Its wrapper [seal_locked_set.py](../../../python%20actions/chess-data/seal_locked_set.py) selects and fetches the locked games first. Run once per locked set, after the experiment is fixed.
- [Find new-kind pairs](find-new-kind-pairs.mjs): build train or development twin pairs of the five new Phase A kinds (revealed, blocked, en passant, king-only and promotion-only recapture) with targeted edits. It refuses locked buckets.
- [Find phase pairs](find-phase-pairs.mjs): build train or development pairs for one Phase B, C1 or C2 set. It refuses locked buckets.
- [Label phase trials](label-phase-trials.mjs): mark which moves on the taught boards can teach each Phase B, C1 or C2 idea.
- [Audit the landing checker](audit-landing-checker.mjs): compare the chess teacher with Stockfish and separate board geometry on game moves and pair files. Results: [checker audit](../../../research/reports/checker-audit/README.md).
- [Verify old-game exclusion](verify-old-game-exclusion.mjs): check that restart game inputs exclude the old source set.

The Python actions call preparation and audit scripts through pinned paths. Lesson tests also launch preparation, API-audit, curator and source-audit scripts as child processes. Keep those paths stable. Raw JSON, JSONL and CSV outputs stay beside reports or under `runs/` on this laptop.
