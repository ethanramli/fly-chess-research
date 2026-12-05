# Current status

**2026-12-06 06:40.** Sparse consolidating memory (Volume 2, chapters 3 and 5). Taught one lesson at a time on the real KC-to-MBON wiring, tuning seeds and fresh seeds 21 and 22 pass every score limit. An outside review then found that the learning rule fails test 3: it multiplies by the output cell's slope, a gradient step. Those scores do not count. The three-factor version holds test 1 and the delay but ends with 3 of 50 ideas below 0.90 on each tuning seed (lowest 0.818); it also fails the chess test on fresh seeds 31 to 33 (lowest lesson 0.45, bar 0.60). Likely cause: no limit on a weight. A soft weight limit is next. The researcher is away until 2026-12-09. [Checkpoint report](../research/reports/sparse-consolidating-memory/README.md) · [Plan](design/neural-learning/sparse-consolidating-memory.md#finding-35) · [History](history.md#frozen-label-replay)

## Last result

The planned capacity test for Volume 2, chapters 3 and 5, found connection settings that ranked the safe capture first on one of three boards. The passing cutoff was two. A later search found settings on all three boards and awaits independent review. The report gives the scope of both searches and the feedback probes. Properties 1 through 3 remain open. The model has yet to demonstrate transfer to unfamiliar positions. [Fly Connections Memory report](../research/reports/fly-connections-memory-v1-2026-11-07/README.md)

## Next step

The researcher can approve the six runs of the three-board feedback test. The test compares verified and swapped feedback after lowering how strongly the circuit responds. The learning-off dry run on November 27 matched the saved starting scores exactly, and scores stayed fixed with learning off. It used the laptop's copy of one inhibition file in place of the replay's copy. The arrays in that file are identical, and the exact starting scores show the swap changed nothing the test reads. The run took 3 minutes. [Three-board plan](design/neural-learning/three-board-feedback-test-2026-11-14.md) · [Dry run record](history.md#three-board-dry-run) · [Scale check](../research/reports/fly-connections-memory-v1-2026-11-07/calibration-replay-2026-11-14/README.md)

The replay diary still needs a Stage 1 implementation. The researcher approved the design on November 18. The November 23 revert removed the Stage 1 code. Getting Stage 1 ready again requires a research decision. The design tests assisted retention in Volume 3. Each graph run requires separate approval. [Replay diary plan](design/neural-learning/replay-diary-memory-design-2026-11-17.md) · [Approval record](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/project/decision_log.md#L1891)

## Open decisions


- Request independent review of the later three-board capacity search or retain it as a limited development result.
- Approve the six three-board feedback runs. The dry run passed.
- Decide whether to rebuild the reverted Stage 1 replay diary implementation.

[Past decisions and corrections](history.md)
