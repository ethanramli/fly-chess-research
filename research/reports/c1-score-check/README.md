# Score check for combining two ideas

Volume 3, chapters 4 and 5. Phase C1, the check the protocol requires before training. Status 2026-12-24: done, 960 trials.

## Result

**Can express. Partly reachable.** The score can give all four answers when the facts are strong enough. It beats the fixed sum by six pairs in only about half of experiments at the weakest strength, and rarely or never at stronger strengths.

Part 1, 960 trials. Each share is how often the good case ranked above one of the three bad cases, averaged over the 200 new pairs, for seeds 37, 38 and 39.

| Fact strength | Seed 37 | Seed 38 | Seed 39 | Verdict |
| --- | --- | --- | --- | --- |
| 0.1 | 0.905, 0.85, 0.985 | 0.92, 0.825, 0.995 | 0.865, 0.815, 0.99 | Below 0.95 on one comparison |
| 0.3 | 1.0, 1.0, 1.0 | 1.0, 1.0, 1.0 | 1.0, 1.0, 1.0 | Can express |
| 1.0 | 1.0, 1.0, 1.0 | 1.0, 1.0, 1.0 | 1.0, 1.0, 1.0 | Can express |

Part 2, 60 experiments at each strength. Full is the fly taught both ideas, fixed sum is the two single-idea flies added. Both counts are out of 60 pairs. Lead is the full fly minus the fixed sum.

| Fact strength | Full, mean | Fixed sum, mean | Share with full at least 44 and lead at least 6 | Lead median (5% to 95%) | Verdict |
| --- | --- | --- | --- | --- | --- |
| 0.1 | 48.7 | 43.0 | 0.517 | 6 (0 to 12) | Partly reachable |
| 0.3 | 56.7 | 56.0 | 0.10 | 1 (-6.05 to 6) | Partly reachable |
| 1.0 | 59.1 | 58.8 | 0.0 | 0 (-3 to 3) | Partly reachable |

At 0.1 the order mattered: the lead over the fixed sum was 2.9 pairs when idea 1 came first, 7.9 when idea 2 came first and 6.2 when alternating. At 0.3 and 1.0 both flies are near the ceiling of 60 pairs, leaving no room for a six-pair lead. No cutoff changes. Since the lead is not out of reach, C1 keeps its lead cutoff; the test could pass with this score only if the real inputs act like the weakest strength.

## Question

The [protocol](../../../documentation/design/research-goals/transfer-and-combination-protocol-2026-11-03.md) asks two things of C1 that depend on the shape of the fly's move score alone, not on the fly's eyes:

1. Can one frozen score give all four answers when a recapture and a pin are both in play?
2. Can a fly taught both ideas beat the sum of two flies taught one idea each by six pairs? The score is close to a sum already, so this lead may be out of reach for any fly.

## Made-up boards

No chess board and no fly activity is used. A practice trial offers one good and one bad made-up move, and feedback covers only the chosen one. Each made-up move is a pattern over 5,177 Kenyon cells: random background plus a fixed random pattern for each fact that is true.

| Fact | Meaning |
| --- | --- |
| Attacker | An enemy piece attacks the landing square. |
| Pinned | That attacker is pinned. |
| Extra | A second, unpinned enemy piece attacks the square. Its pattern has a correlation of 0.8 with Attacker. |
| Capture | The move is a capture. It separates idea 1 (captures) from idea 2 (quiet moves). |

The score, the update after each chosen move, the output wiring and the output signs are the real ones from the dense memory. Fact strength is 0.1, 0.3 or 1 times the background.

## Rules (written before the run)

**Part 1, four answers.** An attacker is always present. The answer is good only when it is pinned and there is no extra attacker. The score learns from 960 trials that hold all four cases, then ranks the good case against each of the three bad cases on 200 new made-up pairs each.

| Verdict | Condition |
| --- | --- |
| Can express | At some strength, each of the three comparisons is at least 0.95 in all three seeds. |
| Cannot express | At every strength, one comparison stays at or below 0.60 in all three seeds. |
| Inconclusive | Anything else. Run once more with 9,600 trials. |

**Part 2, lead over the fixed sum.** Each made-up experiment follows the protocol: 480 trials per idea, the three orders, and 60 test pairs (30 pin, 30 recapture). The two single-idea flies get filler trials with random outcomes in place of the missing idea. The fixed sum adds their two move scores. There are 60 experiments at each strength, 20 per order.

| Verdict | Condition |
| --- | --- |
| Reachable | At some strength, the full fly gets at least 44 of 60 and leads the fixed sum by at least 6 pairs in at least 80% of experiments. |
| Out of reach | At every strength, that happens in fewer than 5% of experiments. |
| Partly reachable | Anything else. |

The verdict changes no cutoff. If the lead is out of reach, C1 still uses it, and the report says the test could not have been passed with this score.

**What this cannot show.** Real Kenyon activity may carry the facts more weakly or mix them. This check is about the score, not the fly.

## Science Review

- **Supported sentence.** The move score can express all three comparisons of a recapture and a pin at fact strength 0.3 and above. On 60 test pairs, the full fly beats the sum of two single-idea flies by six pairs in about half of experiments at strength 0.1, and not at higher strengths.
- **Strongest rival.** One score is close to a sum by construction, so the six-pair lead may be hard to observe once both learners approach the 60-pair ceiling. The order effect at 0.1 fits that reading.
- **What this does not show.** Real Kenyon activity may be weaker than 0.1 or mix the facts. The check never used a chess board or the fly's eyes.

## Versions

| Version | Date | Change |
| --- | --- | --- |
| 1 | 2026-12-24 | First and only run. |

## Files

- [`c1_score_check.py`](../../../.codebase/scripts/reasoning/c1_score_check.py) runs the check. Its summary and every record are saved in `runs/c1-score-check-2026-12-24/`.
