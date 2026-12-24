# Current status

**2026-12-24 10:20. Volume 3, chapters 4 and 5.** The [checker audit](../research/reports/checker-audit/README.md) passed: the chess teacher made no error on 14,374 moves. It also found that 105 of the 428 Phase A screening twins hold a board with more pieces than a game allows. The generator is fixed, and twin scores now get a recount without those pairs. The [Phase A fixes](../research/reports/phase-a-fixes/README.md) are running on three seeds, and the [reader ceiling](../research/reports/reader-ceiling/README.md) starts after them.

**2026-12-22 19:55.** The [lesson swap](../research/reports/lesson-swap/README.md) found why the fly's dense memory cannot learn its taught boards. The fly's Kenyon cells answer every move on a board in almost the same way. Its choices, scaling and output wiring are ruled out.

**2026-12-21 03:55.** Phase A had stopped, because no tried version let the fly's wiring beat the control wirings ([Phase A stop report](../research/reports/phase-a-stop/README.md)). The current goal reopened it.

## Last result

The teacher is right on every tested move. The pair generator made some impossible boards and is fixed.

## Next step

Finish the fix screen, then measure the reader ceiling. A fix that teaches the fly at least 0.70 of its taught boards on every seed, and leads both controls by 0.05 on twins, goes on to fresh development pairs. The locked sets stay unbuilt.

## Open decisions

- Phase A board view: decided 2026-12-19, the [landing-square view with an 8 by 8 window](design/research-goals/phase-a-input-view-proposal.md#decision). The required lead over the raw-eye learner remains 6 of 60 pairs with a positive lower bound.
- Request independent review of the later three-board capacity search or retain it as a limited development result.
- Approve the six three-board feedback runs. The dry run passed.
- Decide whether to rebuild the reverted Stage 1 replay diary implementation.

[Past decisions and corrections](history.md)
