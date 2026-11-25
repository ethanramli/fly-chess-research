# Long-term memory: causal diagnosis and mechanism decision

2026-11-01. Active memory-only goal. The researcher's current instruction authorizes focused primary-source research, necessary implementation/checks and bounded serial memory experiments; it supersedes the proposal-only authority recorded in the earlier [scoping report](../long-term-memory/README.md). No outside AI provider is authorized to receive unpublished material. No chess training or accepted biological memory rule is claimed.

## Result

The problem was interference: after reversal learning, one older association was lost. The observed change was tied to six strongly co-active synapses. Restoring their saved states recovered item 3, but harmed the reversed item, so it is not a biological repair. The common-rest explanation was insufficient, and the full memory goal remains unmet.

## What was tested

The work tested saved observations and frozen state. It did not train chess or install a memory rule. It compared original scores with scores corrected using the current resting response, replayed 168 reversal observations, and ran 54 frozen-memory graph passes. The activity result used 2,016 edge observations. The first audit exceeded its 300-second bound; the v2 audit kept the same assertions and finished in 108.41 seconds at 245.18 MiB peak RSS.

The two requested starting reports were read first. An authoritative process inspection found no live graph learner. The existing action status reports the recovery handle's PID as missing, while its complete manifest, six-seed/four-arm summary and completion artifact exist. Do not restart that experiment. The source's independent local-frame replay is being run through its registered `audit` action before the existing [27-pass frozen-memory diagnostic](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/reports/memory-retention-continuation-2026-11-01/readout-interference-diagnostic.md) is eligible.

The completed development summary passes its original pooled R1-R5 marks. This does not establish joint success for every item: seed 4102 loses an unrelated old association after reversal. The original R5 reports `absentUnchanged: false` but does not include that field in its pass expression. Preserve that gate and expose this limitation; do not retroactively tighten it or treat absent-feedback stability as established.

Ranked falsifiable explanations, fixed before the decoder diagnostic:

1. **Retrieval offset:** measuring the same saved state after subtracting the current resting response restores the lost item's ranking. The registered diagnostic reproduces original scores before comparing this fixed alternative.
2. **Conflicting eligible updates:** during reversal, local activity leaves eligibility traces on specific edges, and DAN teaching-cell signals drive their gain changes. Those changed synapses may contribute to an unrelated old contrast. Quantify exact receipts and state changes; shared input membership alone is insufficient.
3. **Unstable storage:** resting/noisy intervals alter persistent state and useful contrasts independently of new teaching. Separate no-teacher changes from reversal-phase changes.
4. **Representation/readout limit:** relevant actual responses cannot support both associations under the declared readout. The earlier direct-input surrogate gives no full-graph incapacity certificate; no oracle gains may enter a learner.

Follow the registered diagnostic's branches. Ranking recovery calls for an informative, matched-control readout comparison before selecting a storage change. No recovery calls for a targeted state/eligibility intervention, supported by sources and registered separately. Alternative scoring is a diagnostic measurement, not biological validation.

## What went wrong

- The first setup call attempted to create a goal already created by the harness. It failed without changing the active goal. The existing goal was recovered with `get_goal`; no second research objective was started.
- Initial batched terminal reads exceeded the output budget and were truncated. No claim of full read coverage relies on those extracts; relevant files/sections are being reread in bounded chunks.
- The status page and owner report still describe the recovery as live/pending. Current processes plus completed artifacts establish a newer terminal state. The experiment is not being restarted because an observation timed out.

## Evidence and interpretation

### Current-rest comparison and the decoder

The [complete recovery audit](../memory-retention-continuation/cubic-v1-recovery1-audit.json) passes independent local-state/feedback replay and the unchanged pooled gates. Three of six informative seeds end with only three of four associations correct after reversal. This remains a failed joint memory result for the present goal.

The registered current-rest diagnostic result (on this laptop at `runs/memory-retention-2026-11-01/readout-offset-v1/result.json`) completed all 27 passes in 7.87 seconds, peak RSS 177.44 MiB. It reproduces all eight original margins within 1e-10, with memory/parameters unchanged. Here, the decoder is the fixed readout that turns neural responses into a score margin between the chosen and competing item; it does not learn during this check. Subtracting current rest means removing the decoder's response when the circuit is at its present baseline before comparing the two item scores. Seed 4102 item 3 remains incorrect: original post-reversal margin -0.02032499; current-rest margin -0.01335925. Its pre-reversal current-rest margin is 0.14671356. Current-rest subtraction does not rescue the loss. This rejects the simple common-rest-offset explanation as sufficient, not every possible retrieval explanation.

Next blocking question: which *actual* eligible-synapse changes during reversal cause this lost contrast? Quantify the audited local updates before considering another storage equation. A diagnostic state intervention may identify causal contributions; any masks constructed from old-association evidence are diagnostic only and must never enter learner allocation or a proposed solution. The feedback-enabled next step depends on whether damage arises from genuinely conflicting co-active updates or unsupported activity/trace spread.

### Stored-state intervention: which connections changed

The [prospective diagnostic](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/reports/memory-interference-diagnosis-2026-11-01/synaptic-conflict-diagnostic-spec.md) and registered Python action (on this laptop at `python actions/eye-synaptic-conflict-v1-step.json`) completed successfully. All measurements (on this laptop at `runs/memory-retention-2026-11-01/synaptic-conflict-v1/result.json`) include all 24 arm/seed records and every item/phase. The primary counterfactual replays all 168 reversal observations exactly and performs 54 frozen-memory graph passes. Total 14.15 s, graph phase 12.79 s, peak RSS 193.68 MiB. Two focused new checks pass. No frozen memory/model/graph source changed.

The model has 4,654 plastic edges. In this diagnostic, only each edge's saved local state (its gain and eligibility trace) could change; neuron identities, graph wiring, and the decoder stayed fixed. Recorded old/reversal activity partitions those edges into six shared-active edges, 19 old-only-active edges and 4,629 not observed old-active edges. Replacing only the six shared edges' complete local tuples with their pre-reversal state restores old item 3's current-rest margin from -0.01335925 to 0.14718733. Replacing either other category does not rescue it. The same six-edge intervention reduces the reversed item's current-rest margin from 0.22637391 to 0.04188387 (original score 0.02296720), below the unchanged .15 reversal criterion. This identifies a shared-state contribution in the fixed circuit/readout, not a valid protected-synapse solution.

The local trace is an activity-derived eligibility value that records which edge is able to receive a teaching update; a tiny positive decay tail is not the same as current KC activity or substantial plasticity. Teaching-cell signals are the recorded DAN signals that compare each group's activity with its rest response and supply the direction for a local gain update. Teacher-phase absolute gain movement on the six shared edges is 3.80343498, compared with 0.00137510 during reversal presentations. There are 36 teacher edge-frame changes above 1e-12 opposing the signs of those edges' earlier old-item learning changes. The old-only category has zero above-1e-12 teacher-phase changes. Thus this case supplies actual activity, eligibility, teaching signal, update direction and a causal state intervention; it is stronger than an input-overlap correlation. It does not establish the sole cause of every other seed's failure or rule out a different decoder's representational capacity.

The masks and hybrid states are analyst counterfactuals only. They are not exported as learner allocations/checkpoints. An independent same-provider role is auditing derivation, hashes, scores, all seed/item accounting and claim limits with separate code.

### Independent audit and activity discriminator

The first separate auditor hit its 300-second guard and is preserved as [failed/incomplete](diagnostic-audit.json), with its [review](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/reports/memory-interference-diagnosis-2026-11-01/diagnostic-review.md) and [terminal failure](diagnostic-audit-failure.txt). It is not a completed pass. A [separately specified performance derivative](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/reports/memory-interference-diagnosis-2026-11-01/audit-v2-spec.md) caches immutable membership and avoids repeated per-edge exponentials/temporary arrays, without relaxing assertions or bounds. The [equivalence check](audit-v2-equivalence.test.mjs) matches every state bit across all 168 reversal frames and verifies corruption rejection. [Fresh v2 audit](diagnostic-audit-v2.json) passes within scope: 23,560 local frames across 25 receipt files, 144 saved states, all 576 source item/phase margins, 81 diagnostic graph receipts, 20 recalculated condition/item scores and every hybrid-state hash. It completes in 108.41 s, peak RSS 245.18 MiB. It does not independently regenerate whole-graph responses; numerical parameter hashes are not published by the original instrument, although its code asserts parameter immutability.

All six shared edges belong to six distinct released-annotation **KCg-d** cells in **MBON05/PAM08**; none is in MBON07/PAM11. Retained anatomy has zero KC-to-KC edges involving them, six inhibitory APL-to-KC edges and six excitatory KC-to-APL edges. These are existing contact counts, not a reconstructed local APL arbor.

The [activity/repetition discriminator](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/reports/memory-interference-diagnosis-2026-11-01/activity-reliability-v2-spec.md) uses saved observations only. Corrected result and every raw row (on this laptop at `runs/memory-retention-2026-11-01/activity-reliability-v2/result.json`) contain 2,016 edge observations. Each of the six KCs is active on **24/24 candidate-0 choice presentations in both B3 and REV**; old normalized rises span .7405–.9673 and reversal rises .8026–.9874. They are also active on all six actual candidate-0 reversal teacher presentations. Thus weak/intermittent spillover is not an adequate description of this development case. Missing subthreshold values are explicitly censored, not claimed to be measured zeros; these rates are normalized model activity, not biological Hz. Selected local end states match the saved source to at most 2.23e-16.

The first activity result (on this laptop at `runs/memory-retention-2026-11-01/activity-reliability-v1/result.json`) wrongly counted post-teacher gaps in teacher denominators. Its source/config/raw rows remain preserved; v2 excludes gaps and verifies 21 certified teaching exposures per edge/phase. Choice counts and endpoint arithmetic were unaffected. See the [mistake/pivot journal](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-11-01-memory-interference-causal-diagnosis.md).

### Mechanism decision and remaining blocker

The [eight-source matrix](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/reports/memory-interference-diagnosis-2026-11-01/primary-source-matrix.md) is complete. Manoim's weak-neighbor protection does not provide the discriminator required by these strong co-active cells, and the retained graph lacks their KC-to-KC contacts. Amin's local APL model is a better representation lead, but requires synaptic contact positions/path distances on the APL arbor; the inspected `full.npz` stores one position per neuron, not these subcellular contacts/skeleton. Orb2 stabilization lacks a verified signed, reversible coupling to these KC-to-MBON synapses; Huang's fitted PPL1 loop is a different circuit, and its exact equation supplement remains unread. Additional primary URL attempts returned 404/403 and are [preserved](source-evidence/access-huang-equations-followup.json).

**No new biological memory rule is selected or installed.** The exact next mechanism decision is specified in [next-mechanism-decision.md](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/reports/memory-interference-diagnosis-2026-11-01/next-mechanism-decision.md): establish the existing APL loop's usable spatial/physiological model from released data, then prospectively test informative/control memory learning if that prerequisite is met. The goal still requires joint acquisition, delay/interference retention, finite capacity and selective reversal, development/validation freeze and sealed independent confirmation. A causal diagnostic or pooled gate pass does not complete it.

[Interactive all-seed/item results and causal trade-off](diagnostic-results.html). Confirmation families remain sealed. Existing frozen sources, reports, signs, graph topology and concurrent work remain untouched.

[Requirement-by-requirement completion audit](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/reports/memory-interference-diagnosis-2026-11-01/goal-requirements-evidence.md): the full goal is not achieved. This iteration establishes a bounded causal diagnosis and rejects unsupported immediate repairs; it does not replace continued development and joint evaluation.

AI assistance: Codex performs the diagnosis and implementation; a native same-provider researcher checks public primary sources in a separate role. Separate roles do not imply statistically independent errors. The existing arithmetic/local-state auditor is a separate implementation; it does not independently replay the whole neural graph.

## Additional saved measurements

The later fixed-memory diagnostics passed 27/54 checks. Three informative repeats lost unrelated items despite passing the original pooled checks. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/literature/source-solution-register.md#L647)

### Saved traces and timing

- Capacities 8/128 retain and selectively revise all four associations in all six saved development traces. Smaller capacities fail through declared eviction. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-11-01-memory-interference-causal-diagnosis.md#L79)
- The six-condition run completes in 829.15 s at 257.91 MiB peak sampled RSS, 3318 forwards. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-11-01-memory-interference-causal-diagnosis.md#L105)

### Source model for slow memory changes

- Sanguanini & Cattaneo (2018), A continuous model of physiological prion aggregation…. Cached text/XML: model construction, stimulation simulations, plasticity proposal. Methods Eqs. 4.1–4.11 and numerical-simulation parameter-selection paragraph. &#124; Four local species: free/aggregated Orb2A (`A,A*`) and Orb2B (`B,B*`). [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/reports/memory-interference-diagnosis-2026-11-01/primary-source-matrix.md#L22)

## Files

- Plan and diagnostic specification: [baseline copy](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/reports/memory-interference-diagnosis-2026-11-01/synaptic-conflict-diagnostic-spec.md)
- Code and raw receipts: [audit and result files](.) and raw runs on this laptop (on this laptop at `runs/memory-retention-2026-11-01`)
- Source evidence: [preserved source files](source-evidence/)
