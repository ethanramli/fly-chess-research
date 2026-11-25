Volume 2, *The Classroom*, chapters 3 and 5. Can a bounded learning rule remember one association while learning another and then reverse only the answer that changed?

# Synthetic memory assay

Ran on 2026-10-31. Result: [Memory plasticity development report](../../../research/reports/overnight-memory-plasticity-2026-10-31/README.md).

## Inputs and comparisons

Use 200 Kenyon cells with 20 focal cells, seeded synthetic patterns, fixed approach-minus-avoid output, and logistic choice temperature 0.1. Vary focal overlap, weight sharing, background activity and whether the two associations agree. The informative condition gets verified consequences of its own choices. Compare absent feedback, matched shuffled feedback and disabled plasticity. Keep the schedule and unknown trials matched. Use a separate table as a positive control and identical full inputs with opposite answers as an information-conflict control.

Each condition gets 144 trials with 18 unknowns. Give 24 acquisition trials, 48 interference trials, 24 reversal trials, 24 post-reversal trials and 24 final trials. The held-out sets use seeds 9001–9024 at the original size and seeds 9101–9112 with 400 cells and 40 focal cells. Development uses seeds 1001–1012. Freeze a candidate before either held-out set is opened.

Compare the original recovery rule and floor-only rule, then the new local eligibility rule. The first rule predicts recovery toward baseline on inactive edges. The floor-only rule predicts a ceiling on recovery after reversal. The local candidate protects inactive cells with a trace and limits gain movement to the bounded local rule. The later reciprocal version adds the punishment-side dip. A fast and slow store is eligible as a second family only if the first acquires the association and then fails retention. [Original acceptance plan](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/reports/overnight-memory-plasticity-2026-10-31/acceptance-plan.md)

## Passing cutoffs

The 28 cells with gates use weights 0 and 0.5 and background 0 and 0.1. Include overlap 0, 0.1 and 0.25 for both relations, and 0.5 for congruent relations. Report the rest. A correct choice has a positive score margin, defined as the good score minus the bad score. Normalize by `1.6 * (1 - weight)`. Retention divides the first association's post-interference margin by its positive acquisition margin. No acquisition counts as failed retention.

| Requirement | Cutoff |
| --- | --- |
| First association and new associations | Median normalized margin at least 0.40 and correct choices in at least 90% of seeds at their checkpoints. |
| Retain the first association after interference | Median retention at least 0.70 and correct choice in at least 90% of seeds. |
| Revise the first association | Median normalized margin at least 0.40 and at least 90% correct at each of the three post-reversal checkpoints. |
| Beat controls | Paired informative margin gain of at least 0.20 over each control in at least 90% of seeds. Absent and disabled gains must stay fixed. |
| Preserve the other association | Correct after reversal in at least 90% of seeds. |

Check integration error below 1e-6, inactive drift below 1e-9, stale-trace change below 1e-3, and smaller updates after a delayed pulse with the same direction. Require exact restored state, independent copies, no update for rejected or unknown outcomes, and unchanged wiring and signs. Before new-candidate evaluation require that the known rules show their predicted failure modes, the positive control passes solvable cases, the information-conflict control stays near chance, and realized overlap and shuffled schedules match the design. [Original fixture and validity checks](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/reports/overnight-memory-plasticity-2026-10-31/assay-spec.md)

## Versions and run commands

| Version | What changed | Original record |
| --- | --- | --- |
| Bounded local memory | Fixed fixture sizes, gate order, score normalization and local traces. | [Candidate specification](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/reports/overnight-memory-plasticity-2026-10-31/candidate-spec.md) |
| Reciprocal and slow memory | Test the reciprocal signal, then two slow rates. Stop after two mechanism families or six repair loops. | [Comparison changes](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/reports/overnight-memory-plasticity-2026-10-31/acceptance-plan.md#L216) |
| Capacity check | Bound the best static score that keeps the other answer correct. Use a lower-overlap witness as a feasibility check. | [Fixed-readout bound](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/reports/overnight-memory-plasticity-2026-10-31/readout-bound-spec.md) |
| Receipt repair | Record every choice, activity and update, check its certificate and replay the saved path independently. | [Repair specification](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/reports/overnight-memory-plasticity-2026-10-31/receipt-repair-v2-spec.md) |

The [verification receipt](../../../research/reports/overnight-memory-plasticity-2026-10-31/verification.json) records the pinned commands. The original assay command used the following arguments. Its runner is available at the [baseline tag](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/.codebase/scripts/neural-learning/run-memory-assay.mjs).

```sh
node --max-old-space-size=256 .codebase/scripts/neural-learning/run-memory-assay.mjs --mode MODE --rule NAME --seeds GROUP --out DIR --report DIR
```

Mode was `validity` or `grid`. The groups were `dev`, `h1` and `h2`. Bound each grid to 30 minutes elapsed, 2,048 MiB resident memory, 256 MiB Node heap, and 0.5 CPU duty between cells. Keep the recovery source and audit identities. A pass prepares a later graph question within the tested fixture. A validated learning rule for the full model requires separate evidence.
