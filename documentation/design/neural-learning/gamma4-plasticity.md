# Volume 2, The Classroom: Does cue order change connection strength?

Ran on 2026-09-30. Result: [gamma4 conditioning record](../../../archive/early-development/research/reports/gamma4-conditioning-2026-09-30/report.json).

Change the order of the cue and the dopamine feedback. Compare how much the output cell responds to each cue. This tests the simulated rule in the gamma4 compartment of the learning circuit.

## Mechanism and conditions

Map right-side gamma Kenyon cells, right PAM08 neurons and the MBON05 output neuron with its cell body on the left, receiving signals from the right. The pinned graph contains 1,056 eligible positive KC-to-MBON edges, 1,056 KCs and 22 PAM08 neurons. Graph hash: `4d63295f5e0d9b9ca7b4cf7802f975c2fc9fad87f29ee451305ccab5de02abe2`.

`c` is current input-cell activity and `e` is the fading trace of earlier input activity. `d` is current dopamine activity and `q` is its fading trace. The first term strengthens the connection and the second weakens it.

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
