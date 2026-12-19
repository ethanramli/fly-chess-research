# Do Phase A's control wirings read the recapture difference better than the fly?

Volume 3 (*Can a Fly Play Chess?*, reasoning), chapter 4, process. **Status 2026-12-19 22:50:** rules self-approved; traces about to run.

## Result

Not run yet.

## Versions

| Version | Date | Change | Approval |
| --- | --- | --- | --- |
| Rules | 2026-12-19 22:50 | Wirings, readers, comparison and readings below, written before any control trace. | Self-approved by Claude (researcher away) after a focused Science Review (below). |

## Question

Phase A requires the fly to beat two control wirings by 6 of 60 pairs: eyes wired straight to the Kenyon cells, and a shuffled connectome ([comparator design](../../../documentation/design/research-goals/phase-a-comparators.md)). The [Kenyon shrink](../kenyon-shrink/README.md) check found that both controls keep a one-square edit about 7 times better than the real wiring. A larger difference is not the same as a more readable relationship. This check asks the direct question: on the same twin pairs, with the same readers, do the control wirings' codes carry the recapture difference better than the real wiring's?

If they do at the sparse code the memory reads, the fly can win Phase A only if its learning uses a weaker code better than the same learning uses a stronger one. All arms share one memory, so that is not expected.

## Data and stages

The [relationship trace](../relationship-trace/README.md)'s pairs, unchanged: 339 training pairs and 428 development pairs (145 games), with the same irrelevant twins (trace seed 2026). Each wiring runs `trace_stages.mjs` with `--control eyes-to-kenyon` or `--control shuffled` (graph seed 1) and the pinned simulation (`steps: 8`, `seed: 47`). Both views (Eyes v2 and gaze) and all three stages (eye, Kenyon cells, 256-cell sparse code). The real wiring's traces are the relationship trace's own.

## Measures

The linear reader of `stage_readout.py`, fitted on each wiring's training pairs and scored on its development pairs. For each view and stage, the control's accuracy minus the real wiring's, on all pairs and on the 82 equal-count pairs, with a paired game-level bootstrap (10,000 resamples, seed 20261219).

## Readings (fixed before the run)

For each control, view and stage:

- **Control better:** the difference's lower limit is above 0.
- **Fly better:** its upper limit is below 0.
- **No difference:** otherwise.

The Phase A reading uses the gaze view's sparse code, the stage the memory reads:

- **Phase A predicted to fail:** both controls read better than the fly at the gaze sparse code, on all pairs.
- **Phase A not ruled out:** either control fails to read better there.
- **Inconclusive:** the test pairs of a control trace do not match the real trace's pairs one for one.

The eye stage is the same input in all wirings and should show no difference. A difference there would mean a fault.

## Focused Science Review

- **Claim at risk:** "Phase A cannot pass with the real wiring." This check measures only readability by an outside linear reader, which sees all training pairs at once. The memory is a different learner. The reading is therefore a prediction, and the claim waits for the memory itself to run on the control codes.
- **One draw per control:** graph seed 1 for each. A second draw is needed before any stop report.
- **Same pairs reused:** the pairs and readers are those of the relationship trace, so the comparison is paired and nothing is tuned to the controls.
- **Eye-stage check:** the eye rows do not depend on the wiring, so identical eye results confirm the traces line up.

Verdict: ready to run.

## Code

- [Stage trace](../../../.codebase/scripts/reasoning/trace_stages.mjs) with `--control`
- [Comparison](../../../.codebase/scripts/reasoning/compare_wiring_readout.py)

[Reports](../README.md)
