# Earlier memory and learning measurements

Before their own lesson, unfamiliar probe boards gave 24/30 correct move signs under the alpha-lobe score. The simple comparison gave 9/30. The alpha lobe is a branch of the fly’s learning circuit. Its score assigned each move a positive or negative sign. The later records track when that apparent gain failed to carry over to new boards or survive other practice.
[Main report](README.md) · [Operational timeline](../../../documentation/history.md)

Open the [main finding and limits](README.md#result) before using these details. See the [teaching checks](#training-and-evaluation-records), [first associations](#acquisition-and-changes-to-a-learned-answer) and [proposed tests](#estimates-and-proposed-comparisons).

## Training and evaluation records

Use these measurements to check which learning and control comparisons actually changed the model’s choice.

<details>
<summary>Open the exact learning and control measurements</summary>

### Measurements recovered from the old status record
- Alpha-only choices match the full readout (64/69 against 62/69 at first look), so the restrained pair adds nothing useful on training data. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/current-status-history-through-2026-10-30.md#L9)
- On boards seen for the first time, before their own lesson, the alpha-lobe sign is right on 24/30 cross-family probe actions (naive 9/30). [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/current-status-history-through-2026-10-30.md#L9)
- 2026-10-24 - Researcher-approved Gate 0 checkpoint pruning completed: 164,280 intermediate checkpoints (96.12 GiB) deleted after SHA-256 manifesting. All Gate 0 results, audits, receipts, protocols, sources and 62 resume/final checkpoints kept. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/current-status-history-through-2026-10-30.md#L45)
- Bound-ray chooses a1a4 on all training panels. The validation mean success-minus-failure margin is -0.0000731. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/current-status-history-through-2026-10-30.md#L144)
- V2 has 8/4/8 disjoint train/validation/final panels with 16/8/16 balanced verified candidate experiences. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/current-status-history-through-2026-10-30.md#L149)
- On an interleaved 12-sample microbenchmark, median forward time fell from 188.28 ms to 130.89 ms (30.5%). an exact one-cycle replay fell from 60.25 s to 45.66 s wall time and from 30.30 s to 23.64 s CPU time. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/current-status-history-through-2026-10-30.md#L227)
- Across ten searches, neural assessment took a mean 14.34 of 14.40 s search wall time, including the prescribed 50% duty pacing. Legal generation and forcing shortlisting together took 44.8 ms. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/current-status-history-through-2026-10-30.md#L231)
- The exact same-position v4 rerun with forcing-prior mix 0.5 used 26 versus 49 presentations and 8.00 versus 16.76 s search wall, selecting the verified success. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/current-status-history-through-2026-10-30.md#L231)
- Across one fixture and five conditions, 2/40 repeated experiences are verified successes (both fixed `c4g8` repeats), 38 fail, none unknown. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/current-status-history-through-2026-10-30.md#L320)
- Invocation resources were 2,923.14 s elapsed, 1,445.42 s CPU, 139.08 MiB peak RSS, and 3,977 presentations. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/current-status-history-through-2026-10-30.md#L353)
- The successful targets ended at ranks 11/32 and 5/30 under informative feedback, compared with 25/32 and 30/30 absent, 32/32 and 29/30 shuffled, and 24/32 and 30/30 disabled. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/current-status-history-through-2026-10-30.md#L353)
- 2026-10-07 capture-retention mechanism localization: on the te-01/te-05 counterfactual, the scratch and trained fixed readout prefer a2a4 over e2e6 in both positions. The score gap is +0.007583 and +0.006381 respectively, although the independently certified outcome reverses. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/current-status-history-through-2026-10-30.md#L451)
- Read-only localization finds opposing tr-06 actions overlap 8 direct cue cells and 60 active KCs, with 94/106 changed eligible edges. This motivates, but does not prove, interference/nonselective-readout hypotheses. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/current-status-history-through-2026-10-30.md#L479)
- Focused tests pass 10/10. Full npm test passes 167/167. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/current-status-history-through-2026-10-30.md#L482)
- The informative margin fell from -0.00116057 to -0.00116559. The disabled condition stayed unchanged and the shuffled condition ended at -0.00144613. The invocation used 672 presentations, 417.232 s and 114.805 MiB. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/current-status-history-through-2026-10-30.md#L510)
- 2026-10-08 adaptive shuffled arm terminal: eight events, wrong Qe6, margin -0.000512911. Informative wrong Qd7/margin -0.000144154. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/current-status-history-through-2026-10-30.md#L524)
- 2026-10-08 adaptive training TERMINAL, audit LIVE23158: all five arms choose wrong moves after matched388 presentations. Informative best mate/failure margin (-0.000144), fixed target (-0.000337), shuffled (-0.000513), no-channel/disabled at baseline (-0.001161). [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/current-status-history-through-2026-10-30.md#L528)
- The 2026-10-08 recheck put the no-feedback margin at -0.001166054, a 0.47% drop from the baseline. The disabled condition stayed unchanged. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/current-status-history-through-2026-10-30.md#L532)
- Maximum pairwise cosine drops from 0.375 to 0.353553, while mean cosine rises from 0.07577 to 0.08168. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/current-status-history-through-2026-10-30.md#L718)
- Earlier 11-23% was nearest-rank lower-middle p50 mislabeled median. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/current-status-history-through-2026-10-30.md#L805)
- C01 cue-overlap addendum: the four known success/failure probe pairs under three frozen seeds produce nonidentical fixed eight-cell stimulation sets in all12 comparisons. Mean set Jaccard is0.262 (range0.143–0.455). [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/current-status-history-through-2026-10-30.md#L856)
- Matched selected lessons420.7608851s->479.5707326s (13.98% slower). cold464.7661546s->527.2702356s (13.45% slower). [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/current-status-history-through-2026-10-30.md#L1115)
- Exact repetitions returned58.069%,59.897%,59.504% less selected-lesson elapsed time (mean59.156%, median59.504%). [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/current-status-history-through-2026-10-30.md#L1135)
- 2026-10-19: Gate 0 replay progressed to3,000/14,161 receipts,2,705 frames,142 lessons. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/current-status-history-through-2026-10-30.md#L1151)
- 2026-10-19: Gate 0 read-only audit advanced to4,500/14,161 receipts,4,057 frames,213 lessons. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/current-status-history-through-2026-10-30.md#L1157)
- The registered validation-only probe completed with 717 candidate consequence flips across 70 roots (192 eligible roots. 26,522 static mutations and 17,827 checked captures. 441.8 s, 160.6 MiB peak RSS). [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/current-status-history-through-2026-10-30.md#L1389)
- The corrected v2 validation candidate auditor passed on the preserved v1 producer report: 717/717 flips replayed, 385 signatures, 38 recurrent across validation games. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/current-status-history-through-2026-10-30.md#L1391)

### Adaptive two valence coverage
- Resources were 126.18 MiB peak RSS, 1,770.78 seconds elapsed, 868.41 seconds CPU and 3,504 presentations. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/design/puzzle-learning/adaptive-two-valence-coverage.md#L46)

### Compartment input comparison
- Initial observed coordinator RSS is 70.703125 MiB. This is a small coordination workload measurement, not a peak guarantee or inference improvement. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/design/puzzle-learning/compartment-input-comparison.md#L43)

### Experience pipeline
- `npm test`: 72/72 pass. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/design/puzzle-learning/experience-pipeline.md#L29)
- An independent fixture audit confirms solvability in 2/55 construction nodes respectively, followed by certificate replay. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/design/puzzle-learning/experience-pipeline.md#L35)

### Record only round
- Search elapsed: 2.160 seconds. Round elapsed: 2.454 seconds. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/design/puzzle-learning/record-only-round.md#L64)
- Elapsed from script measurement start through round reporting preparation: 3.514 seconds. Process CPU over that interval: 2.703 seconds. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/design/puzzle-learning/record-only-round.md#L65)
- Peak process RSS: 101.77 MiB. Accounted numeric arrays: 79.07 MiB. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/design/puzzle-learning/record-only-round.md#L66)

### Verified consequence lessons
- The original retention-localization event changes 150/870 eligible gains before the original solution falls from rank 1 to rank 4. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/design/puzzle-learning/verified-consequence-lessons.md#L9)

### Fix goal prompt 2026-10 24
- Measured cause candidate: under `public-action-relative-cue-v1` the Stockfish value pulse's child-position cue (`state:` tokens) shares only 2.63 of 15.4 cells with the chosen move's own cue (`research/reports/stage1-learnability-diagnostics-2026-10-24/state-action-overlap.mjs`). [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/fix-goal-prompt-2026-10-24.md#L88)

</details>

## Acquisition and changes to a learned answer

These early association checks show whether feedback put the correct cue first when the assigned answer changed.

<details>
<summary>Open the acquisition and reversal comparisons</summary>

### Gamma4 association tests
- Acquisition sign test: 3 positive, 3 tied, p=0.125. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/design/neural-learning/gamma4-association-tests.md#L53)
- Reversal advantage over shuffled feedback: 5 positive, 1 tied, p=0.03125. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/design/neural-learning/gamma4-association-tests.md#L53)
- No feedback &#124; 4/6 &#124; 4/6 &#124; 2/6 [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/design/neural-learning/gamma4-association-tests.md#L72)
- Acquisition effects ranged from 0.01298 to 0.01919 response units. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/design/neural-learning/gamma4-association-tests.md#L76)
- Their old cue's response stayed near its acquired low level: 0.06134→0.06119, 0.06047→0.06035 and 0.06607→0.06596. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/design/neural-learning/gamma4-association-tests.md#L86)

### Gamma4 plasticity
- Paired &#124; −0.000174 &#124; 0.043819 &#124; 0.043819 &#124; −0.021059 [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/design/neural-learning/gamma4-plasticity.md#L84)

### Plasticity repair
- Retargeting closes 15.4% of [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/plasticity-repair.md#L7)
- the strongest-competitor gap versus 10.3% for equal-dose fixed targeting. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/plasticity-repair.md#L8)

</details>

## Estimates and proposed comparisons

These are proposed tests and memory estimates. The sections above contain observed results. A gate is a written rule that decides whether the next test can start. The older bound-ray input highlighted pieces aligned in one direction.

<details>
<summary>Open only the proposed settings and resource estimates</summary>

### Memory v3 review proposal 2026-11 04
- One uniformly random choice per position would yield 4.81 positive events on average. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/design/neural-learning/memory-v3-review-proposal-2026-11-04.md#L44)
- Four scheduled passes give 512 choices and an expected 19.22 positive events under uniform choice. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/design/neural-learning/memory-v3-review-proposal-2026-11-04.md#L44)

### Memory v4 proposal 2026-11 04
- Exposure. Expected verified positives: 61.37 per seed (computed from the data). [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/design/neural-learning/memory-v4-proposal-2026-11-04.md#L35)
- At 80% power, one-sided α = .025, MDE = 2.80 × SE for the per-position paired difference d in [−1, 1]: (a) worst case, perfect within-game correlation, SE = sqrt(Σ_g n_g²), MDE about 52.7 positions. (b) independent positions, Var(d) ≤ 0.5, SE = sqrt(0.5 × 184), MDE about 26.9 positions. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/design/neural-learning/memory-v4-proposal-2026-11-04.md#L38)
- KC cache: 21,054 × 5,177 × 4 bytes = 415.8 MiB. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/design/neural-learning/memory-v4-proposal-2026-11-04.md#L105)
- One full Float64 store: 1,552 × 5,177 × 8 = 61.3 MiB. Stores are processed one at a time. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/design/neural-learning/memory-v4-proposal-2026-11-04.md#L105)

### System design
- At 1.5 million eligible edges, four Float32 fields cost about 22.9 MiB. if the justified mechanism needs more state, revise the budget explicitly rather than silently omitting biology. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/design/puzzle-learning/system-design.md#L132)
- Fresh evidence: the existing record-only fixture used 101.01 MiB peak RSS, 2.110 seconds through reporting preparation and 1.594 CPU seconds. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/design/puzzle-learning/system-design.md#L136)
- The anatomy audit used 138.94 MiB peak RSS. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/design/puzzle-learning/system-design.md#L136)

### Next checkpoint
- Measured so far: about 0.46 s per pass with 6 parallel workers, so the full run as designed would take about 17 h. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/next-checkpoint.md#L160)

</details>
