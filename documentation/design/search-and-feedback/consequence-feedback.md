# Volume 1, Experimental Process: Can a teacher verify moves after search?

Ran on 2026-10-05. Result: [search and feedback report](../../../research/reports/search-and-feedback-checks/README.md).

The new `experience-feedback.mjs` reviews the committed move and a bounded, label-blind selection of alternatives after search finishes. The verifier receives the preserved task history and correct actor perspective. Its results never enter the brain evaluator or search. Every claim states a mate horizon and proof budget. Search estimates, visits and independently verified consequences have separate fields.

Implemented diagnostics: generated-but-unvisited alternatives that independently satisfy the objective; omitted legal candidates when reviewed and verified; an avoidable bounded-objective miss only when an independently verified alternative succeeds; search rescuing an initially preferred move that misses the objective; observed cutoffs without invented line attribution. Unsupported causes stay undetermined. Root statistics alone do not prove misvaluation, a missed refutation or the reason a sacrifice was rejected.

Reviewed moves supply tagged committed-choice or teacher-counterfactual experience records. Unknown verification supplies no teaching experience, including no implicit safe/omission trial. Each counterfactual is an additional exposure for future accounting. These records have no neural delivery yet. A complete training system still needs exchange/compensation assessment, delayed credit, a validated adaptation mechanism, disjoint-family evaluation, and improved unfamiliar-position choices under matched search budgets.

The original review used at most 4 moves, 4,096 construction nodes total and 1,024 nodes per candidate, without a time deadline. Its round-state v2 checkpoints and raw results remain preserved. The next section describes the separate replay budget.

## Replayable certificates

Current known mate consequences require an AND/OR certificate and a separate replay checker. Attacker success needs one winning move; defender success requires all legal defenses to succeed. Attacker failure requires every candidate to fail within the horizon; defender failure needs one verified escape. Draw and exhausted-horizon leaves fail only this bounded mate objective, not the whole game. The checker binds position, complete PGN history, actor and horizon, reconstructs legal moves, rejects missing/duplicate branches, and validates every required leaf. It imports no search, proof-construction or brain evaluator code; both tools still use the same chess.js rules library.

Defaults remain four reviewed candidates, 4,096 construction nodes total and 1,024 per candidate. Replay has a separate per-candidate node cap equal to its construction allowance; report construction and checking counts separately. Each construction and checking stage also has a 2,000 ms soft deadline (`--proof-ms`); legal-move generation already running cannot be interrupted. Exhaustion of either stage leaves the consequence unknown, with no teaching event. Time limits can affect reproducibility on a loaded computer. Atomic round-state v3 pins the additional sources and time settings; old checkpoints are rejected rather than reinterpreted. Certificate hashes tie each teaching record to its evidence; they do not assign neural credit.
