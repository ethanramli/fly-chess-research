# Does a firing threshold let the fly's wiring carry a one-square edit better than a random wiring?

Volume 3 (*Can a Fly Play Chess?*, reasoning), chapters 4 and 5, process. **Status 2026-12-20 08:39:** done. Reading **the drive blurs the edit, but no fly edge**: one threshold setting lifts the fly's ratio 2.6 times, but the control wirings keep the edit 2 to 12 times better under every setting where the fly's cells vary.

## Result

The reading is **the drive blurs the edit, but no fly edge**. The pinned rows reproduce the [Kenyon shrink](../kenyon-shrink/README.md) ratios exactly (0.0207, 0.1447 and 0.1287). Each cell is the twin-to-unrelated ratio; the share of active Kenyon cells is in brackets.

| Setting | Fly | Eyes straight to Kenyon cells | Shuffled wiring |
| --- | --- | --- | --- |
| pinned | 0.0207 (1.000) | 0.1447 (1.000) | 0.1287 (1.000) |
| zero | 0.0302 (0.152) | 0.1447 (0.822) | 0.1748 (0.595) |
| active-0.25 | 0.0302 (0.151) | 0.1455 (0.221) | 0.1987 (0.236) |
| active-0.1 | 0.0261 (0.103) | 0.1331 (0.088) | 0.1290 (0.094) |
| active-0.05 | 0.0111 (0.049) | 0.1363 (0.045) | 0.1317 (0.047) |
| adaptive-0.5 | 0.0222 (1.000) | 0.1372 (0.571) | 0.1276 (0.992) |
| **adaptive-1** | **0.0545 (0.097)** | 0.2275 (0.132) | 0.1108 (0.336) |
| adaptive-2 | none vary (0.023) | 0.0720 (0.011) | 0.0000 (0.074) |

60 pairs, one per game. Under adaptive-2 no fly Kenyon cell varies across boards, so no ratio exists. Under adaptive-1, only 229 of the fly's Kenyon cells vary, against 4,358 and 1,565 for the controls.

- **The constant drive does blur the edit, a little.** Per-cell thresholds at each cell's mean activity (adaptive-1) lift the fly's ratio from 0.0207 to 0.0545, past the twofold bar.
- **The fly's wiring stays far behind under every setting where its cells vary.** At matched sparsity (active-0.1 and active-0.05) the controls keep the edit 5 to 12 times better. Under adaptive-1, the fly's ratio is half the shuffled wiring's.
- **Most of the fly's Kenyon cells barely respond to the eye.** With no constant drive, 15% are active; under the sparser settings only a few hundred vary from board to board. The real wiring sends little board-specific visual signal to the Kenyon cells, which fits the fly's mushroom body taking mostly smell input.

Calibration: the 25% target is reached for the controls, but the fly settles at zero drive (15%), because any positive shared drive turns every cell on. Run: `runs/threshold-check-2026-12-20` (`summary.json`, `records.jsonl`). The measure step first stopped on settings where fewer than 256 cells vary; it now reports the tie share as undefined there and otherwise uses `shrink_measure.py`'s formulas unchanged.

## Versions

| Version | Date | Change |
| --- | --- | --- |
| 1 | 2026-12-20 08:20 | Rules written before the check. |
| 2 | 2026-12-20 08:28 | The search range for the shared drive was [−0.01, +0.01]. With eyes wired straight to the Kenyon cells, 77% of them stayed active at −0.01, so that wiring could not reach the targets and the comparison was not matched. The range is now [−10, +0.01], with 40 halvings; a target that is still not reached stops the run. Version 1 was stopped before any ratio was computed; its partial output is kept in `v1-stopped`. |

## Why this check

The [dense memory](../dense-memory/README.md) test ended **Not ahead**: the fly's Kenyon cells did no better than the two control wirings. Its first-wrong-step check found no fly edge in the code either. A simple learner given the fly memory's own teaching events scored 0.750 on discovery pairs reading the fly's Kenyon cells and 0.745 reading the shuffled wiring's.

The simulation gives every cell a constant drive of +0.01 (`SparseTrainer`, `trainer.mjs`). That drive, not the eye input, is why every Kenyon cell is active on every board ([Kenyon shrink](../kenyon-shrink/README.md)). With no constant drive, about 14–18% of the fly's Kenyon cells are active. Real Kenyon cells fire sparsely because they have high thresholds. The shrink grid changed steps, input strength and normalisation, but never the drive. This check tests whether a threshold lets the real wiring keep the edit better than the controls.

## Method

`threshold_grid.mjs` runs the 60 pairs of the shrink grid (one pair per game, gaze view, 8 steps, row normalisation) under each setting below. It runs the real wiring and both Phase A control wirings (graph seed 1), with the same settings for all three. Thresholds are set on 20 calibration pairs from the next 20 games, never on measured boards.

| Setting | Constant drive on every cell |
| --- | --- |
| pinned | +0.01, as in every earlier run |
| zero | 0 |
| active-0.25, active-0.1, active-0.05 | one shared value, found by bisection in [−10, +0.01] so that at most that share of Kenyon cells is active on the calibration boards |
| adaptive-0.5, adaptive-1, adaptive-2 | +0.01 minus 0.5, 1 or 2 times the cell's mean final activity on the calibration boards at the pinned drive |

`shrink_measure.py`'s measure gives, for each setting and wiring, the twin-to-unrelated distance ratio in standardised Kenyon space, the share of pairs whose top-256 cells tie, and the share of active Kenyon cells.

The pinned setting must reproduce the shrink grid exactly (smoke check: maximum difference 0.0 on the first two pairs).

## Readings (fixed before the check)

- **The drive blurs the edit:** some non-pinned setting raises the fly's ratio to at least twice its pinned ratio.
- **A fly edge appears:** under some setting, the fly's ratio is at least the ratio of both control wirings under the same setting, and at least twice its pinned ratio.

| Reading | Next step |
| --- | --- |
| A fly edge appears | Make that setting a new model version. Rebuild the Kenyon caches of the training boards and all development twins for the fly and both control wirings. Repeat the first-wrong-step learner check on discovery pairs. If the fly leads both controls by 0.10 or more there, run the dense memory arms under it. |
| The drive blurs the edit, but no fly edge | The drive is not what removes the fly's edge. Go on to the remaining rival explanations: other shuffled-graph seeds and the Eyes v2 view. |
| Neither | Same as above. |

Any positive shared drive turns every cell on, so a target above the zero-drive share settles at zero drive; the measured share is reported. The ratio is a distance measure on 60 pairs, not a pair accuracy. It decides only what to build next.

## Focused Science Review

- **Fairness:** every setting is applied the same way to all three wirings, and thresholds are calibrated per wiring on boards outside the measured set. No locked pair or confirmation result is used.
- **Biology:** a high firing threshold is how real Kenyon cells stay sparse. The constant +0.01 drive is a modelling default from the supervised-baselines trainer, not a measured property.
- **Rival reading:** a setting could raise the ratio by silencing cells that carry board-wide features, without adding chess information. The learner check that follows any fly edge is what tests usefulness.
- **Limits:** 60 pairs, one graph seed per control and one view.

Verdict: ready to run.

## Result Science Review

- **Claim settled:** no constant drive or threshold among the eight tried gives the fly's wiring a twin-to-unrelated ratio at or above either control's. The fixed next step applies: test the remaining rival explanations.
- **Validity:** the pinned rows match the earlier grid exactly, thresholds were set on calibration boards outside the measured 60, and every setting was applied the same way to all three wirings. Version 1 was stopped before any ratio existed, for a range defect, and is kept.
- **Reach:** the ratio is a distance on 60 pairs. A [learner check](../dense-memory/README.md#first-wrong-step-outcome) on the pinned setting found the fly's cells as readable as the shuffled wiring's despite a sixfold ratio gap, so a ratio gap does not mean a learner gap. It does mean no setting here gives the fly a lead.
- **Limits:** graph seed 1 for both controls, gaze view only.

Verdict: the reading stands. Proceed to the other shuffled-graph seeds and the Eyes v2 view.

[Reports](../README.md)
