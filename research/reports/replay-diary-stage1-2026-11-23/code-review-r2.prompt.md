Round 2 of your code review. Read-only: do not edit files. Your round 1 verdict was DO NOT LAUNCH with five required fixes (research/reports/replay-diary-stage1-2026-11-23/code-review-r1.md).

What changed, all before any stage 1 data:

1. Auditor rewritten (.codebase/scripts/neural-learning/audit-replay-diary-v1.mjs). It now:
   - compares the exact token order (trial with unknown flag, lesson receipt, replay, test with saved diary hash) against an expected schedule;
   - checks frame counts and certificates;
   - checks the shuffled arm's pulses against the reproduced permutation;
   - compares every field of the original records with the pinned reference, and checks restore presence and final state;
   - checks seed commit files and resume lineage;
   - checks each replay's connection change against the replayed frame;
   - requires a fixed set of pins;
   - writes audit-incomplete instead of crashing on a missing arm;
   - computes no verdict under --dry, and gives a verdict only for the frozen six seeds.

   The graph-dependent quantities (Kenyon-cell activity, test scores, filler cells, cut effect) are declared not checked. The original arms' exact reproduction is the evidence that the graph path is intact.
2. Runner (.codebase/scripts/neural-learning/run-replay-diary-cubic-v1.mjs):
   - Replay uses the diary's stored payload, mapped back to the identical image object.
   - Each lesson publishes a receipt and its hash, and every test snapshot saves the diary state with both stream states.
   - Each replay logs its connection change.
   - Snapshot timing now follows design 4.3: a lesson's replay runs just before the next lesson's trial, so a block's last replay runs after the block's test.
3. Pass rules (.codebase/src/neural-learning/replay-stage1-rules-v1.mjs, tests updated):
   - Damage counts only items the no-old-replays arm had learned.
   - New "partial" verdict when the filler comparison is set aside in every damaged seed.
   - Ratio-only wins are recorded and counted.
4. Resume: atomic seed commit after the restore check; resume requires equal pins, settings and Node, a dead old pid, and verified copies. Pins add audit-eye-memory.mjs and the original records.
5. Limits:
   - heap-limit check at launch;
   - interrupted status on signals;
   - pins verified before the final guard and the wall reading;
   - --probe writes a complete manifest.

   An external deadline goes in the detached launcher, which kills the process at 14.5 hours.

The protocol records all of this under "Amendments before any data" and "Readings chosen".

Recheck only your round 1 findings and the changed code. Run `node --test .codebase/tests/neural-learning/replay-*.test.mjs`. Do not run the graph runner. A reduced smoke run (1 seed, 2 items, 20 delay steps) is in progress in a scratch folder; you need not wait for it.

End with exactly one verdict line, LAUNCH OK or DO NOT LAUNCH, then numbered findings labelled REQUIRED or OPTIONAL.
