Round 4 of your code review. Read-only: do not edit any file. Your round 3 verdict was DO NOT LAUNCH with four required fixes (research/reports/replay-diary-stage1-2026-11-23/code-review-r3.md).

Changes since round 3, before any stage 1 data:

1. One ordered sequence. readArm records every receipt kind in order. It requires:
   - 5 frames before each trial receipt and 2 after it;
   - one frame before each teaching replay and none before a skip;
   - the delay frames just before the Delay test and no frames before other tests.

   The frame-role check from round 3 stays. Each trial's phase and each lesson receipt's block must equal the block derived from the trial index, so the control plans now use a checked block label.
2. Designation: "dry run" only for settings {seeds 1, first 4101, items 4, delaySteps 400}; "full" only for the frozen six-seed settings without --dry; everything else is "smoke (reduced settings)". A verdict is computed only for "full".
3. Resume: the runner copies a seed only if its commit's seed field and its records are exactly this seed's 12 arms. The auditor's lineage check requires each parent commit's file set to equal seedArtifacts, and the parent and child commits' files and records to be equal.
4. Heap: `heapLaunchOk` (rules module) requires the heap option exactly once as `--max-old-space-size=256`, and none in NODE_OPTIONS; the runner and auditor both use it, and the manifest records NODE_OPTIONS. Launcher: `python actions/replay_diary_chain.py` runs steps serially, kills a step at its wall limit (14 h by default), writes forced-stop.json and rewrites the run manifest as interrupted. Tested with a 30 s limit on a real launch: killed at 30.3 s, manifest status interrupted, forced-stop.json written, no node process left.

A reduced smoke run of this exact code (1 seed, 2 items, 20 delay steps, through the launcher, then the auditor) is in progress in a scratch folder.

Recheck only your round 3 findings and the changed code. Run `node --test .codebase/tests/neural-learning/replay-*.test.mjs`. Do not run the graph runner. End with exactly one verdict line, LAUNCH OK or DO NOT LAUNCH, then numbered findings labelled REQUIRED or OPTIONAL.
