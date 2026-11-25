# Evaluation and benchmarking commands

[Scripts guide](../README.md) · [Code guide](../../README.md)

This folder holds the live commands for the untrained move demo, FlyBench, and
the registered training-runtime checks. Run commands from the repository root.
The design pages describe resource limits and scientific boundaries.

- [benchmark.mjs](benchmark.mjs): benchmark the current circuit.
- [fly-pawn-move.mjs](fly-pawn-move.mjs): run the small pawn-move demo.
- [flybench.mjs](flybench.mjs) and [audit-flybench.mjs](audit-flybench.mjs): run
  and audit resumable FlyBench games.
- [fetch-nova.mjs](fetch-nova.mjs): fetch the pinned Nova model used by the
  optional FlyBench opponent.
- [profile-g0-training-pipeline.mjs](profile-g0-training-pipeline.mjs): profile
  the registered teaching pipeline; its runtime checks import this file.
- [audit-training-latency.mjs](audit-training-latency.mjs) and
  [audit-training-runtime.mjs](audit-training-runtime.mjs): verify the
  registered training timing records.

See the [evaluation and performance designs](../../../documentation/design/evaluation-and-performance/README.md)
before running a benchmark or FlyBench.
