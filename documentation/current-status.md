# Current status

**2026-12-19 16:35. Volume 3, chapters 4 and 5.** The researcher is away and Claude approves each run after writing its rules and checking them with Science Review. The [first replay](../research/reports/first-replay/README.md) passed: the recorder matched all 8,000 saved teaching draws of lessons 1 and 2 exactly for seeds 37, 38 and 39, and separate code rebuilt every draw from raw files. Plan: [reasoning plan](design/research-goals/reasoning-plan.md).

**2026-12-17 23:30.** On 760 boards from unseen games, an outside trained reader picked a safe capture about 70% of the time from Kenyon cells, eyes or a piece list (random 43%). Centering on the landing square lifted the piece list to 92%, the eyes to 82% and Kenyon cells by 4 points to 74%. These exploratory probes leave open how the model itself would choose. [Report](../research/reports/unseen-board-reading/README.md)

**2026-12-16 20:12.** Volume 2, chapters 3 and 5. 100 times is out of reach on the real wiring. The best fly-supported version holds 81 ideas on all five fresh seeds, against 50 for the memory alone (at most 1.6 times); at 87 ideas two of four final runs lose one idea, so 87 fails. The study stopped. [Checkpoint report](../research/reports/sparse-consolidating-memory/README.md)

## Last result

The memory retained answers on taught chess boards. We still need to establish what learning changes on unfamiliar boards and which signals drive the choice.

## Next step

Trace where the recapture relationship survives between the board and the score on matched development positions, and prepare Phase A with the 15 by 15 landing-square view. Keep the locked sets sealed.

## Open decisions

- Phase A board view: decided 2026-12-19, the [landing-square view with a 15 by 15 window](design/research-goals/phase-a-input-view-proposal.md#decision). The required lead over the raw-eye learner remains 6 of 60 pairs with a positive lower bound.
- Request independent review of the later three-board capacity search or retain it as a limited development result.
- Approve the six three-board feedback runs. The dry run passed.
- Decide whether to rebuild the reverted Stage 1 replay diary implementation.

[Past decisions and corrections](history.md)
