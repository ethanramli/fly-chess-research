# What the early runtime and playing strength checks established

## Result

Reusing unchanged scores saved 27.0% of time in one search sequence and left the wrong move first. Three repeat runs of the retained training setup took 58.1%, 59.9% and 59.5% less selected-lesson time. The earlier larger reduction did not reproduce within the declared band. The old rating games did not locate the model on a measured reference scale. These results serve Volume 1, *Experimental Process*, and Volume 5, *Chess*.

## Versions

| Date | Comparison | Result |
| --- | --- | --- |
| 2026-10-07 | Cached and fresh search | The same choice took fewer presentations in the repeated-root workload. |
| 2026-10-10 and 2026-10-11 | Initial FlyBench games and a changed-player follow-up | The estimates are excluded from the replacement calibration plan. |
| 2026-10-19 | Paired latency comparison and repeats | The retained setup reduced time on selected lessons under the tested conditions. |

## What was tested

### Reusing scores

The [cached-root PUCT benchmark](../../../archive/early-development/research/reports/cached-root-search-v4-2026-10-07/README.md) tests the actual application: 32 identical root candidates run freshly for the repeatability check, then reused once when Monte Carlo evaluates the same root and memory. The child assessment remains fresh. Across this sequence, time falls 27.0% and presentations go from 112 to 80 while both searches still choose a verified failure. This is a local latency gain without a choice gain.

### Early search cost profiles

an equivalent precomputed signed-magnitude cache is measured on one matched adaptive cycle, reducing this fixture from 60.25 s to 45.66 s. A separate full-graph PUCT diagnostic measured two position evaluations at 22.68 s, with per-candidate neural forward passes dominating. A 16/32 forcing shortlist cut paired assessment time 43.5% on one development position and retained its sole verified win, but the fly still selected a verified failure. These are stage-2 measurements only; learning was not tested by these profiles. Full-run, multi-position and time-to-quality profiling remain pending. See [current status](../../../documentation/current-status.md), the [matched learning profile](../../../archive/early-development/research/reports/learning-iteration-profile-signed-weights-2026-10-07/README.md), the [Monte Carlo profile](../../../archive/early-development/research/reports/monte-carlo-neural-profile-v2-2026-10-07/README.md) and the [paired shortlist profile](../../../archive/early-development/research/reports/forcing-shortlist-paired-v3-2026-10-07/README.md).

### Exact training latency

The all-phase archived-state screen is complete. Cross-lesson corresponding states have median 19.03% changed neurons; adjacent states have 59.59%. That was a screen for repeated states, not a test of faster simulation.

The accepted paired comparison reported 913.802 seconds for the original and 282.127 seconds for the retained setup across 24 selected lessons, a 69.126% reduction. Counting complete cold processes gave 987.220 seconds and 327.700 seconds, a 66.806% reduction. The two rounds reduced lesson time by 51.56% and 75.58%, about 3.24 times the pooled selected-lesson throughput. The repeatability check measured a mean reduction of 59.2%. It used the upgraded laptop and kept the same implementation and binaries. These comparisons do not cover a whole curriculum. [Accepted comparison and repeats](../../../archive/early-development/research/reports/training-latency-2026-10-19/accepted-result.md)

### Retired runtime measurements

These older records add component and observer measurements. They are not new learner results.

| Record | Measured values and meaning |
| --- | --- |
| [Learning-iteration latency](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-07-learning-iteration-latency.md#L1) | The matched iteration profile recorded 109.09 s for the baseline and 130.89 s for the compared path, with 1.37 s, 10.8 s, 21.28 s, 188.28 s, 253.05 s and 661.48 s component timings. The 14/24 coverage was partial, so it did not establish a training-wide speedup. |
| [Zero-reset move latency](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-10-move-latency-zero-reset.md#L1) | The reset comparison recorded 11.001 s and 11.25% for one timing slice, 16.52% and 21.45% for derived reductions, 17.396 s and 26.968 s in component timings, and 220/220 paired checks. The larger totals were 222.109 s, 222.344 s, 465.392 s, 481.378 s, 7920.04 s, 7959.94 s, 8413.32 s, 9818.33 s and 991.86 s; they remain separate workloads, not pooled. |
| [Checkpoint-sync repair](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-10-checkpoint-sync-repair.md#L1) | The repaired checkpoint path recorded 8.098 s, 8.516 s and 8.660 s component timings, with 7.963 s and 82.603 s in the associated run. Reported reductions were 10.16%, 19.13%, 6.94% and 40.18%; 222/222 checks passed. |
| [Training-latency handoff](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/training-latency-state.md#L1) | The handoff preserved repeat timings 172.096 s, 184.727 s and 187.664 s, plus 429.130 s, 447.550 s and 456.159 s comparison totals. Associated repeat reductions were 58.069%, 59%, 59.156%, 59.504% and 59.897%; these are historical observations, not a new pooled estimate. |

The 2026-10-19 journal also records persistence medians 329.252 ms, 209.070 ms and 92.214 ms; later codec medians 267.695 ms, 86.595 ms and 68.586 ms; and native publication 257.730 ms versus 28.764 ms. These are component timings. The accepted selected-lesson comparison of 913.8016641 s versus 282.1271928 s and cold totals of 987.2199233 s versus 327.6996793 s are summarized above.

### Evaluation games

The original player lost consecutive games against the configured 1320 Stockfish setting. After 12 games the old nominal estimate was 760.3 with rating deviation 172.2. The run stopped after 13 games. The seed-48 follow-up changed the player's parameters, inherited the earlier estimate, reset its uncertainty and stopped after 3 losses. Exclude both samples from the replacement fit. Neither identifies a 400 Elo player. [Original run](../../../archive/early-development/research/reports/flybench-current-fly-50-2026-10-10/README.md)

The review considered other low-strength opponents before the replacement proposal returned to a local Stockfish pool. Maia's training bands are human move prediction targets. Phalanx's `-e 1...99` setting changes its move selection and has no measured Elo equivalence here. The hosted Nova presets add a temperature schedule and Stockfish filter that the downloaded weights lack. None of these candidates supplied a measured low rating for the older FlyBench games.

## What went wrong

- The old follow-up changed the player and reused the prior estimate. The replacement plan starts with a fresh, pinned player and fresh games.
- A published Stockfish chart put Skill Level 0 at about 1347 under its own conditions. Recommending it as automatically weaker than the configured 1320 floor was unsupported.
- A Windows native ONNX binding failed to load. FlyBench moved the optional Nova adapter to WASM. This did not establish the model's live memory or rating.
- The pooled latency estimate hid variation between rounds. The accepted report keeps the later repeatability results and withdraws the greater-than-83% target.

## Files

- [Earlier measurements](earlier-measurements.md) gives exact recorded values with links to the original context.

- [Evaluation and performance plans](../../../documentation/design/evaluation-and-performance/README.md)
- [FlyBench software audit](../../../archive/early-development/research/reports/flybench-software-2026-10-10/README.md)
- [Raw training latency report](../../../archive/early-development/research/reports/training-latency-2026-10-19/README.md)
