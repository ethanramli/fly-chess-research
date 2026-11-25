# Gamma4 plasticity prototype

Test a local rule that changes the strength of existing connections. Compare the choices after useful feedback, no feedback and shuffled feedback. Reserve the gamma4 candidate for this reduced comparison until matched tests establish that it can learn and change a choice. [Related results](../../../research/reports/puzzle-memory-diagnostics/README.md)

**Chapter/question:** Volume 2, *The Classroom*: does the mapped gamma4 candidate produce timing-dependent local association and reversal? **Status:** completed reduced simulation; it is not a biochemical fly model or chess learner.

## Mechanism and conditions

Map right-side gamma Kenyon cells, right PAM08 neurons and the MBON05 output neuron with its cell body on the left, receiving signals from the right. The pinned graph contains 1,056 eligible positive KC-to-MBON edges, 1,056 KCs and 22 PAM08 neurons. Graph hash: `4d63295f5e0d9b9ca7b4cf7802f975c2fc9fad87f29ee451305ccab5de02abe2`.

For KC signal `c`, dopamine `d`, KC trace `e` and DAN trace `q`, use:

```text
gain += eta * [c*q*(maxGain-gain) - d*(e+c)*(gain-minGain)]
gain = clamp(gain, minGain, maxGain)
```

Set `eta=0.25`, `tau=1`, gain bounds `0.2–1.8`; traces decay exponentially. Use eight-step leaky propagation, 52-KC disjoint cues, 0.5-unit adjacent pulses and a 10-unit pre-trial interval. Run A→PAM→B four times, probe, wait 60 model units, reverse B→PAM→A four times, then compare no-feedback and plasticity-disabled controls. Measure the response to cue B minus the response to cue A in that output neuron. This is a difference in simulated activity. Bound the schedule at 90 events.

## Command

```powershell
node --max-old-space-size=256 .codebase/scripts/condition-fly.mjs --out runs/gamma4-001 --cpu-duty 0.5
```

Resume into a new directory with `--resume runs/gamma4-001/event-0003/state.json`; use `--max-events 3` only for an intentional early stop. Preserve the 768 MiB RSS, 256 MiB free-memory and duty `0.5` guards.

## Result

[Gamma4 report and mapping](../../../archive/early-development/research/reports/gamma4-conditioning-2026-09-30/report.json) · [Resume replay report](../../../archive/early-development/research/reports/gamma4-resume-2026-09-30/report.json)

## Limits

Only one synthetic cue seed was measured. Natural dopamine, action selection, ordinary contingency reversal, chess encoding and transfer remain untested.
