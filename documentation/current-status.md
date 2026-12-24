# Current status

**2026-12-24 23:40. Volume 3, chapters 4 and 5.** Phase A has no passing memory. The [reader ceiling](../research/reports/reader-ceiling/README.md) returned **No lead is possible**: in all 16 settings the fly's Kenyon cells scored below every control, and the highest 95% upper limit of its lead was -0.037. Raw eye input reached 0.798 to 0.944. Version 3 on Eyes v2 also found no biological fix reaching 0.70; the best averaged 0.673. Engineered memories learned there but had no lead. No memory change on either view brings a lead ([Phase A fixes](../research/reports/phase-a-fixes/README.md)). The [other visual routes](../research/reports/visual-routes/README.md) run is reading its cells now.

All 54 exploratory runs of [Phases B, C1 and C2](../research/reports/phases-b-to-c2/README.md) are done. **Verdict: Does not meet the cutoffs in all three phases.** The main fly scored 30 to 34 of 60 in B, 30 to 34 in C1 and 27 to 33 in C2. Replay agrees in all 27 checks; signal-swap and reader checks are in the report. Ten-times practice did not close the gap (best 37 of 60; development scores 0.53 to 0.69). Test sets hold 3, 5 and 3 pairs with identical raw eye input, so every run fails the inputs score; fixing that would still leave the fly below 44. The [C1 score check](../research/reports/c1-score-check/README.md) returned Can express and Partly reachable.

## Last result

Phase A version 3 and the ten-times-practice checks finished; neither changes the failure. Phases B, C1 and C2 do not meet their cutoffs.

## Next step

1. Read the [other visual routes](../research/reports/visual-routes/README.md) when it finishes.
2. Add an equal-input check to the pair generator before building any locked set.
3. Write the final report if no visual route gives a lead.

The locked sets stay closed until three seeds pass on fresh development games.

## Open decisions

- Phase A board view: the [landing-square view with an 8 by 8 window](design/research-goals/phase-a-input-view-proposal.md#decision). The required lead remains 6 of 60 pairs with a positive lower bound.
- Request independent review of the later three-board capacity search or retain it as a limited development result.
- Approve the six three-board feedback runs. The dry run passed.
- Decide whether to rebuild the reverted Stage 1 replay diary implementation.

[Past decisions and corrections](history.md)
