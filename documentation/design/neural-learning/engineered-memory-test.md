# Volume 2, chapters 3 and 5: engineered memory and unfamiliar chess choices

Ran on 2026-11-07. Result: [engineered memory report](../../../research/reports/engineered-memory-test/README.md).

Version 8 compared memory stores on captures with independently checked outcomes. The model chose only among those captures. It used the K3 key, which subtracts the mean activity across legal moves from a candidate’s activity. The v8 rule below decides whether the full store did better.

Apply the decision rule below to every starting seed.

| Check | Cutoff per seed |
| --- | --- |
| No memory and shuffled outcomes | The full store must beat each by at least `ceil(7 × positions / 150)` expected correct choices. |
| Quarter-size store | The full store must score higher. |
| Uncertainty | For each comparison, resample whole games 10,000 times using seed 20261108. Require a positive lower bound at quantile 0.025. |
| Retention | Recheck earlier successful recalls. At least one must be available, and the lost share must be at most 0.02. |

## Versions

| Version | Status and unique decision |
|---|---|
| v2 | Twin pairs; 96 experience and 38 new pairs; 5,177 Kenyon-cell features; capacity 256; k=3, inverse-distance weighting; seeds 5101–5103; gate 77/96 seen and 25/38 new per seed. Require a 4-pair lead and positive 95% lower bound after 10,000 game resamples. Built synthetically; no brain run. |
| v3 | Real positions and every legal move; 388 practice and 184 new positions; capacity 512; seeds 6101–6103; gate 96/184 and a 9-position comparator margin. |
| v4 | Audited cached inputs, certificates and the schedule. The numeric comparison rule (`pairGate`) scores expected correct choices. Use 21,054 rows and capacity 2,048. The 9-position target was smaller than the estimated detectable difference of 26.9–52.7 positions, so the study was exploratory. |
| v5–v7 | Practice/test partitions, frozen key selection, retention probes and capture-choice variants. The [report](../../../research/reports/engineered-memory-test/README.md) owns their results and exact versions. |
| v8 (latest) | 750 practice positions give 2,509 checked captures, 991 safe and 1,518 unsafe. Exclude 21 king captures with unknown outcomes. Compare a full store with smaller and shuffled stores, using three neighbours, capacity 4,096 and seeds 6101–6103. Tests using every legal move or a piece-value rule sit outside the v8 pass rule. |

## Current conditions and cutoff

[Eyes v2](../chess-input/eyes.md) draws the board and candidate move for an 8-step read-only simulation. The store saves the centred activity and the verified outcome. It uses Euclidean distance, three nearest entries, `1/distance` weighting, exact-match replacement and capacity 4,096. The graph, raw image, random features, shuffled outcomes and no-memory conditions receive the same experience tape.

For v8, exclude boards whose piece placement repeats practice or any v4 through v7 test board. Hash the remaining test IDs, `freshTest`, before the first brain pass. Check the split, proofs, records and shuffle before running the fixed `judgeV8` rule. The separate piece-value comparison uses P=1, N=3, B=3, R=5 and Q=9. Confirmation needs disjoint games and a new registration.

## Files and command

- v2: `.codebase/src/neural-learning/kc-episodic-memory-v2.mjs`, `engineered-memory-task-v2.mjs`, `run-engineered-memory-test-v2.mjs`, and paused `python actions/engineered-memory-test-v2-step.json`.
- v3: `engineered-memory-task-v3.mjs`, `run-engineered-memory-test-v3.mjs`, and paused `python actions/engineered-memory-test-v3-step.json`.
- v8: [task and decision rule](../../../.codebase/src/neural-learning/engineered-memory-task-v8.mjs), [original runner](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/.codebase/scripts/neural-learning/run-engineered-memory-test-v8.mjs), and [original auditor](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/.codebase/scripts/neural-learning/audit-engineered-memory-test-v8.mjs). Its worker reused v7.

After approval only: set the selected registration's `"paused"` to `false`, then run `fly.cmd --config "python actions/<registration>.json" plan <name>` and `start <name>`. Never infer approval from a passing synthetic test.

## Limits

The store can do the choosing. A pass would show only that this disclosed retrieval rule helps on its registered unfamiliar-board task. It would not show learning inside the fly, wiring-specific causation, biological realism, transfer across unrelated concepts, or reasoning. Keep raw outputs and numeric results in the owning report.
