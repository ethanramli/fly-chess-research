# Current status

**2026-12-24 13:58. Volume 3, chapters 4 and 5.** Phase A has no passing memory yet. None of the 25 memory changes let the fly learn its taught boards ([Phase A fixes](../research/reports/phase-a-fixes/README.md)). The disclosed engineered memory keeps about 0.70 of the fly's lessons, but it is behind both control wirings on new boards. One of its three seeds missed 0.70, so two more seeds are queued. Every memory change ran on the landing view only, so version 3 repeats them all on the Eyes v2 input. Its rules are written and it is queued.

The rules for [Phases B, C1 and C2](../research/reports/phases-b-to-c2/README.md) are written. Those phases run on development games only and are exploratory, because Phase A has not passed. Their practice, development and test sets are built and audited.

**2026-12-22 19:55.** The [lesson swap](../research/reports/lesson-swap/README.md) found why the fly's dense memory cannot learn its taught boards. The fly's Kenyon cells answer every move on a board in almost the same way. Its choices, scaling and output wiring are ruled out. The [code collapse](../research/reports/code-collapse/README.md) check shows why: only 110 of its 8,046 visual projection cells connect to the Kenyon cells.

## Last result

Neither a changed memory nor an engineered one has given the fly's wiring a lead over its controls on new boards.

## Next step

1. Read the made-up-data check of the [C1 move score](../research/reports/c1-score-check/README.md). It is running.
2. Score the engineered memory on seeds 40 and 41.
3. Train and grade Phases B, C1 and C2, then replay them and swap their signals.
4. Read the [reader ceiling](../research/reports/reader-ceiling/README.md): can any reader on the fly's Kenyon cells beat every control by 0.10? It is running.
5. Read the [other visual routes](../research/reports/visual-routes/README.md), which use the same saved activity.

The locked sets stay unbuilt.

## Open decisions

- Phase A board view: decided 2026-12-19, the [landing-square view with an 8 by 8 window](design/research-goals/phase-a-input-view-proposal.md#decision). The required lead over the raw-eye learner remains 6 of 60 pairs with a positive lower bound.
- Request independent review of the later three-board capacity search or retain it as a limited development result.
- Approve the six three-board feedback runs. The dry run passed.
- Decide whether to rebuild the reverted Stage 1 replay diary implementation.

[Past decisions and corrections](history.md)
