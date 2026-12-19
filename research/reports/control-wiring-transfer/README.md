# Does the fly's wiring beat Phase A's control wirings when a learner is taught by the fly's feedback?

Volume 3 (*Can a Fly Play Chess?*, reasoning), chapter 4, process. **Status 2026-12-19 23:10:** rules self-approved; control caches being built.

## Result

Not run yet.

## Versions

| Version | Date | Change | Approval |
| --- | --- | --- | --- |
| Rules | 2026-12-19 23:10 | Inputs, learner, readings below, written before any control cache row was used. | Self-approved by Claude (researcher away) after a focused Science Review (below). |

## Question

The [transfer check](../transfer-check/README.md) found that a logistic learner on the fly's dense Kenyon cells, given only the fly's own feedback, prefers the safe twin in 0.749 of development pairs and 0.879 of equal-count pairs. Phase A requires the fly to beat every comparator by 6 of 60 pairs (0.10), including eyes wired straight to the Kenyon cells and a shuffled connectome ([comparator design](../../../documentation/design/research-goals/phase-a-comparators.md)). A random nonlinear projection of the eye could give the same advantage. This check gives the same learner the same teaching events on each control wiring's Kenyon cells.

## Inputs

- **Control caches:** the gaze-view Kenyon cells of every row of the training boards (`boards-train-1201-1600-gaze`, 27,764 rows) and of the pilot's twin boards (29,098 rows), rebuilt under each control wiring (graph seed 1) with [build_control_cache.mjs](../../../.codebase/scripts/reasoning/build_control_cache.mjs). The pinned simulation and view are unchanged. A built row was checked against the control-wiring readout's trace for the same board and move: identical.
- **Teaching events:** the 79,908 unskipped events of the pilot's landing arm, the same file the transfer check used.
- **Learner:** [raw_learner.py](../../../.codebase/scripts/reasoning/raw_learner.py) on dense Kenyon cells, step sizes 1e-4, 1e-3 and 1e-2, plus the centred variant for reference.

## Readings (fixed before the run)

The main comparison uses step size 1e-3, the transfer check's best for the real wiring, fixed now. For each control: real minus control by paired game bootstrap (10,000 resamples, seed 20261219) on all 428 pairs.

- **Fly ahead:** the lead is at least 0.10 with a lower limit above 0, against both controls. Next step: build the dense-Kenyon memory version and its matched arms.
- **Ahead but short:** the lower limit is above 0 against both controls, but a lead is under 0.10. Phase A's margin is then unlikely with this input. Next step: test on equal-count and new-kind pairs before building.
- **Control matches or wins:** against either control, the lead's lower limit is at or below 0. Phase A is then predicted to fail on that comparator. Next step: repeat with graph seed 2 before any stop report.
- **Inconclusive:** a control cache does not have the source folder's row count, or a learner fails to run.

The equal-count pairs and the other step sizes are reported beside the reading and do not change it.

## Focused Science Review

- **Claim at risk:** "the fly's wiring carries the relationship better than a random wiring." The learner and events are identical across wirings, so only the Kenyon cells differ. The step size is fixed from the real wiring, which, if anything, favours the fly.
- **Matched teaching, not matched choices:** in Phase A each arm makes its own choices and gets feedback on them. Here all wirings see the fly's events. This isolates the input. A control arm making its own choices could do better or worse.
- **One draw per control:** a "control matches or wins" reading is repeated on a second draw before it can support a stop.
- **Not Phase A:** development pairs, one seed, a stand-in learner. The reading chooses the next build; it makes no Phase A claim.

Verdict: ready to run.

[Reports](../README.md)
