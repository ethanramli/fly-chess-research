# Current status

**2026-12-25 01:40. Volume 3, chapters 4 and 5. Goal complete on development games.** All four phases have a verdict and the [final report](../research/reports/volume-3-verdict/README.md) is written. The locked sets were never opened. No job is running.

**Did the fly combine three separately taught chess ideas on new boards? No.** Phase A has no passing memory (verdict **Limit**, not Pass). The [reader ceiling](../research/reports/reader-ceiling/README.md) found no lead from the fly's Kenyon cells in 16 settings, [other visual routes](../research/reports/visual-routes/README.md) returned Closed, and no biological memory fix reached 0.70 on the landing view or [Eyes v2](../research/reports/phase-a-fixes/README.md). Phases B, C1 and C2 ran on development games only and are **exploratory, never reasoning evidence**. All three **do not meet the cutoffs**: the main fly scored 30 to 34 of 60 in B, 30 to 34 in C1 and 27 to 33 in C2. Replay agrees in all 27 checks; ten-times practice did not close the gap.

**Which signals drove its choices?** Swapping all Kenyon cells reversed every live answer in all 27 checks. One Kenyon type passed the driver rule in some runs; in C2, KCab-p passed all three seeds (54%, 51% and 56% reversed). No single type carried every answer.

The development test sets hold 3, 5 and 3 pairs with identical raw eye inputs, so every run fails the inputs score; counting them as correct would still leave the fly below 44 of 60. The pair generator needs an equal-input check before a locked set is built.

## Last result

The other visual routes job returned **Closed** at 00:44; the final report is at [volume-3-verdict](../research/reports/volume-3-verdict/README.md).

## Next step

No experiment is open. The locked sets stay closed because no three-seed development result met the rules.

## Open decisions

- Phase A board view: the [landing-square view with an 8 by 8 window](design/research-goals/phase-a-input-view-proposal.md#decision). The required lead remains 6 of 60 pairs with a positive lower bound.
- Add an equal-input check to the pair generator before building any locked set.
- Request independent review of the later three-board capacity search or retain it as a limited development result.
- Approve the six three-board feedback runs. The dry run passed.
- Decide whether to rebuild the reverted Stage 1 replay diary implementation.

[Past decisions and corrections](history.md)
