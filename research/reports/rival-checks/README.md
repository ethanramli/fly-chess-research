# Is the fly's missing edge over the shuffled wiring a quirk of one graph seed, one memory seed or one view?

Volume 3 (*Can a Fly Play Chess?*, reasoning), chapters 4 and 5, process. **Status 2026-12-20 08:40:** rules self-approved; the runs started at 08:41.

## Result

Not run yet.

## Versions

| Version | Date | Change |
| --- | --- | --- |
| 1 | 2026-12-20 | Rules written before the runs. |
| 2 | 2026-12-20 12:53 | Added a fourth rival, the learner, with its rules, before any ridge fit was run. |

## Why this check

Phase A needs the fly to lead the shuffled wiring by at least 6 of 60 pairs (0.10). Three results say it cannot here:

- A reader trained on twin pairs reads the fly's Kenyon cells at 0.822 and the shuffled wiring's at 0.876 ([control-wiring readout](../control-wiring-readout/README.md)).
- Given the same teaching events, a simple learner reads them at 0.750 and 0.745 ([dense memory, first wrong step](../dense-memory/README.md#first-wrong-step-outcome)).
- No constant drive or threshold gives the fly's wiring a better twin-to-unrelated ratio ([threshold check](../threshold-check/README.md)).

It already leads the eyes-straight wiring by 0.118, so only the shuffled wiring blocks the bar. These checks test the three rival explanations left: graph seed 1 happened to give a good shuffle, the fly memory's seed-37 events happened to suit the shuffled code, or the landing-square view hides an edge that Eyes v2 would show.

## Runs

| Part | What runs |
| --- | --- |
| Graph seeds | Kenyon caches of the training boards and development twins under the shuffled wiring with graph seeds 2 and 3, gaze view (`build_control_cache.mjs --graph-seed`). |
| Memory seed | The dense memory's fly arm (version B87, the chosen setting `ETA` 0.3 with rest replays) with seed 38, gaze view. |
| View | The same fly arm with seed 37 on Eyes v2, and Kenyon caches of the Eyes v2 boards under the shuffled wiring, graph seed 1. |

Then the simple learner of the first-wrong-step check (`raw_learner.py --width 5177`), replaying each fly arm's own events, scored on **discovery pairs only**, with the step size chosen per input from 1e-4, 1e-3 and 1e-2:

| Events | Kenyon cells read |
| --- | --- |
| fly arm, seed 37, gaze (existing) | fly; shuffled seeds 2 and 3 (seed 1 is already 0.745) |
| fly arm, seed 38, gaze | fly; shuffled seeds 1, 2 and 3 |
| fly arm, seed 37, Eyes v2 | fly; shuffled seed 1 |

The fly's lead is its accuracy minus the shuffled wiring's, on the same events.

## Readings (fixed before the runs)

| Rival | Ruled out when | If not ruled out |
| --- | --- | --- |
| Graph seed | With seed-37 events, the fly leads shuffled seeds 2 and 3 each by less than 0.10 | Report graph seed 1 as unrepresentative. Phase A keeps its fixed comparator, so this cannot produce a pass, but the stop report must say so. |
| Memory seed | With seed-38 events, the fly leads every shuffled seed by less than 0.10 | Run every Phase A arm of the dense memory with seed 38 on development pairs. |
| View | With Eyes v2 events, the fly leads shuffled seed 1 by less than 0.10 | Run every Phase A arm of the dense memory on Eyes v2 on development pairs. |

If all three are ruled out, write the stop report: Phase A cannot pass on development evidence because the fly's Kenyon code is no more useful than a shuffled wiring's, under every memory version, code width, simulation setting and threshold tried. No locked pair is opened.

## Learner cross-check (version 2, written before it ran)

Every learner result so far comes from one online logistic learner (`raw_learner.py`). A fourth rival is that this learner happens to read the shuffled wiring well. `ridge_check.py` fits a different learner on the same events: ridge regression, solved in closed form on each distinct taught move. The target is the share of that move's events with positive feedback, the weight is the move's event count, and each cell is scaled by its mean and spread over the taught moves. The ridge strength is chosen per input on discovery pairs from 10, 100, 1,000 and 10,000. It reads all 5,177 cells of the fly and of shuffled graph seeds 1, 2 and 3, with the seed-37 and seed-38 gaze events, and is scored on discovery pairs.

**Ruled out when** the fly leads every shuffled seed by less than 0.10 with both event sets. Otherwise this learner finds a fly edge the first did not, and the dense memory arms are rerun before any stop report.

## Focused Science Review

- **Fairness:** the shuffled caches use the same builder, simulation and boards as the seed-1 cache. The smoke check reproduced the seed-1 cache exactly with default options. The learner sees identical events for the fly and each control.
- **No test weakened:** the Phase A comparator stays graph seed 1 and the landing-square view. These runs only decide whether the stop is a general result or a quirk.
- **Discovery pairs only:** confirmation pairs were spent on the dense memory test and are not used again.
- **Limits:** the learner is a stand-in for any memory. The dense memory itself scored below it (0.681 against 0.750 on discovery pairs), so a memory-level lead is not expected where the learner shows none.

Verdict: ready to run.

[Reports](../README.md)
