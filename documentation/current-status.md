# Current status

**2026-12-19 22:45. Volume 3, chapters 4 and 5.** The [relationship trace](../research/reports/relationship-trace/README.md) landed on "Lost in the cut". On 82 pairs that a piece count cannot separate, the eye and Kenyon cells still read the recapture difference at 0.85–0.94, and the 256-cell code reads it at chance. No wider code up to 2,048 cells helps enough: after the wiring, a one-square edit is about 1.6% of the difference between unrelated boards (12% at the eye), and the 256-cell code ties in 29% of gaze pairs. A [grid of simulation settings](../research/reports/kenyon-shrink/README.md) ruled out steps, input strength and normalisation: the real wiring blurs the edit, while Phase A's control wirings keep it about 7 times better. The [Phase A pilot](../research/reports/phase-a-pilot/README.md) scores are due about 23:30.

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
