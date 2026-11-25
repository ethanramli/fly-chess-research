# What sparse supervised training could do on the laptop

## Result

An exact training update through the released graph fit in 130.01 MiB peak memory and took a median of 0.648 seconds on one board with an assigned target. On two positions, 12 cached updates to the same block took 2.92–3.19 seconds, against 6.41–6.53 seconds for 12 exact updates. The first rotation through all blocks took longer than the exact comparison. These Volume 1 measurements establish feasibility and a speed gain within one block.

## Versions

| Method | What changed | Result |
| --- | --- | --- |
| Exact sparse kernel | Kept one position in memory and accumulated gradients serially. | Fit the engineering fixture within the laptop memory budget. |
| Cached block updates | Held outside activity fixed for short bursts and checked the actual loss after each burst. | The local comparison saved time. A rotation through all blocks did not establish a time advantage at matched quality. |
| Exact training pilot | Trained on related board pairs and compared optimizers, ordering and loss weights. | Measured prediction errors and showed tradeoffs between criteria. Useful chess transfer remains open. |

## What was tested

### Exact update on one position

The [machine-readable measurement](../../../archive/early-development/research/reports/lowram-feasibility.json) records a real run on this laptop, an i5-10210U with about 7.6 GiB installed RAM:

| Quantity | Observed |
|---|---:|
| Neurons in the released graph | 134,209 |
| Directed neuron-pair connections | 2,700,513 |
| Recurrent steps per position | 8 |
| Trainable parameters | 5,603,747 |
| Criterion outputs | 8 |
| Persistent numeric arrays, including graph and gradients | 77.72 MiB |
| Peak resident memory of benchmark process, including graph loading | 130.01 MiB |
| Median forward + backward + update | 0.648 seconds |
| Connections with changed magnitudes after 20 updates | 1,331,951 |
| Artificial-target loss, before / after | 0.03037 / 0.001984 |

This used the actual released graph, a starting-board input, and **one arbitrary target vector**. Fitting it is an engineering test, not evidence of chess skill, generalization, or a validated eight-criterion rubric. Peak memory is process RAM, not total system RAM. Only roughly 1.2–1.6 GiB was free during inspection/measurement. The soft memory guard checks between updates; Node's heap flag does not cap typed-array memory or provide an operating-system hard limit.

The graph already embodies the upstream release's connection threshold and selected neurons. This implementation removes no further neurons or edges. It is not an unthresholded reconstruction of every biological synapse.

### Local update and full rotation

All ten focused checks passed. They checked exact gradients at the starting state, finite differences after changes and rollback after an invalid update. The exact training kernel also had five focused checks for derivatives, accumulation, fixed signs, memory reuse and a condition with the core frozen.

On two training positions,the same 4,096-neuron block contains 289,037 trainable connections (10.7% of the released graph). Twelve local updates, including block setup, the full-gradient anchor and a full-model verification, took 2.92–3.19 seconds. Twelve exact updates of the **same block parameters** took 6.41–6.53 seconds. The observed ratio was 2.05–2.19x, with similar small training-loss reductions and process peak RSS at most 221.2 MiB. Anchor relative gradient error was approximately 1.5e-7. See [the full measurement](../../../archive/early-development/research/reports/circuit-feasibility.json).

The 72-pair`cached-hybrid` pilot visited all 33 blocks, completed 864 local steps plus 72 exact all-parameter updates, and reached a process peak of 264.52 MiB. Its final validation loss was 0.074580, compared with 0.074886 after 72 exact updates alone. Hybrid training plus final validation took 287.94 seconds; the two exact segments together took 83.58 seconds, including their final validations and excluding their initial validations. These are unequal-cost endpoint comparisons, not time-to-quality measurements. The modest endpoint improvement does not justify a speedup claim. The simple rotation remains experimental, and exact sparse training remains the baseline. See [run summaries](../../../archive/early-development/research/reports/rotating-circuit-epoch1.json).

### Paired prediction and checkpoint checks

The expanded dataset contains 169 training pairs, 56 validation pairs and 55 untouched test pairs across disjoint game families. Its integrity audit checked legal parent/child relationships, cross-split family and position separation, target shapes, file checksums and material labels. One paced Adam epoch processed all 169 pairs in 486.33 seconds with 174.53 MiB peak RSS. Validation MSE was 0.068923 for material and 0.083037 for capture, compared with training-mean constant MSE of 0.074113 and 0.102572. Pair-difference MSE was 0.055689 and 0.090555, compared with constant pair-difference MSE of 0.058524 and 0.096560.

At family level, material pair-difference MSE beat the constant baseline in all 8 validation families; capture did so in 5 of 8. Against a side-to-move-only baseline, material beat it in all 8 families and capture in 7 of 8. These are descriptive counts on related random-game positions, not statistical significance or strategic transfer. The capture-label audit remains incomplete, and the final test split has not been used for model selection. See [dataset audit](../../../archive/early-development/research/reports/coverage-pilot-v2-audit.json) and [family summary](../../../archive/early-development/research/reports/coverage-family-summary.json).

After freezing the checkpoint, a separate one-pass evaluation read all 55 reserved test pairs from 8 unseen game families. The resulting raw MSE was 0.032032 for material and 0.040906 for capture; pair-difference MSE was 0.022159 and 0.109845. No test score was fed back into training or selection. Because the report lacks an independently calculated test baseline and the capture-label audit is incomplete, this is a reproducible held-out measurement rather than a successful transfer claim. See [test report](../../../archive/early-development/research/reports/coverage-test-evaluation.json).

The capture-label audit is now complete at the implementation level: an independently written material calculation and capture/recapture traversal matched all 560 generated target values across train, validation and test. It retained chess.js for legal move generation, so it does not independently validate chess.js itself or the scientific value of the bounded target. See [capture audit](../../../archive/early-development/research/reports/coverage-capture-label-audit.json).

The inverse-variance follow-up used weights 1.464577 for material and 0.535423 for captures, derived only from training labels. With otherwise matched shuffled Adam settings, final validation loss was 0.072733. Material pair-difference MSE improved to 0.027415, while capture pair-difference MSE rose to 0.076676, slightly worse than its constant baseline. This option also trades one criterion against another and is not promoted as a general improvement. Peak RSS was 172.62 MiB. See [criterion-balance comparison](../../../archive/early-development/research/reports/criterion-balance-epoch1.json).

A saved-checkpoint evaluation of the initial chess position ran successfully but predicted about -0.11794 for material/16 and +0.69904 for signed capture gain/9; both rule-defined targets are zero. This is direct evidence that the small pilot does not yet provide reliable position evaluation. Do not confuse the working training/inference path with a trained chess engine. See [raw evaluator output](../../../archive/early-development/research/reports/checkpoint-start-position.json).

The bounded-shuffle follow-up used the same initialization, Adam learning rate and 72-pair count with buffer size 24. Peak RSS was 172.82 MiB; measured process CPU time between start and finish events was 89.02 seconds over 182.08 elapsed seconds with duty 0.5. Aggregate validation loss improved to 0.068740, but material MSE worsened from 0.027458 to 0.062765 while capture MSE improved from 0.168919 to 0.109518. Pair-difference MSE was 0.028991 for material (worse than the constant baseline) and 0.073686 for captures. This is an uneven tradeoff, not an across-criterion improvement or a time-to-quality win. Preserve per-criterion gates and inspect target balance before promoting this option. See [shuffle comparison](../../../archive/early-development/research/reports/shuffle-comparison-epoch1.json).

The 169-pair coverage pilot provides a larger resource check. One resumed second epoch completed 338 total updates in 773.4 seconds with bounded shuffle and `--cpu-duty 0.5`; peak process RSS was 175.4 MiB. Validation loss changed from 0.074551 after epoch 1 to 0.073817 after epoch 2, but the frozen test split moved from material/capture MSE 0.032032/0.040906 to 0.039981/0.034796. Because the criteria trade off, the first epoch remains the selected checkpoint under the rule “improve validation without sacrificing a criterion”; epoch 2 is retained as an audit artifact, not promoted. This demonstrates that the serial sparse Adam path fits comfortably under the laptop memory budget, while useful chess generalization remains unresolved. See [epoch 2 test evaluation](../../../archive/early-development/research/reports/coverage-test-epoch2.json).

The exact Adam run (`runs/adam-paced-001`, seed 47, learning rate 0.001, CPU duty 0.5) completed 72 pairs at 172.92 MiB peak RSS. Training plus final validation took 158.84 seconds including pacing. Validation loss was 0.074709, versus 0.074886 for exact SGD and 0.074580 for the more expensive rotating-cache hybrid. These are endpoints at different elapsed times and optimizer settings, not matched time-to-quality results.

Adam's criterion pair-difference MSE values were 0.027948 and 0.074510, compared with training-mean constant predictions at 0.028646 and 0.076646. The approximately 2.4% and 2.8% reductions are modest development evidence. They do not establish strategic evaluation, seed robustness, internal-circuit necessity or final-test transfer. The final checkpoint contains all seven parameter arrays, fourteen Adam moment arrays and optimizer step 72. Resuming from step 24 reproduced the uninterrupted step-72 endpoint: actual file sizes and SHA-256 checks matched across all 21 arrays, optimizer/config/cursor metadata matched, and validation metrics matched exactly. This checks this fixed-order run on the current backend; shuffled-order resume remains unverified. See [comparison report](../../../archive/early-development/research/reports/optimizer-comparison-epoch1.json) and [resume evidence](../../../archive/early-development/research/reports/adam-resume-equivalence.json).

## What went wrong

- The two-position comparison held both methods to the same block. It could not establish a whole-model speedup.
- Shuffling, reweighting and additional training helped one criterion while hurting another. The first epoch stayed selected under the original validation rule.
- The label audit reused the chess library for legal moves. It verified the target calculations and left their scientific usefulness open.

## Files

- [Sparse training plan](../../../documentation/design/supervised-baselines/low-memory-training.md) and [cached circuit plan](../../../documentation/design/supervised-baselines/cached-circuit-training.md)
- [Training code](../../../.codebase/scripts/supervised-baselines/train-pilot.mjs)
- [Archived run evidence](../../../archive/early-development/research/reports/)
