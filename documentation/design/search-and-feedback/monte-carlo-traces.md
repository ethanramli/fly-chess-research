# Volume 1, Experimental Process: Can bounded search leave enough evidence for review?

Ran on 2026-10-06. Result: [search and feedback report](../../../research/reports/search-and-feedback-checks/README.md).

## Investigation

[monte-carlo-puzzle-search.mjs](../../../.codebase/src/search-and-feedback/monte-carlo-puzzle-search.mjs) uses seeded stochastic PUCT. On each selection it either samples the current player's mixed policy or selects the PUCT maximum. Both actors use their own preferences; values change sign on backup. Random sampling creates varied continuations, but strong defense still requires independent verification.

The workspace copies the task's complete PGN history, bounds simulations, model evaluations, depth, node storage and elapsed time, and awaits a streaming callback for each simulated path. A deadline cannot interrupt an evaluator already running. A depth/resource cutoff has a null estimate and does not contribute a zero-valued draw to the value average. Root visit counts include incomplete investigations; value counts are recorded separately. A checkpoint selected by visit count can therefore still be wrong and must be verified.

Each trace includes its legal move sequence, leaf FEN, stopping reason, random generator state, evaluation count and evidence category. Terminal values are observed consequences of that continuation; nonterminal values are model estimates. Neither is a best-defense proof. The callback is awaited to prevent an unbounded queue. The current review API takes a bounded complete panel of traces; a larger streaming coverage-review interface and search-resume protocol remain to be implemented.

## Independent review

[trace-consequence-review.mjs](../../../.codebase/src/search-and-feedback/trace-consequence-review.mjs) runs after commitment. It rejects incomplete or oversized panels, illegal continuations, mismatched leaves, incorrect terminal perspectives, invented cutoff outcomes and root visits inconsistent with the complete traces. It then uses the existing independent AND/OR certificate construction and replay checker, bound to task history, actor and horizon.

A checked failure certificate at the defender's turn supplies a legal reply preventing the stated bounded-mate objective. Review records whether that candidate/reply prefix appears in the investigation. An absent prefix means **verified defense not sampled**, not proof of a full-game loss, a uniquely best reply, or a particular neural defect. Located cutoff paths can be associated with a verified candidate consequence without claiming that truncation caused the model's preference. Exhausted proof construction/checking remains unknown and supplies no teaching experience.

Current feedback still covers bounded forced mate only. Calibrated position-evaluation error, exchange/compensation, sacrifice payoff, delayed credit and learning from these richer traces remain unfinished. Structured diagnostic records are not physiological memory updates.

Use the [archived source and command record](../../../archive/early-development/research/reports/monte-carlo-review-software-2026-10-06/report.json) for the original software probe.
