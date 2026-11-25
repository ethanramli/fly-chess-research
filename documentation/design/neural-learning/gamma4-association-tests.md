# Gamma4 association and reversal test

Teach the model one correct choice and then teach the opposite choice. Before interpreting the test, trace whether each proposed feedback cell can send an increasing or decreasing signal along existing edges to the learning circuit. A missing path blocks that interpretation. [Report](../../../research/reports/puzzle-memory-diagnostics/README.md)

**Chapter/question:** Volume 2, *The Classroom*: can verified feedback change a fixed gamma4 choice and reverse it when the rewarded cue changes? **Status:** completed computational plan; both V1 and V2 failed the frozen acceptance gate. This page keeps the plan; reports own results.

## Conditions

Each seed uses two disjoint synthetic 52-KC cues. The fixed decoder chooses the cue with the lower response from the mushroom-body output neuron (MBON). The difference in the two responses tells us which cue the decoder would choose. Training explores uniformly 50% and follows that preference 50%; evaluation is greedy. Four trials reward the initial target, then 12 reward the other target. Delay from cue to the PAM dopamine neurons is 0.5 model units; the pre-trial interval is 10 units. Six V1 seeds are `1,17,47,89,131,211`; V2 uses new seeds `503,947,1601,2357,3511,5003` and samples A and B once before each phase without consulting the target.

Compare contingent feedback, no feedback, phase-wise pulse-count-matched shuffled feedback, and plasticity disabled. Only the selected cue can update. Record baseline, acquisition, retention after 60 model units, reversal, memory erasure and restoration. Probes do not update. Preserve graph and nonplastic hashes and exact pulse counts.

Pass requires every seed to acquire and reverse correctly, reversal change greater than shuffled feedback, exact reset/restoration, unchanged controls and preserved wiring. Use one-sided sign tests with alpha 0.05; ties count and no single p-value replaces the gates. Do not change trial counts or cutoffs after data.

## Command

```powershell
node --max-old-space-size=256 .codebase/scripts/validate-learning.mjs --out runs/association-validation-001 --cpu-duty 0.5
node --max-old-space-size=256 .codebase/scripts/validate-learning.mjs --protocol research/data/association-validation-v2/protocol.json --out runs/association-validation-v2 --cpu-duty 0.5
```

Use a new output directory for `--max-trials N` resumes. Checkpoints pin graph, annotation, protocol, mapping and source hashes; an interrupted trial resumes from the prior complete checkpoint.

## Result

[V1 report and audit](../../../archive/early-development/research/reports/association-validation-v1-2026-09-30/report.json) · [V2 report and audit](../../../archive/early-development/research/reports/association-validation-v2-2026-09-30/report.json)

## Limits

Synthetic cues, direct stimulation and the fixed decoder are not natural reward, chess transfer or biological validation. Any mechanism change needs a new frozen comparison.
