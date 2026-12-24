# How good must the fly be to pass?

Volume 3, chapters 4 and 5. All phases. Status 2026-12-24: done.

## Result

**The 60-pair tests can only see a large lead.** If the fly is right on 70% of pairs and every other arm on 60%, it passes one Phase A or B run only 2% of the time. It needs about 85% to 90% correct to have a good chance.

The 6-pair margin is rarely the rule that decides. The lower limit above 0 asks for more. When the other arm alone is right on 8 pairs, the fly needs a lead of 11. At 16 such pairs it needs 14.

Chance that one run passes, when a third of what makes a pair hard is shared by all arms:

| Phase | Every other arm is right on | Fly 0.70 | Fly 0.80 | Fly 0.85 | Fly 0.90 | Fly 0.95 |
| --- | --- | --- | --- | --- | --- | --- |
| A and B | 0.50 | 18% | 78% | 95% | 100% | 100% |
| A and B | 0.60 | 2% | 36% | 72% | 95% | 100% |
| A and B | 0.70 | under 1% | 4% | 19% | 56% | 92% |
| C1 | 0.50 | 12% | 70% | 93% | 100% | 100% |
| C1 | 0.60 | 1% | 29% | 66% | 94% | 100% |
| C1 | 0.70 | under 1% | 2% | 13% | 48% | 90% |
| C2 | 0.50 | 5% | 48% | 79% | 97% | 100% |
| C2 | 0.60 | under 1% | 21% | 56% | 89% | 100% |
| C2 | 0.70 | under 1% | 1% | 10% | 41% | 87% |

A phase needs all three runs, so its chance is lower than the chance in this table.

## What this changes

- **No cutoff changes.** The pass scores stay as the [protocol](../../../documentation/design/research-goals/transfer-and-combination-protocol-2026-11-03.md) wrote them.
- **A failed phase is not proof of no effect.** A phase report must give the fly's lead and its range, because a true lead of 10 points nearly always fails.
- **C1 and C2 are the hardest.** One strong arm, such as the fixed sum of single-idea flies, can block a pass. If it is right on 70% of pairs, a fly at 90% passes one C1 run 48% of the time.
- **Opening a locked set for Phase A makes sense only for a fly near 85% on fresh development pairs.** The best fly result so far on new boards is far below that ([Phase A fixes](../phase-a-fixes/README.md)).

## Science Review

- **Assumption:** all other arms are equally good. Real arms differ, and the exact-recall store scores 0, so the true chance is somewhat higher than shown.
- **Assumption:** pairs are independent, one per game, as the test sets are built.
- **Shared difficulty is a guess.** With none shared, the chances fall by up to about 14 points. The conclusion stays the same.
- **Not included:** the retention and input rules, which can only lower the chance.

## How it was done

[`pass_score_power.py`](../../../.codebase/scripts/reasoning/pass_score_power.py) makes up right and wrong answers at set accuracies, 20,000 times per cell. It then applies the overall, group, margin and lower-limit rules. No fly, brain or chess data were used. Outputs are in `runs/pass-score-power-2026-12-24` on the laptop.
