# Do Phase A's control wirings read the recapture difference better than the fly?

Volume 3 (*Can a Fly Play Chess?*, reasoning), chapter 4, process. **Status 2026-12-19 23:20:** done. Reading **Phase A predicted to fail** for the 256-cell code: both control wirings read the recapture difference far better there. On the dense Kenyon cells, the controls read slightly better overall and no worse on equal-count pairs.

## Result

The Phase A reading is **Phase A predicted to fail**, for the memory's 256-cell code. At the gaze view's sparse code, both control wirings read the recapture difference far better than the fly's wiring: 0.773 (eyes straight to Kenyon cells) and 0.801 (shuffled), against 0.584. The eye stage is identical in all three wirings, which confirms the traces line up.

Gaze view, linear reader fitted on training twin pairs:

| Stage | Pairs | Fly | Eyes straight | Shuffled | Eyes straight minus fly [95%] | Shuffled minus fly [95%] |
| --- | --- | --- | --- | --- | --- | --- |
| Eye | all | 0.850 | 0.850 | 0.850 | 0 | 0 |
| Kenyon cells | all | 0.822 | 0.850 | 0.876 | +0.028 [+0.002, +0.056] | +0.054 [+0.028, +0.082] |
| Kenyon cells | equal-count | 0.939 | 0.890 | 0.939 | −0.049 [−0.099, −0.012] | 0.000 [−0.036, +0.037] |
| Sparse code | all | 0.584 | 0.773 | 0.801 | +0.189 [+0.135, +0.243] | +0.217 [+0.169, +0.266] |
| Sparse code | equal-count | 0.524 | 0.902 | 0.841 | +0.378 [+0.260, +0.493] | +0.317 [+0.185, +0.439] |

Eyes v2 shows the same pattern. At its sparse code the controls read 0.797 and 0.797 against 0.645. At its Kenyon cells they read 0.914 and 0.914 against 0.857.

- **The 256-cell code cannot carry the fly past these comparators.** Through the real wiring, the edit is small and the cut keeps the board-wide cells. Through either control, the edit is larger and survives the cut.
- **On the dense Kenyon cells the gap is small.** The controls lead by 0.03–0.05 on all pairs. On equal-count pairs, the fly leads eyes-straight by 0.049 and ties shuffled. A memory that reads the dense Kenyon cells would therefore not be ruled out by this check, but it would also not lead the controls by Phase A's margin of 0.10 under this reader.
- **The reader here sees twin pairs in training.** The [control-wiring transfer](../control-wiring-transfer/README.md) check gives the controls the fly's own teaching events instead, which is closer to Phase A.

Outputs: `runs/control-wiring-readout-2026-12-19/summary-eyes-to-kenyon.json`, `summary-shuffled.json`, the traces and `manifest.json` (untracked).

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

## Science Review (focused, of the result)

- **Reading applied as written:** both controls' lower limits at the gaze sparse code, all pairs, are above 0 (+0.135 and +0.169).
- **Alignment check passed:** identical eye-stage accuracies in every wiring.
- **Scope:** one draw per control, and a reader that sees twin pairs. The prediction concerns the 256-cell memory. The dense Kenyon result is close enough that it needs the transfer check with the fly's events before any decision.

Verdict: the result stands as stated.

[Reports](../README.md)
