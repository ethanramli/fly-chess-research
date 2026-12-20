# Current status

**2026-12-21 01:15. Volume 3, chapters 4 and 5.** Phase A stopped. On Eyes v2, the fly scored 0.513 against 0.574 for the shuffled wiring ([Eyes v2 arms](../research/reports/eyes-v2-arms/README.md)). That leaves no view, memory version, threshold, seed or learner where the fly's wiring beats control wirings ([Phase A stop report](../research/reports/phase-a-stop/README.md)). The locked pairs stay unbuilt. Open lead: on pairs where both twins have the same opponent piece count, the fly scores 0.647 and the controls 0.31 to 0.34.

**2026-12-20 15:07. Volume 3, chapters 4 and 5.** The [dense memory](../research/reports/dense-memory/README.md) learned and transferred (0.688 against 0.485 without feedback) but did no better than Phase A's control wirings (0.688 and 0.699). With identical teaching, a simple learner reads the fly's Kenyon cells no better than a shuffled wiring's (0.750 against 0.745). Neither firing thresholds ([threshold check](../research/reports/threshold-check/README.md)) nor other graph seeds, a second memory seed, a ridge learner or the fly's visual Kenyon cells alone gave the fly a 0.10 lead ([rival checks](../research/reports/rival-checks/README.md), [visual Kenyon cells](../research/reports/visual-kenyon-cells/README.md)). Only Eyes v2 did (0.588 against 0.333). Running: every Phase A arm on Eyes v2 ([Eyes v2 arms](../research/reports/eyes-v2-arms/README.md)). If it gives no Go, the Phase A stop report follows.

## Last result

Phase A stop report: on development pairs from unseen games, nothing tried gave the fly's real wiring an edge over a random wiring of the same size. The memory still learns its taught boards.

## Next step

Test the equal-count lead as its own check, with rules written first: development pairs only, where both twins have the same opponent piece count. If the fly's lead over every control holds there, record it as a chapter 4 finding about what the wiring carries. It cannot reopen Phase A, whose bar stays on all pairs. Keep the locked sets sealed.

## Open decisions

- Phase A board view: decided 2026-12-19, the [landing-square view with an 8 by 8 window](design/research-goals/phase-a-input-view-proposal.md#decision). The required lead over the raw-eye learner remains 6 of 60 pairs with a positive lower bound.
- Request independent review of the later three-board capacity search or retain it as a limited development result.
- Approve the six three-board feedback runs. The dry run passed.
- Decide whether to rebuild the reverted Stage 1 replay diary implementation.

[Past decisions and corrections](history.md)
