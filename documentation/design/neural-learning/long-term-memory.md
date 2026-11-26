# Volume 2, The Classroom, chapters 3 and 5: Does the circuit improve stored recall?

Ran on 2026-11-01. Result: [Long-term memory report](../../../research/reports/long-term-memory/README.md).

Give two players the same memory lookup. Add the circuit’s score to one of them. Test all four answers after a delay and again after teaching a changed answer. A positive gap means the taught answer scores above its rival. Require a positive gap for all four. The report records the single-seed outcome and limits on its use.

## Conditions and feedback

Use the sparse full graph, eight steps of activity calculation, local cubic memory and a score from two types of mushroom-body output neurons, MBON05 and MBON07. Reuse the four saved seed-4102 patterns as lookup keys. Bind each key to the board, candidate moves and input hash. Every condition uses the same keys, so the comparison isolates how each system uses the score.

| System | Choice score |
| --- | --- |
| Model with memory | Use the latest verified consequence for an exact cue. Fall back to the neural score on unknown cues. |
| Memory only | Use the same lookup and fall back to zero. Run the graph in the background to match its forward count. |
| Model only | Use the neural score. Disable external memory writes. |

Convert the existing score `0.8*(1 - responseSum/naiveSum)-0.32` to `clip(v/0.32,-1,1)`. Each condition chooses between two candidates with a common seeded draw. Logistic temperature .1 controls how strongly the higher score is favored. Each condition gets feedback for its own choices. The checker binds the assigned answer to the board, history, candidates, selected action and phase. The task uses assigned answers on chess-shaped inputs. Every eighth trial is unknown and emits no event or lookup write.

Run the three informative conditions, then the combined system with absent, matched shuffled and disabled-learning controls. The neural pulse uses the model’s own prediction. The fixed 1.2 scale determines stimulation strength and stays the same across feedback conditions. The store receives the verified signed outcome. In the absent control, measure any neural drift without a pulse. Shuffle known pulses within each block while keeping their count and unknown positions. The disabled-learning condition delivers the true pulse and preserves both memory states.

## Schedule and passing cutoff

This pilot uses one starting seed and four assigned answers. Transfer requires a separate test on unused positions.

Give each of four associations 24 acquisition trials, then use 24 trials to reverse association 0. Each trial gives two candidate forwards, one chosen pre-teaching forward and one teaching forward. Use presentation and gap durations of 1 and 4 model units. Test all items with memory fixed after each block, after 16 fixed-seed noisy frames of duration 4, and after reversal. The earlier 400-frame assay used a different retention cutoff.

Require positive margins for all four items after acquisition, delay and reversal, with item 0 revised and items 1 to 3 retained. Compare all three systems on that criterion. Report rankings and online accuracy by block, score sources, controls and reliance on lookup. Use the declared final checks without choosing a checkpoint after the run.

## Run and audit

Use the pinned registration with fresh output. The record has one serial process, six arms, 553 forwards per arm and 3,318 total. Limits are 256 MiB heap, 2,048 MiB RSS, 256 MiB free memory, 0.5 CPU duty and 5,400 seconds.

```sh
node --max-old-space-size=256 .codebase/scripts/neural-learning/compare-long-term-memory-v1.mjs --config PATH_TO_PINNED_CONFIG --cpu-duty 0.5
```

Save activity, update, choice and feedback receipts. Checkpoint both stores, cursor, tests, randomization and pending receipt before acknowledging a trial or delay. If recovery is available, use the last published checkpoint and unchanged pins in a fresh directory. Independently reconstruct memory changes, arbitration, the random draws, certificates, control sequences and every item score. The audit uses saved graph activity. [Original registered protocol](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/reports/long-term-memory-v1-live-comparison-2026-11-01/protocol-v1.md) · [Retired runner at the baseline tag](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/.codebase/scripts/neural-learning/compare-long-term-memory-v1.mjs)
