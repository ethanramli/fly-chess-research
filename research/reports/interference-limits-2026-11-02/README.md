# Why one shared rest score could not fix four choices

## Result

The model subtracted one shared rest value before it scored each choice. After the training answer changed, raising that value enough to put the taught answer first for old item 1 made the wrong answer come first for item 3. The two cutoffs were 0.08425045241895832 and 0.08393403462666583, so they missed by 0.00031641779229247695. Restoring the saved state of six connections put all four taught answers first, but the score gap on the changed answer still fell short of the original 0.15 cutoff. For Volume 4, *The Limits of Biology*, this rules out one scoring fix for these saved responses.

## What was tested

The analysis checked saved responses from seed 4102 after training changed one of the four answers. Three of five saved conditions had incompatible cutoffs. The other two had possible rest values. The calculation only changes the rest value subtracted from the score. It holds the saved responses fixed and still divides each move's activity by its own value from before training. Changing how the model remembers or what the score measures can change the answer.

### Exact inputs and calculation

The 2026-11-02 analysis read saved responses. The producing code used an eight-step model with constant drive to dopamine cells and a shortcut that relayed eye signals to the choice path. The score subtracts activity at rest and divides the sum from output cells MBON05 and MBON07 by that move's pretraining value. The saved record has one sum rather than all fourteen cells' rates. Each adjustable connection stores four fractions, a trace and a gain. The gain rule is `.2 + .8*(s0+s1)`, in `[.2,1]`. Restoring a connection means copying all these saved values back together.

Six right-annotated KCg-d roots `720575940610505426`, `720575940610709106`, `720575940612090321`, `720575940615476667`, `720575940625598802`, and `720575940630251576` connect through positive CSR edges `921737`, `921739`, `921764`, `921852`, `922270`, and `922483` to MBON05 root `720575940621164720` (index `46203`, left soma annotation), with `41` retained contacts. Slots are `87, 88, 111, 194, 591, 794`. The modeled excess/deficit averages `46 PAM08 cells`. APL root is `720575940613583001` (index `17267`), with `12` reciprocal edges. These facts do not prove APL causation, individual PAM necessity, receiving-compartment identity or six individually necessary synapses.

Every selected Kenyon cell was above the frozen activity threshold in 24/24 presentations of candidate 0 in the last practice phase and the reversal phase. The same was true in all six reversal teaching presentations of candidate 0. During reversal, 36 updates on the six connections opposed earlier learning. The sum of absolute gain changes was 3.803434977 during teaching and .001375103 during presentations. Old item 3 compares `h3g2` with `g7g6`. Reversal changed item 0's assigned answer from `g2h3` to `f8d6`. Items 1 and 2 kept `g1h3`. The researchers assigned these answers in advance.

The exact score was checked with `S(j,c;r)=.8*(1-(x(j,c)-r)/n(j,c))-.32` and `m_j(r)=(S(j,good;r)-S(j,bad;r))/1.6`. For saved Rev, item1 has positive slope and item3 negative slope. Exact rational roots give `r>=L` and `r<=U` with `L>U`; multiplying by `1/a1>0` and `-1/a3>0` cancels `r` and leaves `U-L<0`, impossible when both margins are nonnegative. Python Fraction and separate JavaScript BigInt verify `20` rows, `3` dual certificates, `2` witnesses and mutation rejection. A separate standard-library NPZ decoder confirms `18` relevant edges. Proof comparisons use zero tolerance; no interval robustness theorem covers model error, Float32 accumulation or physiological uncertainty.

Delay and restore-shared admit strict feasible baseline witnesses. Rev, restore-oldOnly and restore-notOldActive do not. The restore-shared witness has margins `[.09460890,.16275728,.22636277,.16748821]`; it is analyst-selected, not a deployed repair. The additional uniform-`.15` diagnostic is false for every post-reversal condition and is not an amended experiment. Existing full-graph outputs were measured historically, not independently regenerated here.

## What went wrong

- The original overclaim treated a shared-baseline contradiction as a six-synapse storage limit. The fixed result now states its saved-endpoint and naive-denominator assumptions.
- Six-tuple restoration was a joint intervention, not proof of individual necessity, a minimal cut or destroyed neurons. The graph edge aggregates multiple retained contacts, and trace and reservoir changes are bundled.
- Restore-shared feasibility used historical labels and activity. It is not a learner-reachable or gate-passing witness; the `.15` criterion applies to the declared reversal test, while uniform `.15` is only a mathematical diagnostic.
- Repetitions are neither independent animals nor anatomical replications. No confidence interval or universal biological bound follows. The assay did not teach safe capture or combine concepts and cannot pass the researcher's reasoning definition.
- Local APL, axonal specificity, bounded synapses, metaplasticity and connectome cognitive tasks have prior work. Exact roots may make this model diagnosis reproducible, but priority and publishable novelty remain unestablished.

### Proposed follow-up

Proposal only. Not executable authorization. The question is whether the joint six-edge effect is distributed or attributable to a smaller subset, without changing representation or readout. A separately approved, development-only **64-mask factorial frozen-state assay** would start from seed 4102 informative Rev (hash `42614a5272c013c6ca795cb27cdd3e49ce5b7138cda4f1093faf37bb0327e59a`), with Delay tuple donor hash `b62b0655001f732c6b73612fffa0569c55c705c2d8316be243aae1104378fe8d`. It would enumerate masks `0` to `63` over `[87, 88, 111, 194, 591, 794]`, restore only complete tuples, freeze all other state and parameters, and evaluate all eight candidate responses from the same zero transient state: **576 bounded graph passes**, zero learner updates.

Masks `0` and `63` must reproduce existing Rev and restore-shared receipts within `1e-10`; failure stops interpretation. The assay would report all four margins under original and measured-current rest, smallest restoring subsets, every reversal-gate result, interaction terms and ties, with memory fingerprints and exact source-state hashes. Proposed bounds are `2048MiB RSS`, `256MiB free`, Node heap `256MiB`, duty `.5`, `300s` total, and atomic completed-mask receipts. A minimal sufficient tuple set would not establish individual biological necessity, arbitrary-gain optimality or global capacity. Before launch, registration must name a feedback-enabled successor comparing informative, absent, matched-shuffled, plasticity-disabled and mechanism-disabled arms. Unknown produces no event. Do not launch from this report.

The separate engineered-memory unfamiliar-concept-combination route remains available for the primary reasoning aim without requiring biological repair. Neither the `64` masks nor perfect familiar recall supplies that reasoning evidence. Stronger proof work needs existing per-cell receipts, a fixed-feature readout feasibility analysis, or a certified reachable-state invariant; no such global theorem is established here.

## What changed in the six connections

All six connections were stronger after reversal than after the delay. Strength here is the model’s unitless gain. The table lists two training checkpoints, the delayed check and the check after the assigned answer changed. Only the six restored connections are shown. The [generated table](cell-table.txt) also gives the exact cell identities, edge indices, signs and retained contacts.

| Connection slot | Training check 2 | Training check 3 | After delay | After reversal |
| --- | ---: | ---: | ---: | ---: |
| 87 | 0.200010984 | 0.200000062 | 0.241815032 | 0.819550051 |
| 88 | 0.200014247 | 0.200000055 | 0.211331028 | 0.846728415 |
| 111 | 0.200000009 | 0.200000000 | 0.213149141 | 0.883504709 |
| 194 | 0.200014954 | 0.200000051 | 0.244217364 | 0.831901151 |
| 591 | 0.200000005 | 0.200000000 | 0.236223416 | 0.880535803 |
| 794 | 0.200000004 | 0.200000000 | 0.208967790 | 0.898293722 |

## Files

- Plan and source scope: [memory-interference-diagnosis report](../memory-interference-diagnosis-2026-11-01/README.md) and [primary-source ledger](sources.md)
- Code: [cell extraction](extract-cells.mjs), [certificate checker](check-certificate.mjs), [limit verifier](verify-limits.py)
- Evidence: [generated cell table](cell-table.txt), [cell evidence](cell-evidence.json), [proof certificate](proof-certificate.json), [independent check receipt](independent-check.json), [verification](verification.json). The verification record gives the original Markdown path and checksum. [Original generated table](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/reports/interference-limits-2026-11-02/cell-table.md)
- Raw results: `runs/memory-retention-2026-11-01/` is on this laptop only; the report reads its saved frames and result files without rerunning neural propagation.
