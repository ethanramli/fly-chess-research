# Current status

**2026-12-24 19:52. Volume 3, chapters 4 and 5.** Phase A has no passing memory yet. The [reader ceiling](../research/reports/reader-ceiling/README.md) returned **No lead is possible**: in all 16 settings the fly's Kenyon cells scored below every control wiring, and the highest 95% upper limit of its lead was -0.037. Raw eye input reached 0.798 to 0.944. This confirms the first prediction of the [code collapse](../research/reports/code-collapse/README.md) report. None of the 25 memory changes let the fly learn its taught boards, and the five-seed engineered memories miss 0.70 on at least one seed ([Phase A fixes](../research/reports/phase-a-fixes/README.md)). Phase A version 3 on Eyes v2 is running.

All 54 exploratory runs of [Phases B, C1 and C2](../research/reports/phases-b-to-c2/README.md) finished on development games. None meets its cutoffs: the main fly scored 30 to 34 of 60 in B, 30 to 34 in C1 and 27 to 33 in C2. Test sets hold 3, 5 and 3 pairs with identical raw eye input, so every run fails the inputs score; counting them as correct would still leave the fly below 44. Replay, signal swap, reader and ten-times-practice checks are running. The [C1 score check](../research/reports/c1-score-check/README.md) returned Can express and Partly reachable.

## Last result

The reader ceiling ruled out a lead from the fly's Kenyon cells on either view, sending Phase A to other visual routes.

## Next step

1. Finish the [Phase A version 3](../research/reports/phase-a-fixes/README.md) screen on Eyes v2.
2. Finish the phase replay, signal swap, reader and ten-times-practice checks.
3. Read the [other visual routes](../research/reports/visual-routes/README.md), now waiting for the phase checks.

The locked sets stay closed until three seeds pass on fresh development games.

## Open decisions

- Phase A board view: the [landing-square view with an 8 by 8 window](design/research-goals/phase-a-input-view-proposal.md#decision). The required lead remains 6 of 60 pairs with a positive lower bound.
- Add an equal-input check to the pair generator before building any locked set.
- Request independent review of the later three-board capacity search or retain it as a limited development result.
- Approve the six three-board feedback runs. The dry run passed.
- Decide whether to rebuild the reverted Stage 1 replay diary implementation.

[Past decisions and corrections](history.md)
