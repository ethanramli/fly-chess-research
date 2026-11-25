# Volume 1, Failed Attempts: Did gain recovery revive a rejected move?

Ran on 2026-10-06. Result: [puzzle memory diagnostics](../../../research/reports/puzzle-memory-diagnostics/README.md).

This plan replays one saved event at a time to see why a rejected move can return to the top. [Frozen protocol](../../../archive/early-development/research/data/recovery-causal-v1/protocol.json)

Adaptive review failed with five previously reviewed mistakes returning to the top. A read-only decomposition found recovery of old-action-associated gains at every revival, but that correlation could not establish causation. This follow-up replays the five saved training events (attempts 4–8), preserving the exact encoder, full graph, readout and all 26 legal candidates.

Three conditions start from each event's recorded pre-update state and recorded local activity:

- Recorded post-update gains: reproduce the saved full-root response exactly.
- Suppress-positive: keep recorded depression, replace every positive net gain change with its pre-event gain.
- Remove-recovery-term: recompute the single event as `clip(g + eta * D * k)`, omitting `eta * D * (g - 1)`.

The latter two are artificial interventions, **not learning rules proposed for biological acceptance**. They use saved neural activity, not teacher-chosen deltas or new trials. No source memory, completed gate, wiring, sign or unpermitted parameter changes. No retraining, candidate exclusion or decoder calibration. Recurrent transmission then runs afresh from zero for each candidate. Persistent state stays unchanged during measurement.

Measure which revived mistakes remain preferred, actual full-root choices and independently verified mate outcomes. Preventing a selected revival while leaving another mistake preferred identifies a numerical contribution to that event, not a useful task repair. Event selection comes from the failed training trajectory; it supplies no unbiased generalization estimate. The experiment does not establish a rescued training trajectory, biological necessity or unfamiliar-position transfer. No feedback is delivered during this replay.

Fifteen jobs, at most 512 presentations per invocation, serial sparse full graph, heap 256/duty 0.5 and existing resource guards. Atomic checkpoints after each job allow exact resume into a new directory. The independent auditor reconstructs both interventions, all legal coverage, ranking arithmetic, recorded reproductions, certificate binding and source identities. A one-job resumed replay tests checkpoint fidelity.

```powershell
node --max-old-space-size=256 .codebase/scripts/probe-recovery-causal.mjs --out research/reports/recovery-causal-v1-2026-10-06 --cpu-duty 0.5
node --max-old-space-size=256 .codebase/scripts/audit-recovery-causal.mjs --run research/reports/recovery-causal-v1-2026-10-06 --out research/reports/recovery-causal-v1-2026-10-06/audit.json
```

The current source-derived rule is unchanged. A positive causal result would justify testing its recovery behavior and representation separately when designing a supported replacement; it would not justify installing either artificial intervention as the learner. Long-delayed attribution, richer feedback, unfamiliar/counterfactual tests and broader adaptation still need implementation and validation.
