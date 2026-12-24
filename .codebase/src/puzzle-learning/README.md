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
| [Twin pairs](twin-pair-generator-v1.mjs), [twin search](twin-pair-search-v1.mjs) and [twin kinds](twin-kind-v1.mjs) | Build certified twin boards where one capture is safe on one board and unsafe on the other, and sort each pair into the familiar kind or one of the five new Phase A kinds. |
| [Quiet kinds](quiet-kind-v1.mjs) | Sort a Phase B quiet-move twin pair into the ordinary kind or one of the protocol's five new kinds. |
| [Phase pairs](phase-pairs-v1.mjs) | Build one certified twin pair for any Phase B, C1 or C2 set, with piece counts kept balanced between the good and bad boards. |

Use the [runners](../../scripts/puzzle-learning/README.md) and the exact registration for software entry points. [Source guide](../README.md) · [Checks](../../tests/puzzle-learning/README.md)
