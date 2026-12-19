# Current status

**2026-12-19 21:05. Volume 3, chapters 4 and 5.** The [relationship trace](../research/reports/relationship-trace/README.md) landed on "Lost in the cut" in both views. A linear reader separates safe from unsafe twin boards at 0.82–0.87 from the eye and from Kenyon cells, and at 0.58–0.65 after the 256-cell cut. A piece-count reader scores 0.886, but on 82 pairs where the count cannot help, the eye and Kenyon cells still read 0.85–0.94 and the cut code reads chance. The [Phase A pilot](../research/reports/phase-a-pilot/README.md) arms have finished; its twin boards are being built, with scores due about 22:30.

**2026-12-19 16:35.** The researcher is away and Claude approves each run after writing its rules and checking them with Science Review. The [first replay](../research/reports/first-replay/README.md) passed: the recorder matched all 8,000 saved teaching draws of lessons 1 and 2 exactly for seeds 37, 38 and 39, and separate code rebuilt every draw from raw files. Plan: [reasoning plan](design/research-goals/reasoning-plan.md).

**2026-12-17 23:30.** On 760 boards from unseen games, an outside trained reader picked a safe capture about 70% of the time from Kenyon cells, eyes or a piece list (random 43%). Centering on the landing square lifted the piece list to 92%, the eyes to 82% and Kenyon cells by 4 points to 74%. These exploratory probes leave open how the model itself would choose. [Report](../research/reports/unseen-board-reading/README.md)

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
