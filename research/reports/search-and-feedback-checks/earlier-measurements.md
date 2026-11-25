# Earlier search and feedback measurements

An independent replay matched the recorded sequence across 24 stages and 14,161 receipts in one reversal-history diagnostic. The entries below give saved values from that replay and separate move search and feedback comparisons.
[Main report](README.md)

Go to [teaching and replay](#teaching-replay-and-choice-comparisons), [move search](#move-search-and-engine-comparisons) or [proposals and audit records](#proposals-audit-records-and-constraints).

## Teaching, replay and choice comparisons

These records give the exact choice, score margin or replay check behind each earlier feedback test.

### Repeating the same four lessons

Neither encoder met the useful-choice gate at 8/32/128 experiences. The absolute informative condition ended at Kf5. The relational condition ended at Qf5. The audit checked 1,024 transitions, 1,056 uses of move certificates and exact resume. The first invocation stalled at checkpoint 1050 for nearly three hours before a controlled restart. [Original record](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/design/puzzle-learning/training-volume.md)

### Replay audit and displayed game estimate
- 2026-10-20 Gate 0 reversal-history diagnostic audit complete: the wait-capable independent replay (audit SHA256 `bdc2213e459ea7765032db26a29bb9ab9743bcc628787fdca7a38d669209d23d`) passed full recurrence replay of `runs/g0-reversal-history-diagnostic-v1-resumed2` (24 stages/14,161 receipts/15,481 presentations. Peak RSS 184.16 MiB). [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/current-status-history-through-2026-10-30.md#L125)
- Raw artifacts and the unfinished-game state remain preserved. The 714.9 displayed estimate is not a fresh calibrated rating. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/current-status-history-through-2026-10-30.md#L832)

### Positive feedback v1
- The interface/schedule tests pass and the complete project suite is 77/77. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/design/neural-learning/positive-feedback-v1.md#L9)

### Positive feedback pilot
- First successful Qh7 replay changes only one of 84 PAM02-associated eligible edges (left 1/76 active, right 0/8). Both groups show reinforcement activity. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/design/puzzle-learning/positive-feedback-pilot.md#L40)
- Complete invocation: 109.5078125 MiB RSS, 916.0918095 s elapsed, 432.437 s CPU, 1692 presentations. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/design/puzzle-learning/positive-feedback-pilot.md#L46)

### Feedback learning
- Tests 84/84 and syntax checks pass. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/design/research-goals/feedback-learning.md#L120)

### 2026-09-30 feedback and conditioning
- The run used 145.21 MiB peak RSS, 113.11 elapsed seconds and 67.47 CPU seconds. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-09-30-feedback-and-conditioning.md#L64)
- The replay used 146.21 MiB peak RSS, 110.37 elapsed seconds and 65.45 CPU seconds. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-09-30-feedback-and-conditioning.md#L66)
- V1's final resumed invocation used 139.90 MiB peak RSS, 325.68 elapsed seconds and 171.84 CPU seconds (two prefix trials excluded from that invocation's timings). [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-09-30-feedback-and-conditioning.md#L101)
- V2 used 138.45 MiB peak RSS, 239.51 elapsed seconds and 136.03 CPU seconds. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-09-30-feedback-and-conditioning.md#L101)

### 2026-10-05 consequence learning
- Tests pass 40/40 after correcting a test position with insufficient legal defensive replies. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-05-consequence-learning.md#L3)
- Peak RSS 91.91 MiB, elapsed 705.01 seconds, CPU 332.77 seconds for this invocation, with no resource improvement claim. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-05-consequence-learning.md#L21)
- Shared-cell Jaccard overlap is 0.55–0.57, saturation occurs, and neither is established as the sole cause. Raw report/audit/diagnostics. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-05-consequence-learning.md#L29)

### 2026-10-06 learning experiments
- Main 115.44 MiB, 119.482 elapsed seconds, 57.452 CPU seconds. Prefix 108.87 MiB, 1.441 elapsed seconds, 0.984 CPU seconds. 55 tests pass after correcting a test that wrongly treated declared task context as an answer. Raw evidence. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-06-learning-experiments.md#L13)
- Prefix 108.49 MiB, 11.628 elapsed seconds, 6.063 CPU seconds. 52 tests pass. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-06-learning-experiments.md#L17)
- Separate prefix: 110.39 MiB, 11.228 seconds, 6.187 CPU seconds. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-06-learning-experiments.md#L25)
- Full resumed audit now passes at 119.45 MiB peak RSS. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-06-learning-experiments.md#L33)
- Reviewed margins are 0.0010813216989239056, 0.001110815443098545 and 0.0010898712401588757. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-06-learning-experiments.md#L51)
- Disabled remains naive at 8/32 with Qf2 and margin -0.0017488131610055753. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-06-learning-experiments.md#L65)
- Live volume observation: absolute shuffled also fails at 8/32/128, with final reviewed margin 0.0008521808000902336. Informative final margin 0.0010898712401588757 but same bad Kf5 choice. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-06-learning-experiments.md#L65)
- The previous volume handle remained live but its checkpoint 1050 was unchanged since 10:25:17, with approximately 0.08 CPU seconds added across several continuations. All threads waited. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-06-learning-experiments.md#L71)
- The subsequent absent job stopped on Windows EPERM renaming checkpoint-01423.partial to its published name. interruption.json records 114.19921875 MiB peak RSS, 541.3600668 elapsed seconds, 286.094 CPU seconds and 543 presentations for that invocation only. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-06-learning-experiments.md#L81)
- Preserve all three invocation directories. Final resumed segment alone records 120.88671875 MiB peak RSS, 1130.131795 s elapsed, 569.687 s CPU and 801 evaluations. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-06-learning-experiments.md#L97)
- Full invocation records 118.00390625 MiB peak RSS, 1058.8109907 s elapsed, 475.141 s CPU and 1,354 presentations. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-06-learning-experiments.md#L113)
- This is numerical software evidence, not biological identities or full-graph validation. Npm test passes 80/80. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-06-learning-experiments.md#L121)
- Positive-channel handle 34050 returned terminal exit 1 after Windows denied checkpoint-00207.partial rename. interruption.json preserves 100.76953125 MiB peak RSS, 256.4591444 s elapsed and 125.937 s CPU for that invocation. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-06-learning-experiments.md#L123)
- Resumed metrics 104.03125 MiB peak RSS, 580.442391 s elapsed, 338.984 s CPU apply only to that segment. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-06-learning-experiments.md#L143)
- Two added schedule tests bring the previously executed suite to 82/82. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-06-learning-experiments.md#L146)
- Input construction preflight passes 200 candidates/six saved states. Syntax and 86/86 existing tests pass. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-06-learning-experiments.md#L217)
- Live tool handle 63575 was polled. Checkpoints 00001/00002 are published. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-06-learning-experiments.md#L219)
- Complete invocation 114.7265625 MiB RSS/888.0846887 s elapsed/446.328 s CPU/1692 presentations. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-06-learning-experiments.md#L225)
- Its after-feedback Ra7 score is 0.018208364956080914. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-06-learning-experiments.md#L227)
- 2026-10-06 conjoined ranking diagnostic: published informative KRK records show reviewed winners Rb1/Rd1 improve by 0.000547689851373434/0.000607761088758706, while reviewed failures Ra8/Kf8 fall by0.004151585046201944/0.010874582454562187. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-06-learning-experiments.md#L229)
- Rd1-versus-Ra7 margin improves from -0.003820163663476705 to -0.003329183906316758, without crossing zero. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-06-learning-experiments.md#L229)
- Full invocation 113.5546875 MiB RSS/674.1882594 s elapsed/344.219 s CPU/1840 presentations. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-06-learning-experiments.md#L231)
- Full invocation 112.4609375 MiB RSS/619.798662 s elapsed/318.015 s CPU/1691 presentations. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-06-learning-experiments.md#L237)
- Final report 7b843a70e45d7b1519fd5c2b8a7ad38af8696e6cc8fcbb57612c649532e1dcf1. 114.5 MiB RSS/634.1718719 s/324.594 s CPU/1720 presentations. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-06-learning-experiments.md#L243)
- Full npm test passes 88/88. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-06-learning-experiments.md#L245)
- Recovery/depression edge counts:0/102,28/93,48/100,51/95,70/85,85/80. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-06-learning-experiments.md#L279)

### 2026-10-07 adaptive contrastive coverage
- Resources: 522.3675999 s wall, 277.859 s CPU, 121.33984375 MiB peak RSS, 1,588 presentations, duty 0.5. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-07-adaptive-contrastive-coverage.md#L25)
- Interim licensed-search comparison: naive existing and cesp99 both fail c4b5 with 80 candidate presentations (36.92 s versus 39.49 s in these invocations). no speedup/quality claim. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-07-adaptive-contrastive-coverage.md#L37)
- First counterfactual case (naive existing) fails h5c5 with 102 candidate presentations, 45.55 s wall/23.359 s CPU. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-07-adaptive-contrastive-coverage.md#L39)
- Complete invocation: 320.5185258 s wall, 168.594 s CPU, 110.3203125 MiB peak RSS, duty 0.5. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-07-adaptive-contrastive-coverage.md#L56)

### 2026-10-07 adaptive near transfer
- The trained memory moved the certified success above every control ranking on all five positions, including rank 2/34 versus control ranks 28-32 on queen d5/rook f8. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-07-adaptive-near-transfer.md#L5)

### 2026-10-07 capture retention assay v3
- The shared KC-to-MBON12-right edge moved from 1.0 to 0.9986641 and briefly reached 0.997327 at event 13 before recovering. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-07-capture-retention-assay-v3.md#L19)
- All eight projection variants produce distinct map identities. within-panel stimulation overlap ranges from 2.0 to 5.0 cells on training and 1.5 to 4.75 on validation. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-07-capture-retention-assay-v3.md#L23)

### 2026-10-07 contrastive screen forcing loop
- The run took 539.60 seconds wall time, 282.25 seconds CPU time, reached 123.82 MiB RSS and recorded 2,030 candidate presentations. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-07-contrastive-screen-forcing-loop.md#L7)
- The per-search phase ledger attributes about 99.6% of measured search wall time to neural assessments, including duty pacing. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-07-contrastive-screen-forcing-loop.md#L7)
- CPU time fell from 10.36 s to 6.06 s. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-07-contrastive-screen-forcing-loop.md#L9)
- Resources: 562.91 s wall, 293.33 s CPU, 136 MiB RSS and 1,734 presentations. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-07-contrastive-screen-forcing-loop.md#L17)

### 2026-10-07 near transfer margin diagnostic
- Informative margin lift is positive on all five same-motif development positions, averaging 0.00491. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-07-near-transfer-margin-diagnostic.md#L5)

### 2026-10-07 positive eligibility probe review
- The running smothered acquisition remains active (session 63844. Latest observed checkpoint 131, shuffled condition, 29/40 attempts). no final report or audit was present at that observation. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-07-positive-eligibility-probe-review.md#L3)

### 2026-10-07 task aware puzzle loop
- Timing identifies full-graph evocation as the dominant cost: 18.04/18.87 seconds in the smothered profile and 45.82/47.70 seconds in the counterfactual profile. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-07-task-aware-puzzle-loop.md#L5)

### 2026-10-07 warmstart gain interference
- Opposed movement cancels 0.9613% of preceding punishment L1. Reward also recovers 125 below-unit edge entries. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-07-warmstart-gain-interference.md#L3)

### 2026-10-08 bidirectional assay independent review
- Additional inert fixtures reproduce repeated assessment on pending recovery (uninterrupted physiology/transient values 3/2 versus resumed 4/3 with equal reported exposure), unchecked disabled-arm assessment changes (0 to 2), acceptance of altered behavioral margins, and same-action different-board gate collapse hiding regression. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-08-bidirectional-assay-independent-review.md#L7)

### 2026-10-08 bounded mate delayed lessons
- Full suite 181/181 passes (see current terminal test result). [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-08-bounded-mate-delayed-lessons.md#L13)

### Correction and preservation implementation
- Targeted plus full project tests pass 160/160. Design. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-08-correction-preservation-v2-implementation.md#L20)
- Focused tests pass 5/5. Full npm test passes 162/162. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-08-correction-preservation-v2-implementation.md#L26)

### 2026-10-08 delayed lesson receiver
- Full project tests 178/178 pass before and after the API correction. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-08-delayed-lesson-receiver.md#L9)

### 2026-10-08 delayed source credit
- Tests 176/176 pass, 10.252254 seconds. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-08-delayed-source-credit.md#L5)

### 2026-10-08 feedback quality deep review
- Four adversarial tests pass. Npm test passes 154/154. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-08-feedback-quality-deep-review.md#L9)

### 2026-10-08 public frame encoding
- Synthetic terminal-board and forged-input tests pass. Full suite 174/174. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-08-public-frame-encoding.md#L5)

### Saved sequence and failure diagnosis
- Full npm test: 170/170 pass, elapsed 10.752 seconds. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-08-sequence-state-and-diagnosis-correction.md#L15)

### 2026-10-08 single feedback timing
- Informative replay 0.6213934 s. before/after/reset/restoration arm 4.3832372 s. Whole four-arm invocation including setup 26.3300654 s, 13.656 s CPU, 106.523 MiB sampled peak RSS. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-08-single-feedback-timing.md#L3)

### 2026-10-08 verified lesson frame delivery
- Full `npm test`: 172/172 pass, 10.25051 seconds. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-08-verified-lesson-frame-delivery.md#L11)

### 2026-10-10 consequence value readout
- Full software regression passes 224/224. Readout tests remain inert. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-10-consequence-value-readout.md#L19)
- 2026-10-10 terminal result: the four-arm run completed normally with 2,064 presentations, 304 feedback frames, 236.293 MiB peak RSS, 1,400.370 s elapsed and 669.703 s user+system CPU. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-10-consequence-value-readout.md#L35)
- 2026-10-10 audit completion: full archived-source replay exits successfully and reproduces all 304 frames/16 lessons and final scores, with 1,961 presentations, 232.855 MiB observed peak RSS and 1,454.579 s elapsed. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-10-consequence-value-readout.md#L41)

### 2026-10-10 plasticity evidence review
- Saved strongest-competitor margin improves 15.384% but remains negative. Gains stay far from limits. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-10-plasticity-evidence-review.md#L55)

### 2026-10-20 g0 history replication
- Audit elapsed time was 5,621.46s and peak RSS 181.71 MiB. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-20-g0-history-replication.md#L22)
- The retained branch reached the minimum-choice and context-advantage thresholds but failed margin advantage: informative reversal was 7/8 with mean margin 0.00010604, below shuffled-20261011 at 5/8 with mean margin 0.00030735. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-20-g0-history-replication.md#L24)

### Comparison with the upstream chess program
- The README reports roughly 11.9 million trainable values in the full model, including about 2.7 million connection-strength magnitudes. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/literature/existing_fly_chess_method.md#L48)

### Development comparisons recorded in the decision log
- Graph evocation accounted for about 96% of measured evaluation compute. Encoder time was small. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/project/decision_log.md#L239)
- Informative mean margin +0.0014369, but paired mean margin differences are -0.0006754 vs no-channel, -0.0017092 vs shuffled, and -0.0006544 vs disabled. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/project/decision_log.md#L399)
- 2026-10-07 bound-ray activity decision: the frozen read-only screen confirms the new relation tokens drive positive endpoint KC activity (246/246 selected token entries) but does not deliver useful pretraining choice behavior: train4/8, validation2/4, and it prefers a1a4 throughout training. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/project/decision_log.md#L408)
- Verification addendum 2026-10-08: final full npm test181/181 passes,11.1378323 seconds. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/project/decision_log.md#L478)
- Restricted gamma2 input changes Qe6/Qh7 diagnostic credit cosine from 0.806448 to 0.000002786 and supplies comparable strong credit to both. Maximum all-legal pair similarity decreases from 0.964031 to 0.375077. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/project/decision_log.md#L586)
- Observed 105.27 MiB peak RSS, 24.03 s elapsed, 13.203 s process CPU, heap256/duty0.5. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/project/decision_log.md#L588)
- Qh7-minus-Qg8 score margin improved +0.0003201417 versus swapped -0.0003152117. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/project/decision_log.md#L640)
- Targeted informative cue gains changed by -0.0215295259 for Qg8 and +0.0101385966 for Qh7. Swapped feedback reversed the signs, absent and disabled changed zero. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/project/decision_log.md#L640)
- Yet that margin remained -0.004559496 and all-legal top stayed Qg8. The frozen useful-choice gate fails. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/project/decision_log.md#L640)
- Observed runner peak RSS 190.113 MiB, elapsed 487.353 s, CPU user248.141 s/system8.610 s, heap256/duty0.5. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/project/decision_log.md#L644)
- No extrapolated 150/1000-game records enter fitting. Mistake/pivot record. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/project/decision_log.md#L822)
- 2026-10-19 10:33 Asia/Jakarta: Preserve both frozen Gate 0-history auditor failures: retry1 terminated at 4,500/14,161 receipts and retry2 at 4,000/14,161 on the same RSS/free-memory assertion. Neither published an audit. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/project/decision_log.md#L928)
- Raw measured24-lesson totals476.415s versus275.293s (42.216% reduction) retain the documented concurrent-search caveat and are not a clean win. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/project/decision_log.md#L954)
- Shuffle-seed variability (retained7/4/4. reset5/5/3) means the single-shuffle original failure must not be retold as a broad specificity defect, and no weaker shuffle is adopted. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/project/decision_log.md#L1089)
- New `public-action-relative-cue-v1` (move expressed relative to its landing square. Each feature drives a KC in both plastic compartments): same-board overlap 18.3%, linear scorer fits 20/20 and gets 11/24 on held-out training families (chance about 1.5). [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/project/decision_log.md#L1419)
- 2026-10-24 - Researcher approved deleting Gate 0 intermediate checkpoints (96.1 GiB of 96.4 GiB in Gate 0 runs. Disk had 7.0 GiB free), overriding the default run-preservation rule for that file class only. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/project/decision_log.md#L1421)
- Basis: makespan model M = ceil(12/n) * t1 / (d * L^(-1/3)), with L = n*d and t1 about 0.58 h per lineage at full speed. 4x0.75 gives about 3.35 h against 13.9 h for 1x0.5 (about 4.2x). [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/project/decision_log.md#L1457)

### Criteria and evidence
- A05 &#124; Student/mentor allocation and support, O2 Documentation 3/5. O4 &#124; Open/unassessed. Dated contribution narrative exists. Current support/paid-support/AI log not consolidated. &#124; Accurate allocation, prompt/response log or permitted summary and Form 2A when required. 2A permits completion before or after experimentation. do not backdate. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/reports/research-weakness-review-2026-10-30/criteria-and-evidence.md#L132)

### Local timing and feedback comparisons
- The two input pools contained 84/664 cells and shared 55. The balanced input used seven cells from each pool. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/literature/source-solution-register.md#L80)
- The registered shuffled feedback used 14/28 events per outcome and agreed with the original lesson labels at 12/28 positions. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/literature/source-solution-register.md#L179)
- The standalone timed-event software passed 199/199 tests. The test also showed how a later event can change an earlier association while its trace remains active. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/literature/source-solution-register.md#L196)
- The same saved activity changed connection strength in a different direction when divided into 1 versus 10/100 events. The proposed adapter was rejected. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/literature/source-solution-register.md#L200)
- Mean changes for the two taught moves Qe6 and Qh7 were -0.02156780985590849 and +0.010138613320879286 under informative feedback, then +0.010056474027606815 and -0.021525453054727722 under swapped feedback. The pair margin changed +0.0003000074066221714 and -0.00030449358746409416, respectively. Every condition still chose Qg8, a verified failure. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/literature/source-solution-register.md#L238)
- For Qh7 versus Qg8 the informative margin improved by +0.0001008604 and ended at -0.00477878. The failed choice remained first. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/literature/source-solution-register.md#L244)

## Move search and engine comparisons

These records describe search or engine work. They do not by themselves show that feedback taught the model.

### Stockfish value learning
- The focused suite passes 11/11 and the full project suite 168/168. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/design/puzzle-learning/stockfish-value-learning.md#L23)
- 31/31 bounded software checks pass. Repair and raw evidence. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/design/puzzle-learning/stockfish-value-learning.md#L33)

### 2026-10-11 stockfish calibration revision
- Projected 50/100/1000-loss ratings described an update algorithm, not measured playing strength. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/discussions/2026-10-11-stockfish-calibration-revision.md#L7)

### 2026-10-07 cached root search
- Search: 15.52 s versus 5.42 s. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-07-cached-root-search.md#L5)
- Uncached assessment/search: 37.42 s/112 graph presentations versus cached: 27.32 s/80 graph presentations. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-07-cached-root-search.md#L5)

### 2026-10-27 stockfish teaching set aside
- Build weakness audit (2026-10-25). The Fly's value prediction is about 0 (spread about 0.013), so the error delivered equals a saturated engine target that is uncorrelated with verified outcomes. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-27-stockfish-teaching-set-aside.md#L14)

### Model measurements discussed with the research sources
- PAM02-group changes account for at most 0.0653% of absolute gain-change magnitude in this prefix. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/literature/fushiki-reading-notes-2026-10-07.md#L63)
- The saved ranking prefix shows the rejected c4b4 score dropping from 0.020617 to 0.008704, then returning to 0.013035 and 0.015752 during other reviews. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/literature/fushiki-reading-notes-2026-10-07.md#L65)
- The existing input-only preflight reports the original sacrifice cue has 0/14 cells in the PAM02-eligible pool. Balanced has 7/14, at the same total current 21. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/literature/fushiki-reading-notes-2026-10-07.md#L73)

## Proposals, audit records and constraints

Read each item in its source scope. Proposed settings and diagnostic receipts do not measure learning.

### Elife prospective protocol 2026-11 02
- A development-only sensitivity table at k=1/3/5 and capacity 32/128 can reject fragility. Choose once using per-criterion validation and count every attempted configuration. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/design/research-goals/elife-prospective-protocol-2026-11-02.md#L35)
- The 128×5177 float32 descriptor payload is approximately 2.53 MiB. raw-eye 128×5543 is 2.71 MiB, excluding indexing, copies, model and logs. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/design/research-goals/elife-prospective-protocol-2026-11-02.md#L94)

### Restart plan 2026-10 30
- Store memory where the eyes reach. Correct the comparator (2026-10-31). Among counted positive visual-KC-to-MBON synapses, MBON05/27/09 receive 4208/5495 (76.6%) from KCg-d. MBON07/06 receive 3257/3793 (85.9%) from KCab-p. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/design/research-goals/restart-plan-2026-10-30.md#L113)
- Later legacy v4/v5 readers already include MBON07 as well as MBON14, accounting for 1903/3793 (50.2%) of the latter counted population. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/design/research-goals/restart-plan-2026-10-30.md#L113)
- If the true rate is 80%, 36/48 passes 85% of the time. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/design/research-goals/restart-plan-2026-10-30.md#L158)
- At a true 80%: passes 92%.) [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/design/research-goals/restart-plan-2026-10-30.md#L191)
- At a true 80%: passes 87%.) [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/design/research-goals/restart-plan-2026-10-30.md#L192)

### Reasoning research goal 2026-10 28
- The current 20/128 sits in the flat middle. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/reasoning-research-goal-2026-10-28.md#L37)
- The long-term alpha stores carry the choices, and their sign is correct on 141/144 training probe actions at the selected checkpoint (naive 52/144). [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/reasoning-research-goal-2026-10-28.md#L42)

### 2026-10-06 root readme before cleanup
- One resumed Adam run measured 104.05 process CPU seconds over 223.44 elapsed seconds between its start and finish events, approximately 47% of one core on average, at 172.05 MiB peak RSS. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/archive/2026-10-06-root-readme-before-cleanup.md#L156)

### 2026-10-07 stockfish target feasibility
- Actual collection 159.84 s wall, sampled combined RSS 311.87 MiB. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-07-stockfish-target-feasibility.md#L7)
- Search requests total 4.198 s/median 22.04 ms. guard/collection overhead is distinct from fly latency. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-07-stockfish-target-feasibility.md#L7)

### 2026-10-08 chosen error targeting protocol
- Audit runtime was 306.6654234 s, and sampled RSS was 106.47265625 MiB. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-08-chosen-error-targeting-protocol.md#L3)
- The mate margin improves from -0.0011605662294 to -0.0003353611100, a reduction in the deficit of approximately 71.1%. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-08-chosen-error-targeting-protocol.md#L13)
- Runtime was 739.9601285 s. Sampled peak RSS was 109.008 MiB. CPU time was 149.391 s user and 0.875 s system. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-08-chosen-error-targeting-protocol.md#L15)
- The margin deficit improved 71.1037%. Shuffled improved 9.35%, no-channel did slightly worse, and disabled stayed unchanged. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-08-chosen-error-targeting-protocol.md#L15)
- Runtime was 303.7248389 s and sampled RSS was 107.129 MiB. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-08-chosen-error-targeting-protocol.md#L17)

### 2026-10-08 delayed graph integration protocol
- Counts are not magnitudes: first informative L1 update 2.62406 vs absent0.017215. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-08-delayed-graph-integration-protocol.md#L13)

### 2026-10-08 delayed mate choice protocol
- Informative margin -0.0011605662294 to -0.0011655949056 slightly worsens, no-channel -0.0011667450890, shuffled -0.0014461274259, disabled unchanged. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-08-delayed-mate-choice-protocol.md#L15)
- 2026-10-08 coverage update:3/26 legal action features reach both declared masks. Qe6/Qf6/Qh7# each right PPL-only. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-08-delayed-mate-choice-protocol.md#L17)

### 2026-10-08 stockfish value preparation
- 2026-10-08: Isolated Stockfish graded-feedback/value-interface preparation added. 147/147 npm tests pass. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-08-stockfish-value-preparation.md#L3)

### Runtime interruption after laptop sleep
- The sleep lasted 5,313.85 s. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-30-audit-stall-after-laptop-sleep.md#L9)
- But its CPU time stopped at 3,519.7 s. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-30-audit-stall-after-laptop-sleep.md#L11)
- If the laptop sleeps during a forward pass, the 88.6 min sleep is measured as one forward pass. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-30-audit-stall-after-laptop-sleep.md#L19)

### Feasibility of testing memory interference
- Feasible &#124; 4/5 &#124; Existing code, historical receipts and non-chess association tasks support bounded comparisons. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/literature/memory-interference-2026-10-30/README.md#L21)
- Novel &#124; 2/5, unresolved &#124; Novelty of the mechanism or combination requires a fresh primary-source search. The project cannot assume it. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/literature/memory-interference-2026-10-30/README.md#L23)
