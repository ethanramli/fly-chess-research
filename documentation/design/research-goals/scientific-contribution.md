# What FlyChess could establish

On 2026-10-10 the researcher restated the question as "could a simple organism achieve reasoning?" The project tests a computer model built from fruit-fly wiring. The focused question is "Can a connectome-constrained system, starting from scratch, develop useful position evaluation through modeled plasticity and consequence feedback, then apply it to unfamiliar positions?" [Research plan](restart-plan-2026-10-30.md)

A passing study would establish what the specified model, learning rule and declared interfaces can do on the chosen tasks. A result within chess supports an inference within chess. A claim about the living fly or across domains needs different evidence.

## What to compare

- Test whether independently verified feedback causes lasting changes through the model's own mechanism. Compare absent, matched shuffled and disabled learning. Use reset and restoration to test whether the stored change matters.
- Require useful choices among all legal moves. Report unaided and fixed-search-budget choices separately. Test unfamiliar families and counterfactuals that change the consequence while preserving surface similarity. Compare simple learners, memory lookup and search-only controls at matched information and cost.
- Test concepts separately before testing a new problem that requires combining them. Cover misleading cues, sacrifices and delayed consequences under verified defense. Pin training, validation and final families separately. [Transfer and combination tests](transfer-and-combination-protocol-2026-11-03.md)
- A topology claim needs degree-preserving shuffled wiring and matched learning, inputs, readout and budget. Use component interventions to isolate a pathway. A negative result bounds the tested setup. A reusable audited consequence benchmark can contribute even if the benchmark exposes a limit.

## Playing strength and prior work

Earlier discussions proposed outperforming trained and untrained human chess players. A later comparison would define each group, task families, sample size, time and tool allowances, scoring and uncertainty in advance. The long-term 2000 Elo target measures playing strength separately. [Original performance framing](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/design/research-goals/scientific-contribution.md) · [Rating plan](../evaluation-and-performance/elo-calibration.md)

Self-play, connectome-constrained neural predictions and mushroom-body memory models already have published precedents. The researcher referred to another project as “Cesp6's fly chess”. Its pinned code uses outcome and search targets as well as move imitation, plus checkpoint selection. FlyChess tests verified, consequence-sensitive transfer through its declared endogenous mechanism. An explicit topology comparison and a bounded novelty claim remain separate. [Source-to-solution register](../../../research/literature/source-solution-register.md) · [Novelty search](../../../research/literature/novelty-search-2026-10-29/README.md)
