Round 3 of your code review. Read-only: do not edit any file. Your round 2 verdict was DO NOT LAUNCH with four required fixes (research/reports/replay-diary-stage1-2026-11-23/code-review-r2.md).

Changes since round 2, all before any stage 1 data:

1. Observation order:
   - Every replay frame now has step 'replay'.
   - The auditor compares every frame's phase, trial (or delay step), role and time step against the schedule built from the arm's own verified receipts.
   - The yoked control plans are rebuilt from the diary arm's verified lesson receipts and replays (the k-th replay belongs to the k-th lesson). The published `events` must equal them.
2. Verdict gate: a verdict only when the settings equal 6 seeds from 4101, 4 items and 400 delay steps, and not under --dry; otherwise the run is labelled smoke. Missing manifest, non-complete status, and missing or empty records each give audit-incomplete before any parsing.
3. Artifacts and resume:
   - `seedArtifacts()` in the rules module gives the exact file set per seed, including the first seed's restore files.
   - The runner checks it at commit time and against the resume source.
   - The auditor requires it in each commit and checks resume lineage against the parent manifest's hash, pins, settings, Node and the parent's seed commits.
   - One shared `PIN_PATHS` list is used by the runner and the auditor, and the auditor requires exact set equality.
4. Limits:
   - The runner requires `--max-old-space-size=256` in `process.execArgv`, and the manifest records execArgv.
   - The manifest and failure handlers are written before any pin hashing.
   - The auditor checks the fixed limits object (14 h, 2048 MiB) rather than the manifest's claim.
   - The detached launcher (not yet written; it is a launch script, not a pinned file) will kill the process at 14 hours, rewrite the manifest as interrupted and write forced-stop.json.

Files: .codebase/scripts/neural-learning/run-replay-diary-cubic-v1.mjs, .codebase/scripts/neural-learning/audit-replay-diary-v1.mjs, .codebase/src/neural-learning/replay-stage1-rules-v1.mjs, research/reports/replay-diary-stage1-2026-11-23/protocol.md.

A reduced smoke run of the round 2 code (1 seed, 2 items, 20 delay steps) completed in 21 min at 364 MiB peak and passed the round 2 auditor. A new smoke run of this code is in progress in a scratch folder.

Recheck only your round 2 findings and the changed code. Run `node --test .codebase/tests/neural-learning/replay-*.test.mjs`. Do not run the graph runner. End with exactly one verdict line, LAUNCH OK or DO NOT LAUNCH, then numbered findings labelled REQUIRED or OPTIONAL.
