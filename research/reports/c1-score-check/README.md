# Score check for combining two ideas

Volume 3, chapters 4 and 5. Phase C1, the check the protocol requires before training. Status 2026-12-24: rules written, run queued.

## Result

Not run yet.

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
