# FlyChess: one-page outreach summary

FlyChess asks whether a model wired like a fruit fly can learn from its choices and use what it learned on unfamiliar chess boards. The early tests found learning on familiar examples. The project is paused after the first memory checks failed to establish selective learning and transfer. The next proposed graph check asks whether verified feedback can bring a safe capture to the top of the model’s ranking. [Current research status](../../../documentation/current-status.md)

Prepared 2026-09-30. Earlier evidence recorded on 2026-11-09.

## Design commitments

- Preserve released neuron identities, sparse graph topology, and fixed sign conventions.
- Keep teacher feedback separate from internal adaptation: the teacher supplies experiences and consequences, while any lasting change must arise through an explicitly modeled and biologically motivated mechanism inside the simulation.
- Distinguish external search, verified task feedback, neural feedback, persistent learning, and held-out transfer.
- Use bounded, resumable experiments that fit a laptop with about 8 GB total RAM and as little as 3 GB available.
- Retain failed experiments and use disjoint validation/test families; do not tune on final tests.

## Earlier prototype evidence

The following results predate the 2026-10-30 research restart and are historical engineering evidence, not the current project status.

1. A sparse full-graph supervised baseline and inference path run within the laptop budget. This is an engineering comparison, not endogenous biological learning.
2. A record-only puzzle round uses a separate hypothetical board, bounded search, independent mate verification, and atomic checkpoints. In the fixture it selected `Qh7#` and recorded `+1`, while explicitly reporting that no feedback was applied to neurons and no learning occurred.
3. A gamma4 mushroom-body prototype maps 1,056 existing KC-to-MBON edges and 22 PAM08 neurons from pinned annotations. It implements a local, timing-dependent efficacy state while preserving wiring and nonplastic parameters.
4. In a frozen six-seed follow-up with balanced cue sampling, contingent feedback strengthened the rewarded preference in 6/6 runs. Erasing/restoring the stored efficacy removed/recovered the effect, while nonlearning controls stayed fixed.

The six-seed association follow-up strengthened the rewarded preference in 6/6 runs, but only 3/6 selected the new target after reversal, so its full acceptance test failed. The record-only puzzle round did not apply feedback to neurons or learn. These results do not establish a biologically justified reward pathway, chess learning, or transfer.

## Why the first memory test stopped

On 2026-11-09 the declared test put the safe capture first on one of three development boards. The later exact search found settings for all three after the gate failed, and no independent review checked that follow-up. Neither reward-only nor valence feedback put a safe capture first on those boards. No full revision-4 learning run is recorded and the sealed games remain unused. [Stop report](../../reports/fly-connections-memory-v1-2026-11-07/README.md)

## Questions for expert feedback

1. Which identified pathways and annotations could support a defensible reward interface for the released graph without inventing neuron roles?
2. Which local plasticity and reward-omission mechanisms are supported strongly enough to test as explicit approximations?
3. What minimal association, retention, omission, and reversal controls should precede any chess interpretation?
4. How should sensory and action mappings be justified so that the connectome constraint remains scientifically meaningful?

## Project evidence

- [Project overview at the pre-cleanup baseline](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/project/project_overview.md)
- [Feedback-driven learning direction](../../../documentation/design/research-goals/feedback-learning.md)
- [Mushroom-body learning prototype](../../../documentation/design/neural-learning/gamma4-plasticity.md)
- [Association validation and failed gates](../../../documentation/design/neural-learning/gamma4-association-tests.md)
- [Puzzle-feedback round](../../../documentation/design/puzzle-learning/record-only-round.md)
