# Puzzle data tools

These scripts prepare and audit bounded Lichess puzzle data. They write candidate data only; they do not authorize graph training or neural updates.

- [Prepare lessons](prepare-lichess-lessons.mjs): restore source-game history and prepare checked lesson batches.
- [Prepare lessons version 2](prepare-lichess-lessons-v2.mjs): prepare the version 2 lesson batch format.
- [Audit API lessons](audit-lichess-api-lessons.mjs): replay a prepared batch against its raw source PGN.
- [Audit CSV lessons](audit-lichess-csv-lessons.mjs): verify source-game prefixes, displayed history and legal-action certificates.
- [Audit source candidates](audit-lichess-source-candidates.mjs): check pinned CSV membership, splits, piece limits and extraction identities.
- [Curate puzzles](curate-lichess-puzzles.mjs): stream the unchanged archive and publish a bounded, seeded candidate sample.
- [Generate twin pairs](generate-twin-pairs.mjs): build restart train or development twin pairs from an approved PGN file.
- [Find new-kind pairs](find-new-kind-pairs.mjs): build train or development twin pairs of the five new Phase A kinds (revealed, blocked, en passant, king-only and promotion-only recapture) with targeted edits. It refuses locked buckets.
- [Verify old-game exclusion](verify-old-game-exclusion.mjs): check that restart game inputs exclude the old source set.

The Python actions call preparation and audit scripts through pinned paths. Lesson tests also launch preparation, API-audit, curator and source-audit scripts as child processes. Keep those paths stable. Raw JSON, JSONL and CSV outputs stay beside reports or under `runs/` on this laptop.
