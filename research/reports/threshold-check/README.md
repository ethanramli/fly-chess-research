# Does a firing threshold let the fly's wiring carry a one-square edit better than a random wiring?

Volume 3 (*Can a Fly Play Chess?*, reasoning), chapters 4 and 5, process. **Status 2026-12-20 08:20:** rules self-approved; the check is running.

## Result

Not run yet.

## Versions

| Version | Date | Change |
| --- | --- | --- |
| 1 | 2026-12-20 | Rules written before the check. |

## Why this check

The [dense memory](../dense-memory/README.md) test ended **Not ahead**: the fly's Kenyon cells did no better than the two control wirings. Its first-wrong-step check found no fly edge in the code either. A simple learner given the fly memory's own teaching events scored 0.750 on discovery pairs reading the fly's Kenyon cells and 0.745 reading the shuffled wiring's.

The simulation gives every cell a constant drive of +0.01 (`SparseTrainer`, `trainer.mjs`). That drive, not the eye input, is why every Kenyon cell is active on every board ([Kenyon shrink](../kenyon-shrink/README.md)). With no constant drive, about 14–18% of the fly's Kenyon cells are active. Real Kenyon cells fire sparsely because they have high thresholds. The shrink grid changed steps, input strength and normalisation, but never the drive. This check tests whether a threshold lets the real wiring keep the edit better than the controls.

## Method

`threshold_grid.mjs` runs the 60 pairs of the shrink grid (one pair per game, gaze view, 8 steps, row normalisation) under each setting below. It runs the real wiring and both Phase A control wirings (graph seed 1), with the same settings for all three. Thresholds are set on 20 calibration pairs from the next 20 games, never on measured boards.

| Setting | Constant drive on every cell |
| --- | --- |
| pinned | +0.01, as in every earlier run |
| zero | 0 |
| active-0.25, active-0.1, active-0.05 | one shared value, found by bisection in [−0.01, +0.01] so that at most that share of Kenyon cells is active on the calibration boards |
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

The ratio is a distance measure on 60 pairs, not a pair accuracy. It decides only what to build next.

## Focused Science Review

- **Fairness:** every setting is applied the same way to all three wirings, and thresholds are calibrated per wiring on boards outside the measured set. No locked pair or confirmation result is used.
- **Biology:** a high firing threshold is how real Kenyon cells stay sparse. The constant +0.01 drive is a modelling default from the supervised-baselines trainer, not a measured property.
- **Rival reading:** a setting could raise the ratio by silencing cells that carry board-wide features, without adding chess information. The learner check that follows any fly edge is what tests usefulness.
- **Limits:** 60 pairs, one graph seed per control and one view.

Verdict: ready to run.

[Reports](../README.md)
