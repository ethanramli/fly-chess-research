# Current status

**2026-12-20 15:07. Volume 3, chapters 4 and 5.** The [dense memory](../research/reports/dense-memory/README.md) learned and transferred (0.688 against 0.485 without feedback) but did no better than Phase A's control wirings (0.688 and 0.699). With identical teaching, a simple learner reads the fly's Kenyon cells no better than a shuffled wiring's (0.750 against 0.745). Neither firing thresholds ([threshold check](../research/reports/threshold-check/README.md)) nor other graph seeds, a second memory seed, a ridge learner or the fly's visual Kenyon cells alone gave the fly a 0.10 lead ([rival checks](../research/reports/rival-checks/README.md), [visual Kenyon cells](../research/reports/visual-kenyon-cells/README.md)). Only Eyes v2 did (0.588 against 0.333). Running: every Phase A arm on Eyes v2 ([Eyes v2 arms](../research/reports/eyes-v2-arms/README.md)). If it gives no Go, the Phase A stop report follows.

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
