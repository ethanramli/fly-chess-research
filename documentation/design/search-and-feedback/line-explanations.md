# Volume 1, Experimental Process: Can a teacher explain a delayed payoff from a checked line?

Ran on 2026-10-06. Result: [search and feedback report](../../../research/reports/search-and-feedback-checks/README.md).

[verified-line-explanation.mjs](../../../archive/early-development/research/source-archives/codebase-before-2026-10-07/.codebase/src/lowram/verified-line-explanation.mjs) independently binds and rechecks the existing certificate before replaying an illustrative branch on a separate board. It records the actual move/capture sequence, fixed material accounting, prior attacker choices and whether a defensive move was the only legal reply. Unknown outcomes produce an empty explanation with teaching disabled. A forged certificate cannot create a payoff claim.

Material units are a declared teacher rubric (pawn 1, knight/bishop 3, rook 5, queen 9, king 0), not physiological reward units or a complete position assessment. Temporary material loss and eventual mate are separate facts. A winning line containing a concession does not show that the concession was necessary, uniquely best, or rejected by the model because of material. The full replay-checked certificate covers required defensive branches; the displayed branch is illustrative, not a replacement for that proof.

The experience planner attaches this explanation only after commitment and independent verification. The policy never receives it during search. The current neural receiver still receives the existing coincident cue/experimental reinforcement interface; it does not translate prose/diagnostics into calculated parameter updates. Learning from semantic feedback, validated delayed credit and broader physiological adaptation remain unresolved.

The [replay clip plan](consequence-clips.md) covers preparing individual experiences from the line.
