# Current status

**2026-12-19 15:50. Volume 3, chapters 4 and 5.** The researcher is away and Claude approves each run after writing its rules and checking them with Science Review. The [first replay](../research/reports/first-replay/README.md) is approved: rebuild lessons 1 and 2 of the seed-37 December run with separate code. The recorder and the checker are being built. Plan: [reasoning plan](design/research-goals/reasoning-plan.md).

**2026-12-17 23:30.** On 760 boards from unseen games, an outside trained reader picked a safe capture about 70% of the time from Kenyon cells, eyes or a piece list (random 43%). Centering on the landing square lifted the piece list to 92%, the eyes to 82% and Kenyon cells by 4 points to 74%. These exploratory probes leave open how the model itself would choose. [Report](../research/reports/unseen-board-reading/README.md)

**2026-12-16 20:12.** Volume 2, chapters 3 and 5. 100 times is out of reach on the real wiring. The best fly-supported version holds 81 ideas on all five fresh seeds, against 50 for the memory alone (at most 1.6 times); at 87 ideas two of four final runs lose one idea, so 87 fails. The study stopped. [Checkpoint report](../research/reports/sparse-consolidating-memory/README.md)

**2026-12-10 15:40.** The retests are finished: under the rules fixed on 2026-12-09 the memory met all five fixed tests on fresh seeds, for made-up smells (seeds 46 to 50, 50 lessons) and chess (seeds 37 to 39, 20 lessons), with limits first in the report. Choosing well on unseen boards moved to Volume 3 ("thats already in reasoning territory"). [Retest rules](design/neural-learning/sparse-consolidating-memory.md#revision-2026-12-09-retest-after-both-gate-tests-failed) · [History](history.md#memory-finished)

## Last result

The memory retained answers on taught chess boards. We still need to establish what learning changes on unfamiliar boards and which signals drive the choice.

## Next step

Run the [first replay](../research/reports/first-replay/README.md): record lessons 1 and 2 of seed 37, rebuild them with separate code, then try to break the recorder. Keep the locked sets sealed.

## Open decisions

- Phase A board view: decided 2026-12-19, the [landing-square view with a 15 by 15 window](design/research-goals/phase-a-input-view-proposal.md#decision). The required lead over the raw-eye learner remains 6 of 60 pairs with a positive lower bound.
- Request independent review of the later three-board capacity search or retain it as a limited development result.
- Approve the six three-board feedback runs. The dry run passed.
- Decide whether to rebuild the reverted Stage 1 replay diary implementation.

[Past decisions and corrections](history.md)
