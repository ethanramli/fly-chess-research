# Volume 1, Failed Attempts: What stopped stored memory from changing choices?

Ran on 2026-10-06. Result: [puzzle memory diagnostics](../../../research/reports/puzzle-memory-diagnostics/README.md).

First hold the learned state fixed and trace an unaided choice from input to score. If different moves look identical at the input, repair the input before changing memory. If the input differs but the scores do not, inspect the readout and the learned connection change separately.

## Which mechanisms may need replacement

| Component | Current implementation | Diagnosis and repair question |
|---|---|---|
| Puzzle feedback receiver | Record an event without neural delivery. | **Must be replaced for learning**, after mechanism prerequisites pass. What neural experience does a verified consequence deliver, through which identified pathway? |
| GF action readout | Two giant-fiber rates, fixed naive normalization, clipping, max aggregation, lower score preferred. | **Strongest redesign candidate.** Can this output carry sufficient memory-dependent action information to change rankings? No replacement is selected. |
| Activity dynamics | Restart at zero; eight signed, row-normalized, leaky rate updates. | **Unvalidated timing/physiology assumption.** Is the readout too early, or does the kernel suppress relevant propagation? Longer-horizon replay is proposed, not completed. |
| Board/action representation | Fixed token hashing directly stimulates a bounded eligible KC pool. | **Experimental sensory substitute.** Does it distinguish actions and preserve relationships needed for transfer? Overlap is measured, but not established as the cause. |
| Local plasticity | Source-inspired, endpoint-activity gain update on 870 existing KC-to-MBON edges. | **Provisional, not proven sole culprit.** It can learn synthetic preferences with an engineered MBON readout; mapping and kinetics remain biologically unvalidated. |
| Delayed neural credit | No implemented eligibility mechanism connecting an earlier choice to later feedback. | **Missing.** How is the appropriate earlier activity retained and reinforced without crediting unrelated actions? |
| Whole-model adaptation | Only these selected local efficacy gains adapt. | **Broader requirement unimplemented.** Which additional persistent physiological states may change through supported mechanisms and pathways? |

## The readout problem in exact terms

[gf-readout.mjs](../../../archive/early-development/research/source-archives/codebase-before-2026-10-07/.codebase/src/lowram/gf-readout.mjs) calculates, for each GF cell i:

`normalized_i = (rate_i - naive_panel_min_i) / naive_panel_range_i`

`score(candidate) = max_i clip(normalized_i, 0, 1)`.

The association driver chooses A when `score(A) <= score(B)`, otherwise B. Calibration is frozen from a label-free naive input panel. The score and its lower-is-preferred convention are engineering assumptions, not measured danger probabilities.

A memory-induced rate change changes behavior only if it reverses the candidates' score ordering. Clipping can erase changes outside the panel range; max aggregation can ignore a change in the non-maximal cell. A response can also change without either issue and still retain its original ordering. Nonzero neural effects therefore do not establish adapted choice.

If the readout changes, compare it on new seeds under frozen rules. Keep the old output as a comparison.

## What the memory rule actually does

[reversal-memory.mjs](../../../archive/early-development/research/source-archives/codebase-before-2026-10-07/.codebase/src/lowram/reversal-memory.mjs) stores a gain g on each selected existing edge. Effective magnitude is `initial_magnitude * g`; neuron identities, topology and signs remain fixed. Coarse groups use MBON12/PPL103 and MBON01/PAM02 annotations, without exact synapse-coordinate compartment/receptor masks.

The current approximation uses endpoint excess activity relative to a resting probe:

`k = max(0, KC_activity - KC_rest) / 1.5`

`D = -mean(max(0, DAN_activity - DAN_rest) / 1.5)` within the mapped group

`g_next = clip(g + 0.5 * dt * D * (k + g - 1), 0.2, 1.8)`.

Numerical stability is checked; persistent gains and event count are checkpointed. This is an unfitted approximation of a published computational rule, not established receptor kinetics. Negative D is the selected modulatory polarity, not negative reward or negative firing. The [evidence card](../neural-learning/reversal-mechanism.md) links the pinned source and mapping limitations.

From g=1, k>0 and D<0 depress efficacy. When g<1 and k is small, appropriate nonzero modulation can recover efficacy. When D=0, nothing changes. Omitting punishment cannot therefore be assumed to erase an old memory; the network must supply the appropriate modulation. An unsupported negative update on omission would change the hypothesis rather than explain it.

Keep the [synthetic recovery comparison](../neural-learning/recovery-comparison.md) separate from the board-action test. It uses a different readout.

## What the neural dynamics assume

[trainer.mjs](../../../archive/early-development/research/source-archives/codebase-before-2026-10-07/.codebase/src/lowram/trainer.mjs) uses:

`h[t+1] = (1-alpha) * h[t] + alpha * positive_saturated(W_signed * h[t] + drive)`.

The candidate uses float32, initial alpha 0.5, initial bias 0.01, row-normalized anatomical magnitudes with recurrent scale 0.9, and eight updates from zero on each presentation. Stimulation is held during the presentation. These are engineering constants, not fitted biological conductances/time constants. Eight updates have no established biological duration.

The anatomy audit has no annotated direct MBON-to-GF edges, although indirect paths exist. Reachability does not establish sufficient functional control. A short transient might miss downstream effects, or longer propagation might retain the wrong ordering. Neither explanation is established. Longer-horizon replay was proposed before this clarification, but has not run.

## What would make a proposed fix testable

Name the component, exact change, observations it explains and a new prediction distinguishing it from competing explanations. Separate sensory/readout engineering changes from changes to the neural learning mechanism.

A timing proposal can replay identical naive/acquired/reversed gains under prespecified horizons, requiring exact original eight-step reproduction without learning or calibration fitting. An output proposal needs identified cells, primary-source justification and a new frozen choice condition. A plasticity proposal needs local equations, compartment/modulatory mapping, eligibility timing, persistent fields and independent omission/reversal predictions. Preserve all completed failed gates.

Require informative feedback to cause reliably adapted choices compared with absent/shuffled/disabled controls, with causal reset/restoration, resumability and graph/sign/nonplastic invariants. After candidate association/reversal prerequisites, connect verified puzzle consequences with explicit delayed credit. Then test unaided and fixed-search-budget choices on disjoint unfamiliar families and counterexamples. Whole-model adaptation remains outstanding throughout.

Retain second-board search, independently checked bounded mate certificates and atomic infrastructure. Current teacher coverage still lacks complete exchange/compensation/sacrifice feedback and detailed attribution of missed defenses. Unknown verification must supply no fabricated failure or reinforcement.
