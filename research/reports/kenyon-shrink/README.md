# Why does a one-square edit shrink on its way to the Kenyon cells?

Volume 3 (*Can a Fly Play Chess?*, reasoning), chapter 4, process. **Status 2026-12-19 21:55:** rules self-approved; waiting for a free CPU.

## Result

Not run yet.

## Versions

| Version | Date | Change | Approval |
| --- | --- | --- | --- |
| Rules | 2026-12-19 21:55 | Settings, measures and branches below, written before any grid row was computed. | Self-approved by Claude (researcher away) after a focused Science Review (below). |

## Question

The [relationship trace](../relationship-trace/README.md) found that a one-square edit is 11–13% of the difference between unrelated boards at the eye, measured with each cell scaled by its spread over boards. At the Kenyon cells it is 1.4–1.8%. The 256-cell code then ties for both boards in 29% of gaze pairs. This check asks which part of the simulation causes the shrink. It is a diagnosis. It changes no model, and any setting that helps would need a new version with matched controls.

The simulation is a leaky rate model of the full wiring (`SparseTrainer`). It starts from zero, holds the eye input as a fixed drive and runs 8 steps. Each cell's input strengths are scaled so they sum to the same total ("row" normalisation), so each cell takes a weighted average of its inputs.

## Explanations and settings

| Explanation | Setting that tests it |
| --- | --- |
| Too few steps: the local signal has not yet reached the Kenyon cells | 16 and 32 steps |
| Saturation: strongly driven cells flatten differences | Eye input × 0.25 |
| Input too weak: the edit's drive fades before it arrives | Eye input × 4 |
| Row averaging: every cell averages its inputs, so local detail dilutes at each layer | "global" normalisation, one shared scale for all cells |
| The wiring itself: the path from eye to Kenyon cells pools many squares | None of the above changes the shrink |

The full grid runs steps 8, 16 and 32 with input × 0.25, 1 and 4 under row normalisation, plus global normalisation at 8 steps and input × 1. That is 10 settings. Every other setting matches the pinned simulation (`seed: 47`, saturation 10, recurrent scale 0.9).

## Data

One twin pair from each of the first 60 games of the development pairs (`pairs-dev-all.jsonl`, the relationship trace's test pairs), in file order. Gaze view only. The good and bad boards of each pair run under every setting. No locked set is used.

## Measures

1. **Shrink ratio (main):** each cell is scaled by its spread over the 120 boards of that setting. The ratio is the median distance between a pair's two boards divided by the median distance between good boards of neighbouring pairs, which come from different games. At 8 steps under row normalisation this should land near the trace's 1.8%.
2. **Tie share:** share of pairs whose two boards keep the same 256 cells after scaling.
3. **Active share:** share of Kenyon cells above 0.

## Branches (fixed before the run)

Against the pinned setting (8 steps, input × 1, row):

- **Too few steps:** the ratio at 32 steps is at least twice the pinned ratio.
- **Saturation:** the ratio at input × 0.25 is at least twice the pinned ratio.
- **Input too weak:** the ratio at input × 4 is at least twice the pinned ratio.
- **Row averaging:** the ratio under global normalisation is at least twice the pinned ratio.
- **Wiring:** none of the above.

More than one branch can hold. **Inconclusive:** the pinned ratio falls outside 0.009 to 0.036, half to twice the trace's 1.8%. That would mean the 60-pair sample does not reproduce the trace.

## Science Review (focused, before the run)

- **Claim at risk:** "the fly's wiring blurs local detail." A setting could raise the ratio by adding noise that differs between the two boards rather than chess detail. The simulation is deterministic, so both boards of a pair get the same noise-free run, and the ratio compares two boards of the same game with boards of different games under the same setting.
- **Scale of the sample:** 60 games give a stable median for a ratio but no fine comparison. The twofold bar is set wide for that reason.
- **What it cannot say:** a higher ratio does not mean the memory would learn the relationship. That needs a new version, its matched controls and the twin test.
- **Same pairs as the trace:** these pairs come from the trace's test set and were seen there. The check is a diagnosis, so reuse is acceptable, and the pilot's scores do not use it.

Verdict: ready to run.

## Code

- [Grid runner](../../../.codebase/scripts/reasoning/shrink_grid.mjs)
- [Measures](../../../.codebase/scripts/reasoning/shrink_measure.py)

[Reports](../README.md)
