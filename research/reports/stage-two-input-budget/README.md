# The new input needed a separate budget to keep the old signals

## Result

The first Stage 2 input squeezed new signals into the old 128-cell limit. Across 142 training moves it kept about 43% of the cells and their input currents on average and about 34% in the worst case. Giving the new signals a separate budget kept every earlier cell and current on 142/142 moves, or 100% of cases. This software check used a synthetic cell map. Learning and retention on the full model remain open.

## Versions

| Version | What changed | Mean cells | Result |
| --- | --- | ---: | --- |
| Existing input | Sent the old facts only. | 117.099 | Reference for the comparisons. |
| Shared budget | Added new features under the existing cap. | 128.000 | Mean share of old assignments kept 0.427, minimum 0.342. Mean share of all assignments dropped 0.598, about 60%. |
| Separate budget | Kept the old input intact and added up to 64 cells with 96 total current. | 181.099 | Every move kept its old input. The added 64-cell budget was full on every test move. |

## What was tested

The scripts replayed 142 moves from earlier training boards against a synthetic 3 by 1,000 cell map. The original cue tests compared token lists and passed 20/20 cases. The revised tests checked the stimulation itself and passed 23/23 cue tests. The deterministic proof tools passed 92/92 search and feedback tests, including 24 tests on the revised tools. The stratum checks passed 16/16 and the pair checks passed 9/9.

## What went wrong

- Matching token lists did not detect that the same tokens reached different cells after the cap was applied. The revised check compared the exact cells and currents.
- The earlier proof checker used a 2,000 ms wall clock budget. A busy machine could change which answers stayed unknown. The revised checker stops on a deterministic node budget and records time separately.
- The extra 64 cells were a trial budget for the software check. The source record did not establish the right budget for a biological model.

## Files

- [Stage 2 preparation plan](../../../documentation/design/puzzle-learning/stage2-prep-2026-10-29/README.md)
- Raw results: [first budget](../../../archive/early-development/research/reports/stage2-cue-v3-budget-2026-10-29/budget-results.json) and [separate budget](../../../archive/early-development/research/reports/stage2-cue-v3-budget-2026-10-29/budget-v3-fixed-results.json)
- [Earlier cue code at the baseline tag](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/.codebase/src/chess-input/public-attack-map-cue-v3.mjs)
