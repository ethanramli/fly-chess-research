# Puzzle lessons and training

These modules prepare verified puzzle experiences, deliver them under a registered rule, and save enough evidence to resume or replay each choice. The [puzzle plans](../../../documentation/design/puzzle-learning/README.md) describe the experiments.

| Code | What it does |
| --- | --- |
| [Puzzle round](puzzle-round.mjs) | Run a single task with separately checked feedback and record the result. |
| [Source history](lichess-history.mjs) and [capture lesson](lichess-capture-lesson.mjs) | Bind each source board and move to its history and certificate. |
| [Lesson panel](lichess-curriculum-panel.mjs) and [training block](lichess-curriculum-block.mjs) | Build practice or read-only panels and run bounded blocks of lessons. |
| [Condition matrix](lichess-curriculum-matrix.mjs) and [stage audit](lichess-curriculum-stage-audit.mjs) | Match the controls' schedules and replay the recorded lineages. |
| [Plasticity assay coordinator](plasticity-mechanism-assay.mjs) | Apply the planned controls, validate each receipt, enforce budgets and resume from the last saved state. |
| [Candidate observation](record-neuron-candidates.mjs) | Read eye-driven activity and verify that the board and learning state stayed fixed. |

Use the [runners](../../scripts/puzzle-learning/README.md) and the exact registration for software entry points. [Source guide](../README.md) · [Checks](../../tests/puzzle-learning/README.md)
