# Current status

**2026-12-20 01:00. Volume 3, chapters 4 and 5.** The 256-cell memory learned its taught boards but picked the safe twin no more often than untrained ([Phase A pilot](../research/reports/phase-a-pilot/README.md), 0.420). A simple learner on the dense Kenyon cells, given only the fly's own feedback, reached 0.749 ([transfer check](../research/reports/transfer-check/README.md)). The same learner on Phase A's control wirings reached 0.569 and 0.578, so the fly leads both by 0.17–0.18 ([control-wiring transfer](../research/reports/control-wiring-transfer/README.md)). Running since 00:54: [dense memory](../research/reports/dense-memory/README.md), version B87, which stores the dense Kenyon code. It picks its setting on discovery pairs, then judges every Phase A arm on confirmation pairs.

**2026-12-19 16:35.** The researcher is away and Claude approves each run after writing its rules and checking them with Science Review. The [first replay](../research/reports/first-replay/README.md) passed: all 8,000 saved teaching draws of lessons 1 and 2 were rebuilt exactly, by the recorder and by separate code. Plan: [reasoning plan](design/research-goals/reasoning-plan.md).

**2026-12-17 23:30.** On 760 boards from unseen games, an outside trained reader picked a safe capture about 70% of the time from Kenyon cells, eyes or a piece list (random 43%). Centering on the landing square lifted the piece list to 92%, the eyes to 82% and Kenyon cells by 4 points to 74%. [Report](../research/reports/unseen-board-reading/README.md)

**2026-12-16 20:12.** Volume 2, chapters 3 and 5, stopped: the best fly-supported memory holds 81 ideas on five fresh seeds, against 50 for the memory alone. [Checkpoint report](../research/reports/sparse-consolidating-memory/README.md)

## Last result

The memory retained answers on taught chess boards. We still need to establish what learning changes on unfamiliar boards and which signals drive the choice.

## Next step

Read the stage readout and the pilot scores against their fixed branches. On the pilot's go branch, build the remaining Phase A comparators and new-kind pairs; otherwise diagnose the first stage that loses the difference. Keep the locked sets sealed.

## Open decisions

- Phase A board view: decided 2026-12-19, the [landing-square view with an 8 by 8 window](design/research-goals/phase-a-input-view-proposal.md#decision). The required lead over the raw-eye learner remains 6 of 60 pairs with a positive lower bound.
- Request independent review of the later three-board capacity search or retain it as a limited development result.
- Approve the six three-board feedback runs. The dry run passed.
- Decide whether to rebuild the reverted Stage 1 replay diary implementation.

[Past decisions and corrections](history.md)
