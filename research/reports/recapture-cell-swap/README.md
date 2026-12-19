# Does the trained memory use the cells that tell the twins apart?

Volume 3 (*Can a Fly Play Chess?*, reasoning), chapters 4 and 5, from a signal to a cause. **Status 2026-12-19 18:00:** rules written and self-approved; waits for the Phase A pilot's trained store.

## Result

Not run yet.

## Versions

| Version | Date | Change | Approval |
| --- | --- | --- | --- |
| Rules | 2026-12-19 | Design, controls, cutoffs and branches below. | Self-approved by Claude (researcher away) after a focused Science Review (below). |

## Question

The [Phase A pilot](../phase-a-pilot/README.md) asks whether the trained memory scores a capture higher on the safe twin than on the unsafe one. A higher score could come from cells that track the recapture, or from anything else that differs between the boards. This test asks: if the Kenyon cells that separate the twins are swapped between the two boards, does the preference shrink more than when other cells of the same activity are swapped?

## When it runs

Only if the pilot's landing-view arm leads the no-feedback arm with a positive lower limit (pilot branches go or weak). Without learning there is nothing to explain.

## Design

1. **Split.** Development twin-pair games are split by a fixed hash of the game id ([discover_cells.py](../../../.codebase/scripts/reasoning/discover_cells.py)). The cell set is chosen on discovery games only. The swap runs on confirmation games only.
2. **Cell set.** The 32 cells whose membership in the move's 256-cell code most often differs between the safe and the unsafe board, counted on discovery pairs.
3. **Swap.** For each confirmation pair, the 32 cells' activity in the move's row is exchanged between the two boards; each board's code is rebuilt and the move rescored with the frozen landing-view store ([intervene_kc.py](../../../.codebase/scripts/reasoning/intervene_kc.py)).
4. **Sham.** The same swap on 32 other cells drawn from the same activity deciles.
5. **Restore.** The original rows are rescored and must equal the baseline exactly.

Unit: the game. Effect: per game, the mean change in (safe score − unsafe score) under the real swap minus the same under the sham. Game-level bootstrap, 10,000 resamples, seed 20261219.

## Branches (fixed before the run)

| Branch | Rule |
| --- | --- |
| Used | Real minus sham below 0 with the 95% upper limit below 0, and the real swap flips the preference on a larger share of pairs than the sham. |
| Not shown | Upper limit at or above 0. Redundancy, an ineffective swap or no use all remain possible. |
| Inconclusive | Restore not exact, fewer than 30 confirmation games, or the discovery set has fewer than 30 pairs. |

## Focused Science Review

- **Claim at risk:** "the memory uses the cells that separate the twins." The sham rules out "any swap of this size hurts"; matching by activity decile rules out "busy cells matter more".
- **Circularity:** the cells are chosen from code differences, not from the store's scores, and on games the swap never sees.
- **Machinery only:** swapping a whole row would only show that the scorer reads its input. Swapping 32 of 5,177 cells keeps the rest of each board, so a change shows those cells matter to this store.
- **Specificity gap:** irrelevant twins are not swapped here. A used result says these cells matter for these pairs, not that they matter only for recapture.
- **Strongest sentence it can support:** "On confirmation games, exchanging 32 discovery-chosen Kenyon cells between twin boards reduced the trained memory's safe-board preference by X more than an activity-matched sham."

Verdict: ready to run when the store exists.

[Reports](../README.md)
