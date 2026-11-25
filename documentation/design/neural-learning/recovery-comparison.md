# Local recovery comparison

Ran on 2026-10-05. Result: [Recovery comparison](../../../archive/early-development/research/reports/recovery-comparison-v1-2026-10-05/README.md).

Teach two cues with the same exposure in each condition. Test whether letting an inactive connection recover helps the model learn, remember and change a choice. Require the useful feedback to beat absent and shuffled feedback at alpha 0.05 and require every starting seed to choose the taught answers.

## Conditions

Use six new seeds `7001,7013,7027,7043,7057,7079`, two disjoint 5% KC cue samples, four acquisition presentations and 12 reversal presentations: 384 bounded training events. Counterbalance the initially punished cue and alternate target-blind cue order. The teacher stimulates the two mapped PPL103 cells; only the 870 allowed efficacy gains change. Compare informative punishment, no external pulse, phase-wise pulse-count-matched shuffled stimulation, and informative stimulation with plasticity disabled.

Use the fixed score `mean(MBON12) − mean(MBON01)`. Probes do not update memory. Require every seed to choose the safe cue after acquisition and reversal, positive target-signed effects, reversal greater than absent and shuffled controls at one-sided alpha `0.05`, exact reset/restoration, persistence, disabled controls, matched counts and unchanged wiring. Do not tune the decoder or gates after observing data.

## Commands

```powershell
node --max-old-space-size=256 .codebase/scripts/compare-recovery.mjs --out research/reports/recovery-comparison-v1-2026-10-05 --cpu-duty 0.5
node --max-old-space-size=256 .codebase/scripts/audit-recovery.mjs --run research/reports/recovery-comparison-v1-2026-10-05 --out research/reports/recovery-comparison-v1-2026-10-05/audit.json
```

Resume with `--resume STATE_JSON` into a new directory; `--max-trials N` bounds additional events. Keep the 768 MiB RSS, 256 MiB free-memory and duty `0.5` guards.

## Result

[Raw report, audit and measurements](../../../archive/early-development/research/reports/recovery-comparison-v1-2026-10-05/README.md)

## Limits

This is a reduced graph simulation with an engineered score and stimulation interface. It does not establish biological physiology, GF behavior, chess learning or transfer.
