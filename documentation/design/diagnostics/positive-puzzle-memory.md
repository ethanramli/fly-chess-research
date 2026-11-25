# Volume 1, Failed Attempts: Does the first positive event improve the taught move?

Ran on 2026-10-06. Result: [puzzle memory diagnostics](../../../research/reports/puzzle-memory-diagnostics/README.md).

This plan reads the saved memory from a completed pilot. Start only after the pilot and its independent record audit finish.

## Question and frozen interventions

Use the local diagnostic to select the first verified Qh7# event for replay. Final scores after several events cannot isolate what the first event changed. [Local diagnostic](../../../archive/early-development/research/reports/positive-puzzle-ranking-local-diagnostic-2026-10-06/README.md)

[Probe](../../../archive/early-development/research/source-archives/codebase-before-2026-10-07/.codebase/scripts/probe-positive-puzzle-memory.mjs) independently assesses all legal moves under six specified memory states: the fixture's original pre-teaching memory, the complete first-event memory, first-event PAM02 gains with other gains restored to their original values, first-event PPL103 gains with other gains restored, final memory and final memory restored again. These are artificial computational memory interventions, not learning trials or modeled physiological silencing. Existing topology, signs, neuron identities, readout, encoder and nonplastic parameters remain unchanged. No calculated update or new feedback is supplied.

Predictions to distinguish: the first positive event may improve Qh7#'s relative preference but later teaching erase it; its effect may be shared across unrelated candidates; or its contribution may fail to change ranking even before later feedback. A PAM-only gain restoration isolates the stored contribution under this model, not the biological necessity of PAM circuitry. No direction or threshold is fitted after outcomes.

## Validation and resource boundaries

Pin pilot report/audit/receipt/mapping/source hashes and verify all original inputs/sources. Require the source receipt's independently verified success/PAM02 channel and exact before-memory binding. Verify root IDs on the full released sparse graph. Assessments freeze adaptation and preserve task/history; baseline/final/restored assessments must reproduce the original records exactly. Archive all six gain arrays and root rankings, not only winning choices. No held-out family participates in this diagnostic.

Six all-legal sweeps on the 26-move KQK training fixture require 156 neural presentations, bounded at 192 per invocation. The runner uses atomic per-intervention checkpoints, resumability, 768 MiB RSS/256 MiB free memory guards and CPU duty 0.5. Preserve interruption files and resume into a new directory from the last published intervention; incomplete checkpoints are unacknowledged.

```powershell
node --max-old-space-size=256 .codebase/scripts/probe-positive-puzzle-memory.mjs --run research/reports/positive-puzzle-pipeline-v1-2026-10-06 --out research/reports/positive-puzzle-memory-probe-2026-10-06 --cpu-duty 0.5
```

An independent evidence audit must check intervention gain masks, pinned receipts, complete legal sets, score arithmetic and original-score restoration after execution. Auditing recorded computations does not independently validate full-graph inference or biological dynamics.

The outcome can guide a separately frozen representation/coverage test using training evidence. Neither replay nor familiar repair establishes the original objective's learned strategic evaluation, richer consequence use, unfamiliar/counterfactual reasoning or broader adaptation.
