# Neural learning and memory experiments

These pages test whether a fixed neural circuit can learn, keep, and change an association. Each plan states the change, the comparison, and the result that permits the next step. A pass is only a computational prerequisite; it does not prove a fly model or chess reasoning.

This topic records candidate neural learning rules and tests of association, retention, and reversal. Read [Gamma4 association and reversal tests](gamma4-association-tests.md) first for the early benchmark and its failures. Passing a computational prerequisite does not establish biological validation or useful chess learning; earlier failures remain part of the record.

- [Memory interference plan](memory-interference.md) compares keeping earlier answers, learning new ones and changing an answer when its consequence changes.

## Association prerequisites

- [Gamma4 association and reversal tests: V1 and V2 failed](gamma4-association-tests.md)
- [Gamma4 plasticity prototype: mechanism and limitations](gamma4-plasticity.md)
- [MBON choice decoder: computational association prerequisite passed](mbon-choice.md)
- [Positive feedback association: V1 failure and balanced V2 prerequisite](positive-feedback.md)
- [Local recovery experiment: matched exposure comparison](recovery-comparison.md)
- [Reversal mechanism: source evidence and implementation limits](reversal-mechanism.md)
- [Compartment memory: proposed preservation, recovery and timing diagnostics](compartment-memory-diagnostics.md)

[Current status](../../current-status.md) Â· [All design topics](../README.md)

## Mechanisms and assay infrastructure

- [Delayed source-rule eligibility candidate and remaining interference](delayed-reversal-credit.md)

- [Bidirectional plasticity without freezing: analytical failure modes, primary evidence and untested replacement specification](bidirectional-plasticity-without-freezing.md)
- [Assay infrastructure review](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-08-bidirectional-assay-infrastructure.md): preflight-only software utilities; local signal/anatomy and resumable graph integration remain blocked.

- [Bidirectional plasticity assay protocol v2](../../../archive/early-development/research/data/bidirectional-plasticity-assay-v2/README.md): identity-pinned static preflight; blocked before graph execution.

- [Bidirectional assay protocol v3](../../../archive/early-development/research/data/bidirectional-plasticity-assay-v3/README.md): matched retention probes, long alternating schedule and explicit reversal blocker.

- [Independent assay receipt auditor](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/.codebase/scripts/puzzle-learning/audit-bidirectional-plasticity-assay.mjs): static post-run verification of certificates, control signals, exposure, checkpoints, and gates; not run.

- [Independent infrastructure review](../../../archive/early-development/research/reports/bidirectional-assay-infrastructure-review-2026-10-08/README.md): original fixtures pass, but inert checks expose recovery, disabled-state isolation, behavioral-audit and contextual-gate defects; training remains blocked.


- [Repaired v4 infrastructure](../../../archive/early-development/research/data/bidirectional-plasticity-assay-v4/README.md): 195/195 fixture tests pass; explicit recovery stages, whole-slot disabled isolation, bound rankings/margins and measured-cue reversal contract; actual graph learning remains blocked.


- [Gamma2 timing candidate: 122 existing edges, static evidence and remaining mechanism work](../../../archive/early-development/research/reports/plasticity-timing-candidate-2026-10-09/README.md).

- [Local event timing numerical candidate](local-event-timing-candidate.md): disconnected hypothesis; numerical reversibility checked, retention and graph integration unresolved.

- [Rate-compatible dopamine response components](dopamine-response-components.md): source-motivated local filters; feedback-path and retention validation unresolved.

- [Integrated rate-timing candidate and static feedback-path audit](rate-timing-plasticity-candidate.md): numerical time integration checked; no graph learner validation.

- [Full-frame rate timing memory adapter](rate-timing-memory.md): inert continuation/disabled checks; actual graph and assay integration pending.

- [Conditional retention and revisability without freezing](conditional-retention-without-freezing.md): analytic inactive-cue protection, finite scalar reversal and limits under overlapping activity.

- [Read-only gamma2 neural overlap result](../../../archive/early-development/research/reports/gamma2-neural-overlap-v1-2026-10-09/README.md): actual cue separation improved with fixed parameters; learning and retention still untested.

- [Curriculum association assay](curriculum-g0-assay.md): the original serial receiver prerequisite, matched controls and checkpoint recovery.
- [Reversal-history diagnostic](g0-reversal-history-diagnostic.md): a paired test that keeps or resets memory after the audited reversal failure.
- [Restart memory-fixture report, 2026-10-31](../../../research/reports/overnight-memory-plasticity-2026-10-31/README.md): local/slow candidates failed; bounded-readout capacity and missing event-audit evidence require a prospective repair.
- [Long-term-memory continuation](../../../research/reports/memory-retention-continuation/README.md): completed coupled/cascade/reservoir comparisons, preserved joint failures, static anatomy and prospective delayed-retrieval/consolidation requirements. No selected rule or graph learning.
- [Long-term memory comparison](long-term-memory.md): live external-memory comparison plan and its limits.

- [neuron-reader design review, 2026-10-31](../../../research/reports/neuron-reader/README.md): researcher-chosen name for Readout v1; passive-recording specification recommended, signed chooser unresolved; no implementation or experiment.
- [neuron-reader repair plan](neuron-reader.md): each critique mapped to a concrete module change/check; exact cell roster, two-function interface, fixed observable/pooling and explicit unresolved scoring decisions.
- [Overnight Eyes/reader repair goal](overnight-eyes-reader-repair-goal.md): bounded execution brief for MBON05 sign verification and Eyes/reader checks, with blocker-first repairs and three iterations per workstream.

## Memory tests and recent proposals

- [Engineered memory test](engineered-memory-test.md): one plan containing the v2-to-v8 proposals, review proposal, and run-file contracts. The linked report owns all results.
- [Fly connections memory](fly-connections-memory.md): one plan containing the proposal, revisions, gates, and run-file contract. Its dry-run failure and stop decision are in the [report](../../../research/reports/fly-connections-memory-v1-2026-11-07/README.md).
- [Three-board feedback test, 2026-11-14](three-board-feedback-test-2026-11-14.md): proposal awaiting approval. Compares the current circuit with a quiet, rescaled one on three development boards, using correct, swapped-label and learning-off lessons, and states when to expand to 12 boards, drop the approach, or call it inconclusive. See the [scale check](../../../research/reports/fly-connections-memory-v1-2026-11-07/calibration-replay-2026-11-14/README.md).
- [Replay diary memory design, 2026-11-17](replay-diary-memory-design-2026-11-17.md): Volume 3 memory design, not built. The diary stores only the input and pulse of lessons the fly received, re-plays one random old lesson after each new lesson into the fly's own learning rule, and is removed before every test. Compares seven designs and defines tests and failure conditions before any data. See the [independent reviews](../../../research/reports/replay-diary-design-review-2026-11-17/README.md).

[Current status](../../current-status.md) Â· [All design topics](../README.md)
