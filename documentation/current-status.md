# Current status

**2026-12-24 15:00. Volume 3, chapters 4 and 5.** Phase A has no passing memory yet. None of the 25 memory changes let the fly learn its taught boards ([Phase A fixes](../research/reports/phase-a-fixes/README.md)). The disclosed engineered memory keeps about 0.70 of the fly's lessons but trails both control wirings on new boards. One of its three seeds missed 0.70, so two more seeds are queued. Version 3 repeats every memory change on the Eyes v2 input and waits for a free CPU.

The [C1 score check](../research/reports/c1-score-check/README.md) finished: the move score can express a recapture and a pin together, and its lead over the fixed sum is partly reachable (0.517 of experiments at fact strength 0.1, 0.10 at 0.3, 0.0 at 1.0). No cutoff changed. The rules for [Phases B, C1 and C2](../research/reports/phases-b-to-c2/README.md) and their audited sets are ready; those phases are exploratory because Phase A has not passed.

**2026-12-22 19:55.** The [lesson swap](../research/reports/lesson-swap/README.md) found why the dense memory cannot learn its taught boards: the fly's Kenyon cells answer every move on a board in almost the same way. Its choices, scaling and output wiring are ruled out. The [code collapse](../research/reports/code-collapse/README.md) check shows why: only 110 of its 8,046 visual projection cells connect to the Kenyon cells.

## Last result

The C1 made-up-data check returned Can express and Partly reachable. The reader ceiling is reading the third shuffled wiring on the landing view.

## Next step

1. Read the [reader ceiling](../research/reports/reader-ceiling/README.md) when the third shuffled wiring finishes.
2. Score the engineered memory on seeds 40 and 41.
3. Read the [Phase A version 3](../research/reports/phase-a-fixes/README.md) screen on Eyes v2.
4. Train and grade Phases B, C1 and C2, then replay them and swap their signals.
5. Read the [other visual routes](../research/reports/visual-routes/README.md).

The locked sets stay closed until three seeds pass on fresh development games.

## Open decisions

- Phase A board view: decided 2026-12-19, the [landing-square view with an 8 by 8 window](design/research-goals/phase-a-input-view-proposal.md#decision). The required lead remains 6 of 60 pairs with a positive lower bound.
- Request independent review of the later three-board capacity search or retain it as a limited development result.
- Approve the six three-board feedback runs. The dry run passed.
- Decide whether to rebuild the reverted Stage 1 replay diary implementation.

[Past decisions and corrections](history.md)
