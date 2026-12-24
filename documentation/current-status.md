# Current status

**2026-12-24 17:00. Volume 3, chapters 4 and 5.** Phase A has no passing memory yet. None of the 25 memory changes let the fly learn its taught boards ([Phase A fixes](../research/reports/phase-a-fixes/README.md)). On all five seeds the disclosed engineered memories average about 0.70 on the fly's taught boards but miss 0.70 on at least one seed (lowest 0.67 and 0.68), and trail both control wirings on new boards.

The [C1 score check](../research/reports/c1-score-check/README.md) found the move score can express a recapture and a pin together, and its lead over the fixed sum is partly reachable (0.517 of experiments at strength 0.1, 0.10 at 0.3, 0.0 at 1.0). No cutoff changed. The [reader ceiling](../research/reports/reader-ceiling/README.md) is running the gaze noise checks. Phases B, C1 and C2 have their audited sets and started on development games; they are exploratory because Phase A has not passed. Version 3 of the Phase A screen on Eyes v2 waits for the reader ceiling.

**2026-12-22 19:55.** The [lesson swap](../research/reports/lesson-swap/README.md) found the fly's Kenyon cells answer every move on a board in almost the same way. Its choices, scaling and output wiring are ruled out. The [code collapse](../research/reports/code-collapse/README.md) check shows why: only 110 of its 8,046 visual projection cells connect to the Kenyon cells.

## Last result

The five-seed engineered-memory scores and the C1 score check are complete; both fail to supply a Phase A or C1 lead.

## Next step

1. Finish the [reader ceiling](../research/reports/reader-ceiling/README.md) noise checks and return its verdict.
2. Read the Phase A version 3 screen on Eyes v2 once the reader ceiling frees a CPU.
3. Train and grade Phases B, C1 and C2, then replay them and swap their signals.
4. Read the [other visual routes](../research/reports/visual-routes/README.md).

The locked sets stay closed until three seeds pass on fresh development games.

## Open decisions

- Phase A board view: decided 2026-12-19, the [landing-square view with an 8 by 8 window](design/research-goals/phase-a-input-view-proposal.md#decision). The required lead remains 6 of 60 pairs with a positive lower bound.
- Request independent review of the later three-board capacity search or retain it as a limited development result.
- Approve the six three-board feedback runs. The dry run passed.
- Decide whether to rebuild the reverted Stage 1 replay diary implementation.

[Past decisions and corrections](history.md)
