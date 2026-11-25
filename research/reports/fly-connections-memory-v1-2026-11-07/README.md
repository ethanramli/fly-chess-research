# Fly connections memory: the first learning pipeline did not pass

## Result

The first learning pipeline failed. In the six-group dry run with seed 7300, neither set of eight practice boards improved (0/8 A and 0/8 B). Training and learning-off each succeeded on 1/20. The audit passed 9/10 checks after a registration change. A separate test put the safe capture first on only one of three boards, below its required two.

## Why the first test failed

The recorded activity explains why the first mechanism was uninformative but does not prove a universal limit. Under the default drive of 0.01 in all 134,209 neurons, every gamma Kenyon cell was active; two moves on one board shared about 97% of their cell pattern. With zero drive, 14% of gamma Kenyon cells were active, rates were about 0.0005–0.0009, and 16 events changed the practised score by 1.7e-7 without changing its rank. A 10–100 times stronger eye stimulus raised rates only to about 0.0009. Oracle gains at 0.2 or 1.8 did not make the safe capture top on 3 development boards; the closest margin was -1.5e-8.

### Capacity comparison and consequence

The predeclared revision-4 single-shot capacity gate on the widened 6,046-gain mask had one pass and two failures across 3 boards: 5XRGyGSj:13 passed with margin +8.2e-9, while the other two lost by 1.7e-6 and 9.8e-6, so the overall gate failed. A later sequential exact search found witnesses on all 3 boards, but it was selected after the gate failure and had no independent review. The reward-only and valence probes still left the safe capture below the best other move on all 3 boards. These are bounded development results, not a trained chess learner or proof about a living fly.

## Versions

| Version | Date | What changed | Result |
| --- | --- | --- | --- |
| First proposal | 2026-11-07 | Proposed paired-trial teaching, APL locality, PAM08 mapping and Properties 1–3 | Strict review returned SOURCE NO-GO. |
| Revision 2 | 2026-11-07 | Removed paired-trial subtraction and bounded the APL, reversal, seed and resource claims | BUILD ALLOWED after review; the first implementation was built. |
| Revision 4 | 2026-11-09 | Used 10 source modulation entries and a 6,046-gain mask | BUILD ALLOWED WITH REQUIRED CHANGES; its predeclared gate failed 1/3. |
| Calibration replay | 2026-11-14 | Replayed zero-drive Kenyon-cell scale readings for a proposed three-board test | The 0.014047 cap touched one cell on two moves across two boards and kept at least 99% of every move-pair activity difference; the new run still awaits approval. |

## What was tested

The pipeline used the released graph, symbolic chess encoders, mapped KC/DAN endpoints, the published gamma4 rule as a disclosed computational approximation, fresh memory per board, all-legal scoring, and informative, absent, shuffled and learning-off conditions. KC/DAN endpoints are the mapped Kenyon-cell and dopamine-neuron locations where the chess input and teaching signal enter the graph. Development groups A and B are the two sets of practice boards used to check learning and keeping, not two biological populations. Oracle gains are artificial readout-strength settings used to ask whether a safe capture could be made top-ranked; they are capacity probes, not learned gains. The teacher supplied pulses; the score remained the fixed MBON05 rate, and verified outcomes were used after scoring for metrics. No pretrained chess model, fitted source weights or natural visual route was used.

The code review found 125/125 requested tests passing and confirmed that the informative arm updated the 18 mapped PAM07 indices, the absent arm retained endogenous updates, and the off arm skipped updates. It also found four pre-run changes: equalise off-arm observation passes, add own-baseline success checks for A and B, independently recompute bootstrap arithmetic and expand replay beyond the first 4 events and 2 sorted test boards, and pin the audit and frozen gate specification. The review also required restoring or explicitly narrowing the v8-style KC-key comparison and second-branch geometry. The phrase “new positions, no clues” was rejected because the test boards were selected for the capture task.

The strict first review returned SOURCE NO-GO. It found that paired-trial subtraction supplied an extra-circuit teaching signal; the APL intervention changed inhibition strength as well as locality; PAM07 in the source did not justify the proposed PAM08 branch; and the 25% pressure and 0.70 retention rules could pass without showing useful correction. It also identified identical primary replicates when zero external features made random input/head arrays irrelevant, and an unsubstantiated resource illustration of 2,464 legal actions, 9,856 experiences and 388,576 ranking passes per arm/seed under 4 epochs. These findings were design limits, not experimental results.

Revision 2 removed the extra-circuit subtraction. Its review judged the source-justified computational rule testable, while retaining limits: it was not measured physiology, not a full circuit, and not evidence of chess understanding. Revision 4 corrected the source transcription to 10 modulation rows and required one signed DAN-to-MBON aggregation. It also required the 0.01 drive and rate/activity scale to be labelled engineering choices. “Not as a ‘full Gkanias incentive circuit.’” remains the correct claim boundary.

The dry-run diagnosis ranked weak within-board KC separation and broadly positive activity as the strongest explanation. It recorded 1,809 mask edges with at least 1% cumulative change, no B-phase pressure writes on A-written edges, and zero A/B acquisition. Non-KC dominance, APL/encoding effects and the 8-step teaching budget remained hypotheses. The tie tolerance was about 3×10^-9 near -0.023, while the score spread was tens of thousands of times larger, so tie handling was not the explanation.

The source check for Huang 2024 acquired and pinned the authors’ code. The checked core model was 7,648 bytes. It used signed effective KC-to-MBON changes, a post-training decay switch and DAN/MBON feedback, but concerned PPL1 gamma1/alpha2/alpha3 rather than PAM08 gamma4. Direct copying would violate the fixed-sign contract, and no fitted source weights were imported. The source repository’s primary README states GPL-3.0-or-later; the secondary unlicensed claim was wrong.

## What went wrong

- The original teaching rule subtracted paired trials and retained cue eligibility without a local source-supported mechanism; the design was stopped before graph use.
- The APL locality comparison also changed inhibition strength; revision 2 required a strength-matched comparison and a narrower claim.
- PAM08 was proposed although the named source gamma4 circuit used PAM07; the mapping and applicability had to be separated from decoder rationale.
- The first review invocation failed before its app-server client started; the approved retry exited 0. The failed `design-review-r1.*` artifacts remain preserved.
- The dry run exposed tonic KC activity, broad score shifts and no acquisition. The diagnosis marked the next action STOP FOR RESEARCHER DECISION.
- The audit had 9/10 checks because the registration was edited afterward; this was not treated as an experiment pass.
- The original capacity summary overstated item 24. Its negative values bound a linear surrogate for the 2,096-gain mask; observed 2–15% fit error was not a global bound, and exact replay covered tested settings only.
- The later 6,046-gain exact search was chosen after the 1/3 gate failure and lacked independent review. The reward-only probe had an absent arm; the valence probe had one arm and baseline scores only. Neither was a registered full run.

## Decisions and evidence limits

The result supports a bounded engineering diagnosis: the tested rate model and readout did not separate the selected capture choices under the registered dry-run conditions. It does not establish biological incapacity, a limit of the raw connectome model, calibrated chess value, retention, reversal, disjoint transfer or reasoning. The 126 endpoint substitutions and arbitrary 100-nm alternative-segment rule are stress cases, not uncertainty bounds; the 402.96-µm branch displacement does not validate unsampled attachments. The 5,177-KC oracle, proxy positive margins and the default-drive exact losses are capacity diagnostics, not source-rule learning evidence.

The calibration replay is a separate, no-learning check. Its scale is 0.014047; it caps one cell on two moves in total across two boards, and the worst move pair keeps 99.0003%. The proposed three-board feedback run is built and checked but awaits approval. Do not launch it from this report.

The consolidated review record also preserves these source and protocol values: the proposed source factor used 0.75 and the review inspected the 0.9 linearisation point; the original source check concerned equation 5.20, a 24/72-hour budget, and a 1/19 certificate case; the dry-run implementation review recorded 135/135 fixture tests in the later build, 132/132 replay checks in the source audit, 18% score movement in the second probe, and 10% as a source-mask threshold. These values belong to the reviewed designs and diagnostics, not to a successful learning result.

The original circuit closed about 1.2% of the gap on one fresh board. A rescaled test using only the gamma cells closed about 19% after 16 lessons, while the move without a pulse rose by about the same amount. The planned test compares correct and swapped feedback to distinguish those effects. [Original threshold rationale](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/design/neural-learning/three-board-feedback-test-2026-11-14.md#where-the-thresholds-come-from)

## Files

- [Earlier measurements](earlier-measurements.md) gives exact recorded values with links to the original context.

- Plan: [first proposal](../../../documentation/design/neural-learning/fly-connections-memory.md), [revision 2](../../../documentation/design/neural-learning/fly-connections-memory.md), and [revision 4](../../../documentation/design/neural-learning/fly-connections-memory.md)
- Journal: [dated experiment journal](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-11-07-fly-connections-memory.md)
- Calibration report: [calibration replay](calibration-replay-2026-11-14/README.md)
- Raw results: `runs/fly-connections-memory-2026-11-08` on this laptop; JSON, logs, prompts, source evidence and snapshots in this folder are preserved byte-identically.
