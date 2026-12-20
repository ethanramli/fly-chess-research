# Does reading only the fly's visual Kenyon cells give the fly an edge over the control wirings?

Volume 3 (*Can a Fly Play Chess?*, reasoning), chapters 4 and 5, process. **Status 2026-12-20 12:44:** done. Reading **no edge**: read at its 423 visual Kenyon cells, the fly leads no control wiring by 0.10.

## Result

The reading is **no edge**. Discovery pairs (200 pairs, 68 games), best step per input, reading only the 423 visual columns:

| Kenyon cells read | Seed-37 events | Fly's lead | Seed-38 events | Fly's lead |
| --- | --- | --- | --- | --- |
| Fly | 0.701 | | 0.691 | |
| Shuffled, graph seed 1 | 0.613 | +0.088 | 0.642 | +0.049 |
| Shuffled, graph seed 2 | 0.706 | −0.005 | 0.735 | −0.044 |
| Shuffled, graph seed 3 | 0.632 | +0.069 | 0.652 | +0.039 |
| Eyes straight to Kenyon cells | 0.691 | +0.010 | 0.676 | +0.015 |

- **Reading fewer cells costs the fly more than it costs the controls.** The fly drops from 0.750 to 0.701 (seed-37 events) and from 0.730 to 0.691 (seed-38 events) against reading all 5,177 cells ([rival checks](../rival-checks/README.md)). The 4,754 other cells carry little of the twin difference, but they still help the learner.
- **423 cells of a shuffled wiring do about as well as the fly's 423 visual cells.** The leads run from −0.044 to +0.088, and the best is against graph seed 1, which the other two seeds do not repeat.

Run: `runs/visual-kenyon-2026-12-20` (`summary.json`, `records.jsonl`, `visual-columns.json`).

## Versions

| Version | Date | Change |
| --- | --- | --- |
| 1 | 2026-12-20 | Rules written before the check. |

## Why this check

In the fly's wiring, the eye reaches the Kenyon cells almost only through the two visual types, γd (`KCg-d`, 295 cells) and α/βp (`KCab-p`, 128 cells). Together they are 423 of the 5,177 Kenyon cells (8.2%). In the [threshold check](../threshold-check/README.md)'s 60 pairs at the pinned setting, they carry 87% of the twin difference, and 95% of the 200 cells with the largest twin difference are of these types. In the shuffled wiring they carry 4%, about their share. This matches the fly: only these Kenyon cells take visual input, and visual memory needs γd cells ([Vogt et al. 2016](https://elifesciences.org/articles/14009)).

Every memory and learner so far read all 5,177 cells. In the fly that means 423 cells with the board and 4,754 that barely change. In the shuffled wiring all 5,177 carry a random view of the eye. So reading all columns may hide a fly edge. Phase A requires every wiring to be read at the same columns, and that still holds when the columns are the fly's 423 visual cells. In the control wirings, those columns are ordinary cells.

**Selection risk, stated before the check:** the idea came from looking at where the twin difference sits in 60 development pairs from both halves. Scoring on discovery pairs only does not remove that. The locked pairs, still sealed, are the safeguard.

## Method

The columns are the Kenyon cells whose FlyWire v2.1.0 type (`cell_type`, else `hemibrain_type`) is `KCg-d` or `KCab-p`, as positions in the sorted Kenyon list that every cache uses (`visual-columns.json`, 423 columns).

The simple learner of the [first-wrong-step check](../dense-memory/README.md#first-wrong-step-outcome) (`raw_learner.py --width 5177 --columns visual-columns.json`) replays one fly memory's teaching events and is scored on **discovery pairs only**. The step size is chosen per input from 1e-4, 1e-3 and 1e-2.

| Events | Kenyon cells read, at the 423 visual columns |
| --- | --- |
| dense memory fly arm, seed 37, gaze | fly; shuffled graph seeds 1, 2 and 3; eyes straight to Kenyon cells |
| [rival checks](../rival-checks/README.md) fly arm, seed 38, gaze | the same five |

## Readings (fixed before the check)

| Reading | Rule | Next step |
| --- | --- | --- |
| **Visual cells give the fly an edge** | With both event sets, the fly leads every shuffled seed and the eyes-straight wiring by 0.10 or more | Build memory version B88, which reads only these columns, with matched controls. Tune it on discovery pairs as B87 was, then run every Phase A arm on development pairs. |
| **No edge** | Any lead under 0.10 | Reading the visual cells is ruled out as a fix. Together with the rival checks, the stop report follows. |

## Focused Science Review

- **Fairness:** the same 423 columns, events, learner and step choice for every wiring. No column is chosen per wiring.
- **Biology:** the column choice comes from cell-type annotations, not from chess data. The 87% figure that suggested it is reported as the reason.
- **No test weakened:** Phase A's comparators, view and margin are unchanged; this is a candidate model version.
- **Limits:** a learner, not a memory, so a lead here is a reason to build B88, not a result.

Verdict: ready to run.

## Result Science Review

- **Claim settled:** reading only the visual Kenyon cells does not give the fly the 0.10 lead Phase A needs, under either event set or any control wiring. B88 is not built.
- **Validity:** the same columns, events, learner and step choice for every wiring, chosen on discovery pairs only. The all-column learner reproduced earlier outputs row for row, so the `--columns` change did not move the baseline.
- **Selection:** the idea was chosen after seeing where the twin difference sits, which could only have flattered the fly. It did not help.
- **Limits:** a learner, not a memory, and the gaze view only. The Eyes v2 view is tested in the rival checks.

Verdict: the reading stands. Reading the visual cells is ruled out as a fix.

[Reports](../README.md)
