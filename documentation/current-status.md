# Current status

**2026-11-25.** Graph work is paused while the researcher decides how to handle the Fly Connections Memory result and the proposed next tests.

## Last result

The planned capacity test for Volume 2, chapters 3 and 5, found connection settings that ranked the safe capture first on one of three boards. The passing cutoff was two. A later search found settings on all three boards and awaits independent review. The report gives the scope of both searches and the feedback probes. Properties 1 through 3 remain open. The model has yet to demonstrate transfer to unfamiliar positions. [Fly Connections Memory report](../research/reports/fly-connections-memory-v1-2026-11-07/README.md)

## Next step

The researcher can approve the three-board feedback test. It compares verified and swapped feedback after lowering how strongly the circuit responds. The team checked that setting against saved activity. The feedback test itself has yet to run on the complete model. [Three-board plan](design/neural-learning/three-board-feedback-test-2026-11-14.md) · [Scale check](../research/reports/fly-connections-memory-v1-2026-11-07/calibration-replay-2026-11-14/README.md)

The replay diary still needs a Stage 1 implementation. The researcher approved the design on November 18. The November 23 revert removed the Stage 1 code. Getting Stage 1 ready again requires a research decision. The design tests assisted retention in Volume 3. Each graph run requires separate approval. [Replay diary plan](design/neural-learning/replay-diary-memory-design-2026-11-17.md) · [Approval record](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/project/decision_log.md#L1891)

## Open decisions

- Request independent review of the later three-board capacity search or retain it as a limited development result.
- Approve the three-board feedback test before any launch.
- Decide whether to rebuild the reverted Stage 1 replay diary implementation.

[Past decisions and corrections](history.md)
