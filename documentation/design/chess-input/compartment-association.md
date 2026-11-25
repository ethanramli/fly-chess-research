# Volume 2, To Learn: Can four matched inputs support two learned choices?

Ran on 2026-10-06. Result: [chess input comparisons](../../../research/reports/chess-input-comparisons/README.md).

2026-10-06, frozen before full-graph conditioning. The [input hypothesis](compartment-encoder.md) is an engineering comparison motivated by audited training-fixture diagnostics. The original reasoning goal remains unfinished; neither a two-cue result nor a projected input invariant substitutes for useful puzzle learning and unfamiliar/counterfactual transfer.

## Protocol and controls

[Protocol](../../../archive/early-development/research/data/compartment-input-association-v1/protocol.json) declares fresh seeds 17011, 17033, 17057, 17087, 17111, 17137; original relational input, candidate-conjoined input, eligible-pool-balanced input, and both factors. Run each variant serially from naive memory under the same five conditions: informative two-valence, punishment-only, absent, cue-valence-balanced shuffled and disabled plasticity. There are 480 teaching presentations and 840 planned model evaluations per variant (1,920 and 3,360 across all four), with a 960-evaluation bound per run.

Four acquisition/twelve reversal trials, fixed identified channels, local rule, eight-update dynamics, initialization, readout polarity, tolerance and alpha retain the earlier association specification. Physical input dose is now fixed to the puzzle representation's 14 cells/current 1.5/total 21, rather than assuming the earlier 64-cell/current 24 prerequisite transfers. All four variants share that dose. Original pooled stimuli reproduce relational V2 exactly for the same seed. Candidate conjunctions reuse individual public relational features, not a whole-board identifier or an answer label.

Eligible-pool projection selects seven PAM02-origin cells first and seven additional PPL103-origin cells. Shared membership is recorded; these are not anatomically independent pools. The mapping and rule are unchanged. Cue construction uses no neural outputs or feedback. The [preflight report](../../../archive/early-development/research/reports/compartment-input-preflight-2026-10-06/report.json) checks all 48 planned cues on the pinned mapping and confirms dose; it is software evidence only.

Per-variant acceptance retains all six strict acquisition/reversal choices, ranking sign switches, phase effects exceeding matched absent/shuffled controls by one-sided sign test p < 0.05, exact persistence/reset/restoration, disabled invariance, population pulse counts and fixed wiring/nonplastic invariants. Pending-receipt recovery must be independently audited before acceptance. Punishment-only remains descriptive. No completed gate is tuned. Four separate per-variant passes are not a between-variant significance test; all outcomes must be reported, and a selected proposed repair needs separately frozen confirmation rather than a multiple-comparison success claim.

This is counterbalanced association, not chess consequence truth: cues are public board/action contexts whose valence reverses experimentally. Unknown puzzle outcomes are outside this task. Future puzzle integration retains independent consequence verification and unknown-no-event handling.

## Implementation and execution

[Runner](../../../archive/early-development/research/source-archives/codebase-before-2026-10-07/.codebase/scripts/validate-compartment-input.mjs) and [independent auditor](../../../archive/early-development/research/source-archives/codebase-before-2026-10-07/.codebase/scripts/audit-compartment-input.mjs) are separate copies of the frozen balanced-feedback experiment, with variant identities and new input construction. They pin the preserved V1 failure and passing V2 report/audit, keep all neural-rule/readout/dynamics source identities and require fresh seeds. The auditor independently reconstructs relational geometry, canonicalization, conjunctions, eligibility projection, schedules, local arithmetic and gates without importing model, encoder or decoder implementations. Its evidence scope is recorded computation, not independent graph propagation or biological validity.

```powershell
node --max-old-space-size=256 .codebase/scripts/validate-compartment-input.mjs --variant original --out research/reports/compartment-input-original-2026-10-06 --cpu-duty 0.5
```

Repeat only after terminal completion, using `--variant conjoined`, `balanced`, and `conjoined-balanced`, each in a new directory. Do not run simultaneous full graphs. Audit each complete report with `audit-compartment-input.mjs --run DIRECTORY --out DIRECTORY/audit.json`. Resume a published pending-receipt checkpoint into a fresh directory using the same variant/settings and `--max-trials 1`; compare with `--prefix` before claiming recovery.

Sparse serial execution, 256 MiB V8 heap, 768 MiB RSS/256 MiB free-memory guards, streamed receipts, atomic memory+pending-record checkpoints and CPU duty 0.5 remain in force. Preserve partial publication failures and resume only from the last published checkpoint with unchanged identities.

At freeze, 86 project tests and the 48-cue preflight pass; runner/auditor syntax checks pass. No full-graph result exists yet. No new dependency, dense tensor, workers, natural sensing/reward claim or whole-model learning mechanism is introduced. Primary-source mechanism evidence and engineering departures remain documented in the [source register](../../../research/literature/source-solution-register.md).
