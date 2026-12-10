# Memory handoff (2026-11-07)

**Read this before memory work.** The model must learn through a declared memory system, retain earlier lessons while learning new ones, and choose from all legal moves on unseen boards. This page states requirements; it records no result and authorizes no run.

The researcher said: “The memory may help the fly remember. It must not supply the intelligence we later attribute to the fly.”

## Required properties

1. **Causal learning:** verified feedback changes the declared memory through the model's pathway after the choice. Scoring uses unchanged memory.
2. **Retention:** after learning B, the model retains A, or the experiment measures the stated capacity limit.
3. **Generalization:** on unseen boards, the model ranks useful moves over all legal moves, not a selected candidate subset.
4. **Controls:** learning-on must be separated from learning-off, shuffled feedback, fresh memory, simple learning, input similarity, and exact recall. An engineered store is a disclosed aid and must beat lookup-only and raw-eye controls.

On 2026-12-10 the researcher placed property 3, and the lookup-only, raw-eye and exact-recall controls of property 4, in Volume 3 reasoning: "thats already in reasoning territory." The memory is judged on properties 1, 2 and the remaining controls of 4. [History](../../history.md#memory-finished)

The model claim and biological claim stay separate. A result can support the tested computational model without showing that a living fly learns or reasons.

## Current design boundary

Use Eyes v2 with zero input collisions, verified certificates, frozen scores during choices, fresh state per comparison, disjoint training/development/locked sets, fixed trial counts and seeds, saved hashes and receipts, and independent replay. Unknown certificates deliver no feedback. Any engineered memory is removed or reset before the relevant test and is reported as an arm.

The transfer and combination [protocol](transfer-and-combination-protocol-2026-11-03.md) owns Phase B/C details and exact cutoffs. The [science rules](science-rules.md) govern approval and stopping. Earlier requirements and corrections remain at the [before-cleanup-2026-11-24 tag](https://github.com/ethanramli/fly-chess-research/tree/before-cleanup-2026-11-24).
