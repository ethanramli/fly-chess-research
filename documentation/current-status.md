# Current status

**2026-12-21 03:55. Volume 3, chapters 4 and 5.** Phase A stopped. On Eyes v2, the fly scored 0.513 against 0.574 for the shuffled wiring ([Eyes v2 arms](../research/reports/eyes-v2-arms/README.md)). That leaves no view, memory version, threshold, seed or learner where the fly's wiring beats control wirings ([Phase A stop report](../research/reports/phase-a-stop/README.md)). The locked pairs stay unbuilt. The one open lead, equal-count pairs, was retested on 180 fresh pairs ([equal-count check](../research/reports/equal-count-check/README.md)) and gave **Fails**. The fly beat every control wiring (0.687 against 0.446 to 0.509), but its lead over its own untaught memory has a lower limit of −0.006.

**2026-12-20 15:07. Volume 3, chapters 4 and 5.** The [dense memory](../research/reports/dense-memory/README.md) learned and transferred (0.688 against 0.485 without feedback) but did no better than Phase A's control wirings (0.688 and 0.699). With identical teaching, a simple learner reads the fly's Kenyon cells no better than a shuffled wiring's (0.750 against 0.745). Neither firing thresholds ([threshold check](../research/reports/threshold-check/README.md)) nor other graph seeds, a second memory seed, a ridge learner or the fly's visual Kenyon cells alone gave the fly a 0.10 lead ([rival checks](../research/reports/rival-checks/README.md), [visual Kenyon cells](../research/reports/visual-kenyon-cells/README.md)). Only Eyes v2 did (0.588 against 0.333). Running: every Phase A arm on Eyes v2 ([Eyes v2 arms](../research/reports/eyes-v2-arms/README.md)). If it gives no Go, the Phase A stop report follows.

## Last result

Phase A stop report: on development pairs from unseen games, nothing tried gave the fly's real wiring an edge over a random wiring of the same size. The memory still learns its taught boards.

## Next step

Phase A is stopped on this memory family. Any new memory design is a new version and must beat the same control wirings and the no-feedback arm on all pairs. The locked sets stay sealed.

## Open decisions

- Phase A board view: decided 2026-12-19, the [landing-square view with an 8 by 8 window](design/research-goals/phase-a-input-view-proposal.md#decision). The required lead over the raw-eye learner remains 6 of 60 pairs with a positive lower bound.
- Request independent review of the later three-board capacity search or retain it as a limited development result.
- Approve the six three-board feedback runs. The dry run passed.
- Decide whether to rebuild the reverted Stage 1 replay diary implementation.

[Past decisions and corrections](history.md)
