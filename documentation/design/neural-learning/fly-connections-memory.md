# Volume 2, chapters 3 and 5: fly-connected memory

This test changes only the connectome-constrained local inhibition and learning comparison, then checks retention and correction of chess associations. It matters because harmful overlap may hide useful distinctions. The 0.70 margin-retention bar and all-seed gates decide continuation; failure narrows the engineering claim rather than proving biology.

This plan tests whether a connectome-constrained learning rule can retain and correct chess associations. It is not a faithful living-fly model. No run is authorized without researcher approval. The linked [report](../../../research/reports/fly-connections-memory-v1-2026-11-07/README.md) owns results and the complete historical design; superseded drafts remain at the [before-cleanup tag](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/design/neural-learning/fly-connections-memory-v1-proposal-2026-11-07.md).

## Question and limits

Can contact-local APL inhibition, with the existing dopamine-driven KC-to-MBON gain rule, reduce harmful overlap while preserving useful distinctions? Amin's source does not guarantee this: its Appendix 1 favors all-to-all inhibition for decorrelation. A negative result is informative. Fixed rate steps are not seconds, the source rule is adapted rather than fully replicated, and a negative MBON05 score is an engineering decoder. No pass establishes biological fidelity, wiring-specific causation, reasoning, or lifetime memory.

Keep the researcher's **0.70** margin-retention bar, after-A and after-B checkpoints, all-seed requirement, finite fixed synapse mask and every-overwrite report. The choice margin is `m_b=max(score of safe non-king captures)-max(score of all other legal actions)`; top ties also report all-legal s/c. Positive naive preference is not new acquisition without improvement. Do not weaken Property 1 to engineered-memory success. The honest-stop condition applies if an indispensable source fact remains unresolved.

## Fixed mechanism

Use APL roots `720575940613583001` and `720575940624547622`, the two pinned v783 skeletons, and every retained KC/APL contact (215,419 contacts; 10,343 ordered pairs). Reconcile roots, signs, directions, units, totals and hashes before building. Project contacts onto subdivided skeleton edges and evaluate `K(x,y)=exp(-d_tree(x,y)/L)` with the linear-memory two-pass kernel. Primary `L=50,000 nm`; keep uniform-radius geometry and no dense matrix.

Distribute each existing KC-to-APL magnitude evenly across contacts. Add the original bias and non-KC recurrent drive. Apply the original saturation and leak to a transient local state. Replace each APL-to-KC scalar contribution with the mean local state times its original signed magnitude; remove the scalar term once. Reset all transient APL state per candidate. With `K=1`, local output must reproduce the scalar model to numerical tolerance. Predeclare midpoint projection, the APL-side projection alternative for 126 canonical records, and the second-distinct-segment alternative within 100 nm. Report switched contacts; the primary cannot be replaced by a sensitivity arm.

Persistent state is one bounded gain on each retained positive gamma-KC-to-MBON05 edge on its mapped side. PAM08 must map to gamma4. Use `g_next=clip(g + eta*D*(k + g - 1), 0.2, 1.8)`, `eta=0.5`, `k=max(0,cueKC-restKC)/1.5`, and `D<=0`. For positive events, compare cue-only and identical-cue `+0.75` mapped-PAM08 pulses, then use `D=-mean(max(0,taughtDAN-cueOnlyDAN))/1.5`; save both endpoints. Negative/zero events give `D=0`; unknown events give no event. No freeze, teacher delta, teacher mask or invented aversive mapping.

## Data, arms and gates

Eyes v2, source replay, legal enumeration, certificate checks and s/c tie scoring remain unchanged. Score every legal move in lexicographic UCI order with zero transient state. The criterion is one-ply: a legal non-king capture whose mover cannot be legally recaptured on the next opponent ply. Resource-exhausted proof is unknown. The teacher never supplies certificates, safety flags, piece values or filtered moves to the fly.

Development uses the first 32 eligible unique boards per A/B group from source games 1–600 (A 1–300, B 301–600), at most one per game; seeds 7101/7102/7103. Full confirmation needs a newly acquired excluded-game partition, at least 32 practice boards and 32 unseen test games per group, exact manifest and hashes, and seeds 7201/7202/7203. Do not reuse v8 data as sealed confirmation.

Arms are informative-local-APL, learning-off, absent, matched-shuffled, informative-original-global-APL, plus descriptive raw-Eyes and seeded-random-feature external-store comparisons. The primary has no store. Record all changed edges, signed changes, clipping, repeated writes, A/B overlap, memory bytes, updates and lost A margins. Operational overwrite means an A-changed edge changed during B. Pressure requires B to change at least 25% of A-changed edges and at least 25% of the mask.

Every seed must pass: registered-edge-only changes; replayable board/history/action/certificate binding; measured mapped-DAN response; local-equation reproduction; unchanged topology, signs and decoder hashes; fresh-process fingerprint equality; `dA>1e-6`, `rA>=0.70`, positive B acquisition, paired game-cluster bootstrap improvement over learning-off and shuffled controls, and correction on every R board. A zero or negative learned denominator fails. Geometry arms report Properties 1–3 separately.

## Files, command and decision

The historical file contract, registrations and exact run layout are preserved in the tagged original. The built dry run failed and the report records the stop decision. Before any launch, reconcile the pinned source package, complete the dry-run fixtures, pass independent review, then obtain approval. After approval only, unpause the selected registration and run `fly.cmd --config "python actions/<registration>.json" plan <name>` followed by `start <name>`. Never infer approval from a synthetic pass.
