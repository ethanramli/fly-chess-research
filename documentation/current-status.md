# Current status

**2026-12-10 15:40.** Sparse consolidating memory (Volume 2, chapters 3 and 5). The retests are finished. Limits first: this was the third test of the rule, after two rule changes; 75 of 700 chess boards were left out because a move looked exactly like an opposite-outcome move, so the boards are easier than a random sample; chess test 2 sits near its limit (0.133, limit 0.15); replay keeps boards outside the connections; chess scores only boards it was taught. Result: under the rules fixed on 2026-12-09, the memory met all five fixed tests on fresh seeds, for made-up smells (seeds 46 to 50, 50 lessons) and chess (seeds 37 to 39, 20 lessons). An outside reviewer passed the report on the third round. Next: the researcher decides whether the memory goes forward to Volume 3. [Checkpoint report](../research/reports/sparse-consolidating-memory/README.md) · [Retest rules](design/neural-learning/sparse-consolidating-memory.md#revision-2026-12-09-retest-after-both-gate-tests-failed) · [History](history.md#gate-retest-passed)

## Last result

The planned capacity test for Volume 2, chapters 3 and 5, found connection settings that ranked the safe capture first on one of three boards. The passing cutoff was two. A later search found settings on all three boards and awaits independent review. Properties 1 through 3 remain open. The model has yet to demonstrate transfer to unfamiliar positions. [Fly Connections Memory report](../research/reports/fly-connections-memory-v1-2026-11-07/README.md)

## Next step

The test compares verified and swapped feedback after lowering how strongly the circuit responds. The learning-off dry run on November 27 matched the saved starting scores exactly, and scores stayed fixed with learning off. It used the laptop's copy of one inhibition file in place of the replay's copy. The arrays in that file are identical, and the exact starting scores show the swap changed nothing the test reads. [Three-board plan](design/neural-learning/three-board-feedback-test-2026-11-14.md) · [Dry run record](history.md#three-board-dry-run) · [Scale check](../research/reports/fly-connections-memory-v1-2026-11-07/calibration-replay-2026-11-14/README.md)

The replay diary still needs a Stage 1 implementation. The researcher approved the design on November 18. The November 23 revert removed the Stage 1 code. Getting Stage 1 ready again requires a research decision. The design tests assisted retention in Volume 3. Each graph run requires separate approval. [Replay diary plan](design/neural-learning/replay-diary-memory-design-2026-11-17.md) · [Approval record](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/project/decision_log.md#L1891)

## Open decisions

- Request independent review of the later three-board capacity search or retain it as a limited development result.
- Approve the six three-board feedback runs. The dry run passed.
- Decide whether to rebuild the reverted Stage 1 replay diary implementation.

[Past decisions and corrections](history.md)
