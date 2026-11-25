# Feedback specificity: a concrete repair candidate

## Result

The teacher changed the score of a taught move while leaving the model's top mistake in place. The encoder selects **Kf6**, while the fixed lessons teach **Qe6, Qh7, Qe6, Qh7**. After teaching, Qh7 outranks Qe6, but Kf6 remains the top failure. This is an untested repair candidate, not a demonstrated solution.

| Saved conjoined informative comparison | Before | After |
|---|---:|---:|
| Qh7 score minus Qe6 score | -0.00192805 | +0.00328737 |
| Qh7 score minus Kf6 score | -0.00490733 | -0.00421466 |
| All-legal selected action | Kf6, failure | Kf6, failure |

The two Qh7 reward events produced selective lifts of approximately **0.0004520** and **0.0002768** over 24 other legal moves. The contemporary baseline lifts were about **0.0000000386** and **0.0000000374**. These traces do not prove durable learning or transfer. The first Qe6/Qh7 eligibility-vector cosine was about 0.84359 under baseline and 0.00001997 under conjunction; shared positive eligible-edge entries rose from 26 to 38, which is hard to interpret with recurrent tails and duplicate KC identities.

## Smallest repair to specify

Keep the learner equation, released graph and fixed readout. Reuse the current-error selection logic and certificate receiver. For each equal-budget block, rank all legal actions under the actual encoder, teach the current verified failure, pair it with a separately verified success, rerank, and measure promotion, demotion and preservation separately. Recheck earlier contexts after intervening lessons. Ties, missing proof and exhausted verification need predeclared rules.

Compare fixed and adaptive lessons under the same encoder, initialization, dose and rule. Include selection, legal rankings, replay and preservation exposures in every causal control. Do not compare four fixed lessons with eight adaptive lessons and call the result causal. This review did not authorize training.

## Source-backed limits

Lin et al. support testing activity separation, not an eight-KC design. Manoim et al. support receptor-specific locality, not a copied reward mask. Modi et al. show that KC activity can preserve discrimination when MBON responses generalize; this motivates a readout check, not an engineered comparator. Handler et al. and Yamada et al. show timing-, receptor- and activity-dependent plasticity; they do not justify arbitrary rates or recovery rules. MiMo and Stockfish support verified criteria and target/update distinctions, not transplanting gradient learning. Zhao et al. leave predictive-learning mechanisms unsettled.

## Controls and limits

The historical adaptive permutation preserves **6/8 labels (75%)**, not 4/8. Qh7 receives positive feedback 3/4 times, Qe6 negative feedback 2/3 times, and Kh6 negative feedback 1/1. Use a prespecified contingency-balanced schedule, not a shuffle selected for weak performance. Keep informative, no-channel, disabled-plasticity, contingency-balanced and fully swapped conditions distinct.

The conjoined encoder probes a mechanism; it is not an established transfer representation. A later test must include similar-looking positions with different consequences and changed coordinates with the same consequences. If the candidate fails, localize loss in eligibility, channel gain or readout before adding a receptor state.

## Provenance

Access dates were 2026-10-08. The package preserves [source evidence](source-evidence.jsonl), [receipt analysis](saved-receipt-analysis.json) and the original project files. See the [source-to-solution register](../source-solution-register.md) for canonical coverage and status. The [adaptive report](../../../archive/early-development/research/reports/adaptive-mate-error-v1-2026-10-08/README.md) and [saved conjunction result](../../../archive/early-development/research/reports/mate-conjoined-input-v1-2026-10-08/result.json) own their detailed artifacts.
