# Volume 3, chapters 4 and 5: replay diary memory

This design adds a disclosed diary that replays only lessons the fly actually received; it never supplies a choice or certificate. It matters because assisted memory must not be mistaken for intelligence. The stated controls and Properties 1 and 2 decide the claim: failure keeps the diary an assisted-retention aid, not evidence of reasoning.

The researcher approved revision 11 on 2026-11-18, including the rule to replay only received lessons and the disclosed teacher-chosen lesson tape. They said: "The memory may help the fly remember. It must not supply the intelligence we later attribute to the fly." Commit `54a6b8d` reverted the Stage 1 implementation on November 23. Its names below identify the reverted work. Each graph run requires separate approval. [Approval record](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/project/decision_log.md#L1891) · [Design review](../../../research/reports/replay-diary-design-review-2026-11-17/README.md) · [Original design](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/reports/replay-diary-design-review-2026-11-17/design-revision-1.md)

## Claim boundary

The diary is an engineered computer list, not a fly structure. It can support only “the fly plus a disclosed diary” assisted retention in Volume 3. Properties 1 and 2 remain unmet. The diary records only the exact stimulus and pulse received, never certificates, other moves, outcomes, board text or test data. It has no decision-time lookup: it only replays one earlier lesson into the fly's own learning rule, and is removed before every test. Controls match extra steps, moved replay timing, no pulse and wrong verdicts. A pass cannot rule out an untested case classifier, prove concept combination outside chess, or establish biological replay.

## Module contract

`admit(lesson)` accepts a receipt containing photoreceptor index/current pairs, dopamine group/current, lesson index and receipt hash. Unknown events are refused. Duplicate `stimulus_hash` entries are removed before Algorithm R reservoir admission. No field other than the hash affects admission. `nextReplay(lesson_index)` returns at most one uniformly random earlier `(stimulus, teaching)` pair and never reads its content to choose. `state()` and `restore(bytes)` save diary bytes and random-stream states atomically with learner state and receipt.

Each entry stores the stimulus (about 16 KiB; 1,644 active receptors average, 1,955 maximum), SHA-256 stimulus hash, teaching pulse (reward PAM07/PAM02 or punishment PPL101/PPL103, current 0.75), lesson index and receipt hash. Capacity is one quarter of planned lessons: Stage 2 has 240 entries, about 4 MiB. The diary never stores a score or certificate.

The shared `teach` step must be identical for real lessons and replays: one forward pass with stimulus plus pulse, measured dopamine `D`, then `g ← clip(g + ETA · D · (k + g − 1), 0.2, 1.8)`. Unknown events create no lesson, entry or replay. After each admitted lesson, save receipt, learner state and diary atomically; then replay one earlier entry, publish the update and save its random state atomically. Tests run from learner state only.

## Stages and fixed controls

Stage 0 tests hash supersession, reservoir admission, random streams, atomic restore and no hidden decision path without the fly graph. Stage 1 uses the cubic-exit task's own lesson step, six seeds, injected codes, recomputed prediction-scaled teaching, complete state, per-seed rules and original medians. Its diary, no-old-replays, filler, moved-timing, no-pulse, event-shuffled and learning-off arms must distinguish forgetting from extra practice. The planned filenames are `.codebase/src/neural-learning/replay-diary-v1.mjs`, `.codebase/src/neural-learning/replay-diary-v1.test.mjs`, a shared `teach` module, the Stage 1 adapter around `run-eye-graph-memory-cubic.mjs`, and `audit-replay-diary-v1.mjs`; they remain planned only after revert `54a6b8d`.

Stage 2 uses a fixed teacher-chosen tape, selected before data by seeded draws among moves with verified verdicts. Use 12 arms, twin-pair generators, 192 development twin boards, all-legal scoring with every eligible board in the denominator, unknowns scored in the diary's worst case, offset-cancelled pairs, low-point sawtooth checkpoints and a bootstrap lower limit. A no-old-replays arm is the reference for forgetting and filler damage. Stage 2 needs launch gates: Gate 1 is a manifest with enough eligible boards for three disjoint practice sets; Gate 2 is twin-pair generators with unit tests; Gate 3 is worked boundary scoring examples checked against the scorer. Stage 3 uses the fly's own choices and the unchanged Phase B/C transfer protocol; each diary travels with its fly and has capacity one quarter of planned lessons. Controls receive the evaluated fly's exact receipt tape up to the checkpoint.

## Decision rules and limits

Reject a run for receipt leakage, test data in the diary, a test process loading the diary, no first-lesson acquisition, failed forgetting prerequisite, no-old-replay failure, extra-practice explanation, refresh-only benefit, blocked correction, no pressure benefit, or a matching case-recall/simple-learner arm. A valid Stage 2 result is assisted retention only. A Stage 3 reasoning claim additionally needs the protocol pass, offset-cancelled pass, at least six more locked pairs than every added arm with bootstrap lower limit above zero, and all-legal superiority over learning-off, case-recall and both learners. Working memory is separate: it may hold within-decision activity only and needs its own lookup control.

## Approval and build order

The researcher approved the design for Stage 0 and Stage 1 build only; each graph run needs its own approval. Stage 2 waits for Gates 1–3 and a new registration. The three-board feedback test and the 2026-11-09 decision remain open. Do not run code from this page until the named files are restored by an approved implementation change.
