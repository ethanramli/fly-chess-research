# Current status

**2026-12-10 02:10.** Sparse consolidating memory (Volume 2, chapters 3 and 5). The three-factor rule fails smell tuning and the chess test. A slope-free dopamine gate, fixed before fresh tests, fails one pinned test in each stage. Smells, seeds 41 to 45: shuffled feedback beats plasticity off by 0.075 and 0.118 on two seeds (limit 0.05). Chess, seeds 34 to 36: one lesson drops 0.15 (limit 0.10). Later checks: the shuffle excess looks like chance; chess lesson 1 loses moves whose input code matches a later unsafe move. A single store with the same replay does as well as two stores. The researcher approved a retest; four outside reviews fixed its rules before any run. Running: smell seeds 46 to 50 (shuffled feedback scored against 0.5) and chess seeds 37 to 39 on new boards without look-alike moves. [Checkpoint report](../research/reports/sparse-consolidating-memory/README.md) · [Retest rules](design/neural-learning/sparse-consolidating-memory.md#revision-2026-12-09-retest-after-both-gate-tests-failed) · [History](history.md#gate-retest-rules)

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
