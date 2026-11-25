# Puzzle practice runners

This folder holds the record-only fixture and the registered chess task runners, evaluators and audits. The [puzzle plans](../../../documentation/design/puzzle-learning/README.md) specify data, controls and cutoffs.

| Tool | Use |
| --- | --- |
| [Puzzle round](puzzle-round.mjs) | Exercise verification and record a feedback receipt. Start with `npm run puzzle:round` and the [fixture guide](../../../documentation/design/puzzle-learning/record-only-round.md). |
| [Capture-retention trainer](train-capture-retention-assay.mjs) and [audit](audit-capture-retention-assay.mjs) | Apply the registered task and compare the saved conditions. |
| [Correction-and-preservation trainer](train-correction-preservation-v2.mjs) and [audit](audit-correction-preservation-v2.mjs) | Check whether the correction leaves earlier choices intact. |
| [Multi-context trainer](train-multi-context-stability.mjs) and [audit](audit-multi-context-stability.mjs) | Check acquisition and interference across contexts. |
| [Latest retained matrix runner](run-lichess-curriculum-matrix-v6.mjs), [runtime factory](lichess-stage1-runtime-factory-v8.mjs) and [acceptance evaluator](lichess-stage1-acceptance-evaluator-v4.mjs) | Use the exact versions named in the task registration. |
| [First-stage retention probe](stage1-retention-probe.mjs) | Diagnose a persisted checkpoint without changing it. |

Read the plan and [approval state](../../../documentation/current-status.md) before running a registered experiment. [Python actions](../../../python%20actions/README.md) · [Scripts](../README.md)
