# Volume 1, Failed Attempts: Does resetting shared memory restore the right choice?

Ran on 2026-10-05. Result: [puzzle memory diagnostics](../../../research/reports/puzzle-memory-diagnostics/README.md).

2026-10-05. Diagnostic interventions only; no learning rule is changed.

The [overlapping board/action association](../chess-input/board-action-association.md) failed acquisition and reversal choices despite causal response changes. Shared directly stimulated KCs were one possible source of interference. This [frozen replay specification](../../../archive/early-development/research/data/chess-memory-ablation-v1/protocol.json) tests whether removing their *stored efficacy changes after training* rescues choice. It does not test what would happen if common-cell activation or plasticity were absent during acquisition.

Each original informative seed's acquisition and reversal state is replayed under five interventions: all saved efficacy; only action-unique cells' changes; only shared cells' changes; only other cells' changes; and naive memory. Categories depend solely on presynaptic KC membership in the original directly stimulated A/B sets, not outcomes. Existing plastic edges may share a KC, so mask counts refer to edges. Other KCs can be activated recurrently; membership does not claim to classify natural sensory representations or all active cells.

Interventions restore saved gains in selected categories and reset the remainder to 1. They preserve identities/topology/signs and every nonplastic parameter. Event metadata remains from the source snapshot except naive memory, which has zero events. These are artificial causal resets, not teacher feedback, natural forgetting, a biological eligibility mechanism or trained checkpoints for deployment. No gradients, new rewards or `memory.observe` calls run. Do not turn an intervention mask into a plasticity rule without independent mechanistic evidence.

The original GF calibration and clipped decoder stay fixed; all raw/signed signals and MBON diagnostics remain available. Every all-memory and naive-memory replay must reproduce original responses exactly. Each completed intervention has an atomic checkpoint and immutable input/source/model/mapping/calibration identity. The sparse serial driver uses heap 256, RSS/free-memory guards and duty pacing; resume requires a new directory and matching identities.

```powershell
node --max-old-space-size=256 .codebase/scripts/ablate-chess-memory.mjs --out research/reports/chess-memory-ablation-v1-2026-10-05 --cpu-duty 0.5
```
