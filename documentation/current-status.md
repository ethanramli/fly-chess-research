# Current status

**2026-12-22 19:55. Volume 3, chapters 4 and 5.** The [lesson swap](../research/reports/lesson-swap/README.md) found why the fly's dense memory cannot learn its taught boards. On each board the fly's Kenyon cells answer every move in almost the same way: one direction holds 0.73 of the differences between moves, against 0.07 to 0.11 on control wirings. Its choices, scaling and output wiring are ruled out. The [Phase A fixes](../research/reports/phase-a-fixes/README.md) now test code changes, more or fewer lessons and a disclosed engineered memory on the fly and both controls.

**2026-12-21 03:55. Volume 3, chapters 4 and 5.** Phase A stopped. On Eyes v2, the fly scored 0.513 against 0.574 for the shuffled wiring ([Eyes v2 arms](../research/reports/eyes-v2-arms/README.md)). That leaves no view, memory version, threshold, seed or learner where the fly's wiring beats control wirings ([Phase A stop report](../research/reports/phase-a-stop/README.md)). The locked pairs stay unbuilt. The one open lead, equal-count pairs, was retested on 180 fresh pairs ([equal-count check](../research/reports/equal-count-check/README.md)) and gave **Fails**. The fly beat every control wiring (0.687 against 0.446 to 0.509), but its lead over its own untaught memory has a lower limit of −0.006.

## Last result

Lesson swap: the fly's codes, not its choices or update rule, stop it learning its taught boards.

## Next step

Finish the Phase A fix screen. A fix that teaches the fly at least 0.70 of its taught boards and leads both controls by 0.05 on twins goes on to three seeds on fresh development pairs. The locked sets stay sealed.

## Open decisions

- Phase A board view: decided 2026-12-19, the [landing-square view with an 8 by 8 window](design/research-goals/phase-a-input-view-proposal.md#decision). The required lead over the raw-eye learner remains 6 of 60 pairs with a positive lower bound.
- Request independent review of the later three-board capacity search or retain it as a limited development result.
- Approve the six three-board feedback runs. The dry run passed.
- Decide whether to rebuild the reverted Stage 1 replay diary implementation.

[Past decisions and corrections](history.md)
