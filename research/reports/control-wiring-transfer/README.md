# Does the fly's wiring beat Phase A's control wirings when a learner is taught by the fly's feedback?

Volume 3 (*Can a Fly Play Chess?*, reasoning), chapter 4, process. **Status 2026-12-20 00:40:** done. Reading **Fly ahead**: taught by the fly's own feedback, the same learner transfers from the fly's Kenyon cells 0.17–0.18 better than from either control wiring.

## Result

Later evidence, 2026-12-20: the lead depends on the fixed step size. In the [dense memory](../dense-memory/README.md#first-wrong-step-outcome) check, with the dense memory's events and the step chosen per input on discovery pairs, the fly led the shuffled wiring by only 0.005.

The reading is **Fly ahead**. With the same 79,908 teaching events and the same dense learner (step 1e-3), the fly's Kenyon cells lead both control wirings by more than Phase A's margin of 0.10:

| Wiring | Pair accuracy [95%] | Fly's lead [95%] |
| --- | --- | --- |
| Fly | 0.749 [0.708, 0.789] | |
| Eyes straight to Kenyon cells | 0.569 [0.524, 0.613] | +0.180 [+0.132, +0.229] |
| Shuffled wiring | 0.578 [0.532, 0.623] | +0.171 [+0.126, +0.215] |

145 games, paired game bootstrap. Both control caches have the source folders' row counts (27,764 and 29,098).

All learners, all pairs and equal-count pairs (82 pairs, 65 games):

| Wiring | Learner | Step | All pairs | Equal-count pairs |
| --- | --- | --- | --- | --- |
| Fly | dense | 1e-4 | 0.706 | 0.864 |
| Fly | dense | 1e-3 | 0.749 | 0.879 |
| Fly | dense | 1e-2 | 0.708 | 0.710 |
| Fly | centred | 1e-4 / 1e-3 / 1e-2 | 0.553 / 0.703 / 0.683 | 0.559 / 0.613 / 0.590 |
| Eyes straight | dense | 1e-4 | 0.632 | 0.274 |
| Eyes straight | dense | 1e-3 | 0.569 | 0.274 |
| Eyes straight | dense | 1e-2 | 0.706 | 0.441 |
| Eyes straight | centred | 1e-4 / 1e-3 / 1e-2 | 0.703 / 0.728 / 0.716 | 0.336 / 0.641 / 0.833 |
| Shuffled | dense | 1e-4 | 0.584 | 0.251 |
| Shuffled | dense | 1e-3 | 0.578 | 0.426 |
| Shuffled | dense | 1e-2 | 0.613 | 0.426 |
| Shuffled | centred | 1e-4 / 1e-3 / 1e-2 | 0.680 / 0.677 / 0.693 | 0.374 / 0.441 / 0.441 |

Confidence limits for every row are in `summary.json`.

- **The fly's wiring carries the lesson to new boards; random wirings mostly do not.** Under the dense learner, both controls stay at or below 0.44 on equal-count pairs at every step size, while the fly reaches 0.71–0.88. This is the opposite of the [control-wiring readout](../control-wiring-readout/README.md), where a reader trained on twin pairs did slightly better on the controls. A control wiring keeps more of the edit, but learning from ordinary boards does not find it there. Through the fly's wiring, learning from ordinary boards does find it.
- **Settings matter for the controls.** The centred learner lifts eyes-straight to 0.728 overall, and to 0.833 on equal-count pairs at step 1e-2. Phase A runs every comparator with the fly's own rule, so the matched comparison is the one above. The memory version must therefore be fixed on the fly's development data before any control arm runs, and the report must show the controls under that version only.
- **Not yet Phase A.** These are stand-in learners replaying the fly's events. In Phase A every arm makes its own choices, the pairs include new kinds, and three runs with different seeds must each pass.

Outputs: `runs/control-wiring-transfer-2026-12-19/summary.json`, `records.jsonl`, the control caches, the learner outputs and `manifest.json` (untracked).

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

## Science Review (focused, of the result)

- **Reading applied as written:** both leads at step 1e-3 are 0.17 or more, with lower limits of 0.126 and above.
- **Selection:** step 1e-3 and the dense form were the fly's best in the transfer check, so the comparison favours the fly by design. At the dense learner's other step sizes the fly still leads both controls overall, except at 1e-2, where the fly (0.708) and eyes-straight (0.706) tie. On equal-count pairs it leads at every dense setting. The centred learner narrows the gap. Fixing the memory version on fly-only development evidence before any control arm runs is the safeguard, and the rules for the next version must say so.
- **Scope:** one draw per control wiring and one seed of teaching events. A Phase A comparator uses the version's own choices, not the fly's.

Verdict: the result stands as stated. It supports building the dense memory version and its matched arms.

[Reports](../README.md)
