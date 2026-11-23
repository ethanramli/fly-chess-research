# Replay diary, stage 1: frozen protocol (2026-11-23)

Written before any stage 1 run. It freezes the adapter, the pass rules and the seeds required by section 7.3 of the [replay diary design](../../../documentation/design/neural-learning/replay-diary-memory-design-2026-11-17.md), revision 11 (git blob `c57331a4f96b1ac1c77adbdeef75e41813895116`). The runner pins this file's hash in every manifest. Serves Volume 3, chapters 4 (Process) and 5 (Evidence); the no-diary arm serves Volume 2, chapter 3.

## What a result can and cannot show

- **A pass shows** that, on the older cubic-exit learner, re-living old lessons during new learning prevents the measured damage to old associations, beyond extra practice, moved timing, re-exposure without a verdict and re-exposure with shuffled verdicts.
- **A pass does not show** anything about chess, the current revision-4 chess learner, Property 1 or Property 2, or reasoning. The items are arbitrary associations between two injected Kenyon-cell codes; there are no chess consequences.
- **The diary never fills in stage 1.** Each item has only two inputs, and correction keeps one entry per input, so the diary holds at most 2 × 4 = 8 entries against a capacity of 30. Reservoir eviction is not exercised here; it is tested only in stage 0 and stage 2.
- **Seeds share one task.** The six seeds draw different items with the same generator. They are not independent replications of the whole design.

## Frozen inputs

| Item | Value |
|---|---|
| Runner (adapter) | `.codebase/scripts/neural-learning/run-replay-diary-cubic-v1.mjs` |
| Pass rules | `.codebase/src/neural-learning/replay-stage1-rules-v1.mjs`, tests in `.codebase/tests/neural-learning/replay-stage1-rules-v1.test.mjs` |
| Auditor | `.codebase/scripts/neural-learning/audit-replay-diary-v1.mjs` |
| Original run for reproduction | `runs/memory-retention-2026-11-01/eye-graph-memory-cubic-v1-recovery1` (24 records) |
| Seeds | 4101, 4102, 4103, 4104, 4105, 4106 |
| Task settings | 4 items, 24 trials per block, one unknown trial in eight, 400 delay steps, `--cpu-duty 0.5`, `node --max-old-space-size=256` |
| Limits | RSS at most 2048 MiB, free memory at least 256 MiB, wall at most 14 hours per invocation |

All file hashes are in each run's `manifest.json` under `pins`.

## Arms (12 per seed)

1. The task's own four: **informative**, **absent**, **shuffled**, **disabled**. They make their own choices and must reproduce every field of the original run's records (records gain new fields, so not byte for byte).
2. **Diary**: makes its own choices; after every lesson (a trial with a pulse) it replays one earlier, unsuperseded diary entry, using the payload the diary stored. A lesson whose only earlier entries were superseded (the same input repeated) gets no replay, as design 4.2 says; every replay arm skips the same step.
3. Seven arms **yoked** to the diary arm: each receives the diary arm's chosen input and pulse at every trial instead of choosing.
   - **No diary**: no replays at all.
   - **No old replays**, **filler**, **no pulse**, **event-shuffled**, **moved timing**: the five replay controls of design section 7.2.
   - **Feedback cut** (descriptive only): the diary arm's exact replays, with every connection from an MBON cell to a DAN cell silenced during each replay teaching pass.

Case recall, the simple learners, mixed order and learning off are not run in stage 1 (design section 7.3).

## Pass rules (per seed, diary arm)

An item is **correct** when its normalized margin is above 0. A **ratio** is a margin divided by an earlier margin of the same item, or 0 when that earlier margin is not above 0. Values exactly on a cutoff meet it.

1. **Acquired:** right after its own block, every item is correct with margin at least 0.20.
2. **Old items kept:** at the end of learning (test T3), items 0–2 are all correct, and their median ratio to their own post-block margins is at least 0.5.
3. **No unrelated loss after reversal:** the reversed item 0 is correct with margin at least 0.15; items 1–3 are all correct; their median ratio to the delay test is at least 0.8.
4. **Not worse over the delay:** the diary keeps at least as many of the 4 items correct at the delay test as the no-old-replays arm.
5. **Not extra practice:**
   - At every test after new learning, the diary keeps at least as many items correct as each of the five replay controls.
   - Where the no-old-replays arm was damaged, the diary must also beat each of the five controls at that test: more items correct, or the same number with a higher median ratio.

**Damage** (used by rule 5 and the prerequisite): among the old items that the no-old-replays arm had learned (correct at the earlier test), one is no longer correct, or their median ratio is below the mark (0.5 at T3, 0.8 after reversal). An item that arm never learned cannot count as forgotten.

**Prerequisite:** in at least one seed, the no-old-replays arm is damaged at T3 or after the reversal.

**Stage verdict**, checked in this order:

1. Any missing arm or seed: **inconclusive**.
2. Prerequisite not met: **cannot test**.
3. Rule 1 fails in any seed: **uninterpretable**.
4. All five rules hold in every seed, but the filler comparison was set aside in every damaged seed: **partial**. Extra practice is not excluded.
5. All five rules hold in every seed: **pass**.
6. Rules 2 and 5 hold but the reversed item fails: **fail, the diary blocks correction**.
7. Otherwise: **fail**.

**Ratio-only wins.** For each required win, the scorer records whether it was won by more items kept or only by a higher median ratio at equal counts. A ratio-only win means better relative retention, not fewer items lost. The report states how many wins were ratio-only.

The original cubic-exit six-seed median marks R1–R4 are reported for every arm, and the delay mark per seed for every arm. These rules are stricter than the original medians, so they are a new test, not a change to the old gate.

## Readings chosen where the design leaves room

Each choice below was made before any data.

1. **Which items each test judges.** "Tests after new learning" are T1, T2, T3 (judging the earlier items 0 to k−1) and the reversal test (judging items 1–3). The reversed item is judged by rule 3, not as damage.
2. **Damage** in the no-old-replays arm means an old item lost or the median ratio below its mark (0.5 at T3, 0.8 after reversal). This follows how rules 2 and 3 use the median.
3. **Filler damage.** If the filler arm keeps fewer items than the no-old-replays arm at any test after new learning, the filler comparison is set aside for that whole seed.
4. **Moved timing at the reversal.** Old-lesson replays made during the reversal block move to the end of the last item block, after test T3 and before the delay. The delay is not a block.
5. **Filler step.** One teaching pass on a fixed code: the last 20 Kenyon cells at current 1.2. Its teaching level is 1.5 or 0, the raw pulse, with no prediction scaling, because the filler has no stored prediction. Each record reports how many filler cells overlap the item codes.
6. **Feedback cut** silences the replay teaching pass only. The prediction pass that sets the teaching level runs on the intact circuit.
7. **Resume** is at seed level. This departs from design 4.7, which resumes at a lesson boundary; seeds are deterministic, so the result is unchanged.
   - Each seed is committed atomically after its last check: `seed-<seed>.json` binds its 12 records and the hash of every file of that seed.
   - A resume needs the same pins, settings and Node version, and the old process must be dead.
   - It copies only committed seeds, checking each file against its commit before and after copying. A partly run seed is run again from its start.
8. **Snapshot timing** (design 4.3): every test is taken after a lesson and before its replay. A lesson's replay runs just before the next lesson's trial. Every block ends with an unknown trial, so the block's last replay runs after the block's test. Between a lesson and its replay there can be one unknown trial (trials 8, 16, 24, ... of the run); in the original arms nothing changes.
9. **Diary evidence.** Each lesson writes a receipt (lesson index, block, trial, input hash, pulse) and its hash. The diary state, including both random-stream states, is saved with every test snapshot. Each replay logs its connection change: the number of connections changed and the summed absolute change. The dopamine drive is in the frame record.

## Amendments before any data

Codex code review round 1 (DO NOT LAUNCH) led to these changes, all made before any stage 1 data existed:

- the damage rule counts only learned items;
- the "partial" verdict;
- ratio-only wins are labelled;
- snapshot timing follows design 4.3;
- diary receipts and saved diary states;
- seed commits for resume;
- a stronger auditor.

Review: [code-review-r1.md](code-review-r1.md).

Codex code review round 2 (DO NOT LAUNCH) led to these further changes, also before any data:

- The auditor checks every frame's role, phase, trial and time step.
- The control plans are rebuilt from the verified diary receipts.
- A verdict is given only for the full frozen settings; reduced runs are labelled smoke.
- Each seed commit must hold the exact expected file set, and a resume is checked against its parent run's commits.
- The runner and the auditor share one pin list.
- The launch requires exactly `--max-old-space-size=256`, and the manifest is written before any file is hashed.
- The detached launcher stops the run at 14 hours and records the forced stop.

Review: [code-review-r2.md](code-review-r2.md).

Round 3 (DO NOT LAUNCH) led to these further changes:

- The auditor checks frames and receipts as one ordered sequence, so a snapshot cannot be taken early.
- Each lesson's block and each trial's phase must match the trial index.
- "Dry run" means only seed 4101 at full settings; anything reduced is smoke.
- A resume copies a seed only if its commit holds exactly that seed's 12 arms, and the auditor compares parent and child commits in full.
- The heap option must appear exactly once, as 256 MiB, and not in NODE_OPTIONS.
- The launcher's 14-hour stop is tested with a short limit before launch.

Review: [code-review-r3.md](code-review-r3.md).

## Order of work

1. Code review by Codex until LAUNCH OK.
2. Register paused in `python actions/`.
3. **Dry run, detached:** seed 4101 only, full settings. Audit it. Checks:
   - the four task arms reproduce the original records;
   - the first-block snapshots are equal;
   - every diary rebuilds from its receipts;
   - wall time and peak memory, used to size the full run.

   The dry audit (`--dry`) computes no verdict. No rule outcome is read before the full run launches.
4. **Full run, detached:** seeds 4101–4106, then its audit, queued at launch.
5. Apply the rules (the audit computes the verdict), then write the report with limits first and the research-loop claim check.
