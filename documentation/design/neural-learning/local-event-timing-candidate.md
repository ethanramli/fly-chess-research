# Volume 2, The Classroom: Does cue order set the direction of a local update?

Use the numerical checks for discrete events. Confirm that putting the cue before or after the teaching signal changes the direction expected by the candidate rule. Keep it disconnected from the graph until the [rate-based component](dopamine-response-components.md) has checked a real signed feedback path.

## Inputs and examples

Kenyon cells carry input activity. Dopamine neurons carry a teaching signal. A trace measures how much earlier activity can still affect the connection. Software fixtures clear traces between independent event pairs. A later cue in the graph may still inherit a trace.

The step takes connection strength, earlier traces `x` and `y`, new input and dopamine events `k` and `d`, and time since the last event. It returns a new state. For example, if the decayed input trace is 0.5 and a dopamine event is 0.4, the weakening signal is 0.2 with no new input event.

## Update

1. Decay the traces with `x0 = x * exp(-elapsed/tauKC)` and `y0 = y * exp(-elapsed/tauDAN)`.
2. Add each event with `x1 = x0 + (1-x0)*k` and `y1 = y0 + (1-y0)*d`.
3. Weaken by `d*x1`, strengthen by `k*y0`, and use the existing bounded integrator with eligibility 1 and event size eta.

The scalar fixture uses tau=1, eta=0.5 and bounds 0.2/1.8. The proposed gamma2 map names 122 existing connections for a later comparison. Model steps have no seconds calibration. [Archived function](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/.codebase/src/neural-learning/timing-plasticity-candidate.mjs) · [Source and fixture evidence](../../../archive/early-development/research/reports/plasticity-timing-candidate-2026-10-09/README.md)

## Before using graph activity

Define when a sustained rate counts as an event. The old sample-by-sample rule changed the result when the sampling frequency changed. Compare input coverage separately from timing. A later event can change an earlier connection while a trace survives, so test retention as well as whether a new answer can be learned. Any new graph run requires approval.
