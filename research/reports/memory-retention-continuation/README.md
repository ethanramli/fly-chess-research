# Memory retention continuation

## Result

The model retained 0.522180 of its practice score improvement after 400 noisy steps. The cutoff was 0.70, so it failed the delay test. In seed 4102, changing one answer lowered two old score gaps from 0.140130 to -0.020325 and from 0.283405 to 0.058572. This Volume 2 test used four assigned answers.

## Versions

| Version | Date | What changed | Result |
| --- | --- | --- | --- |
| Continuation development | 2026-10-31 | Tested four ways to help the model keep earlier answers. | No version learned, retained and revised the answers together. |
| Visual-input continuation | 2026-11-01 | Ran six seeds on the full graph and checked recovery. | Retention failed. Recovery matched the valid saved record, but a complete independent audit is missing. |

## What was tested

The main test taught four assigned answers, waited through 400 noisy steps (1600 model units), then changed one answer. It compared true, absent, shuffled and disabled feedback. Seeds were 4101–4106. The full graph used 20 winners, eta=2, V0=1.2 and tonic=0.75. The cubic rule used d0=0.25 and exponent 3.

The earlier capacity assays separated capacity, reversal and delay. The v1 design used 16 random synthetic items and cumulative delays of 0, 400, 1600 and 6400 units. Its marks were engineering choices, not biological cutoffs. The v2 design split capacity without noise, reversal without delay and DAN-noise dose; it deliberately had no pass marks. These tests do not measure fly retention or a biological timescale.

The continuation compared these mechanism decisions:

- A fast/slow coupled store failed retention and first reversal. The zero-coupling ablation reproduced the retention failure. The exact equation review found stable negative eigenvalues, but no numerical change was authorized.
- A four-state reservoir protected stored efficacy, but its two-step revision delayed reversal. Raising eta moved the trade-off: eta .5 gave R .732 and first reversal .320; eta 1 gave R .698 and .385. A fixed rate was not selected.
- Supralinear or cubic reservoir exit was an engineering hypothesis: weak DAN drive exits more slowly, while stronger drive revises faster. The fixed cubic comparison retained only too little of the trained improvement.
- Prediction-scaled teaching could use the circuit's current readout to distinguish a confident error from ordinary reward. It remained a declared development grid, not a result or a teacher-computed label. The required MBON-to-DAN paths had mixed signs and were not dynamically verified.
- A phase replay reconstructed 120 readouts exactly. It showed both shared-cell interference and incomplete revision on unique cells, so overlap alone is not a complete explanation. A static direct-input surrogate can test the readout explanation, but cannot prove a recurrent-network limit.
- A molecular stabilization lead from Orb2 studies supports investigating a local, reversible post-learning state. It supplies no visual-KC rule, numeric kinetics or permission to freeze a fast edge.

Recovery matched 336 updates, 53 resumed observations and seven policy choices. The first informative replay covered 1240 local observations and 120 trials, with within-seed delay ratio .756635 versus .561696 originally. Regression verification was 745/751, with six historical failures; five focused checks passed. These are replay and development findings, not held-out confirmation.

One follow-up separated overlapping input groups. The measured score loss was 0.119: one group lost 0.098 (0.021 to -0.077), another lost 0.021, and non-overlapping groups did not change. After reversal, the first reached 0.315 of its 0.400 ceiling; the second gained 0.010. Reversal used 8.75 punishment trials versus 3.58 originally, leaving about 12 trials to reward the new answer.

## What went wrong

- A pooled median hid seed-specific interference; seed 4102 remains the controlling limitation.
- An interrupted run was recovered without relaunching the original path, so recovery timing and memory are not whole-run measurements.
- Pending claims about the six-seed run and readout diagnostic became stale; later manifests show completion and 27 completed passes.
- The cubic exponent, four-state store, tonic current and model time units are engineering choices, not source-backed biology.
- The researcher corrected the stopping rule with “just dont have an endstop cycle”. The fixed development-cycle number was dropped; run limits and approval boundaries remained.

## Preserved baseline specs and safe route

Five baseline specs remain byte-identical because code or a recovery registration names them. They are not active reports, and their old folders are not navigation homes:

- [capacity-delay-v2 spec at the baseline tag](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/reports/memory-retention-continuation-2026-10-31/capacity-delay-v2-spec.md)
- [eye-graph-memory spec at the baseline tag](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/reports/memory-retention-continuation-2026-10-31/eye-graph-memory-spec.md)
- [joint-ltm-v3 spec at the baseline tag](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/reports/memory-retention-continuation-2026-10-31/joint-ltm-v3-spec.md)
- [Cubic-exit specification loaded by the runner](../memory-retention-continuation-2026-11-01/cubic-exit-spec.md)
- [recovery spec at the baseline tag](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/reports/memory-retention-continuation-2026-11-01/recovery-spec.md)

The cubic-exit runner reads and hashes its specification at the original path. Earlier runner comments and saved receipts use the original file names. Use the tagged copies above for those versions.

## Additional saved measurements

### Earlier synthetic and visual measurements

- Grid result, `prediction-reservoir-v1`, 108 cells, 12 development seeds, 671.5 s wall, 80 MiB peak RSS: 19 of 28 gated cells pass, against 11 of 28 for the fixed-pulse local rule on the same seeds. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-31-memory-goal-continuation.md#L91)
- Noise (Part C): at e=.1 mean margin at delays 400/1600/6400 is .694/.662/.491 (was .641/.314/.024), greedy 1.0 throughout, half-margin not reached (was 1600). [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-31-memory-goal-continuation.md#L152)
- Direct current of 1.5 on 40 visual KCs gives KC 1.52 and MBON rises of .007-.046. DANs reach 1.49 with current 1.5. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-31-memory-goal-continuation.md#L204)

### Elapsed time for the visual run

- The run took 4193.823 s wall and reported 291.008 MiB peak RSS. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-11-01-visual-memory-continuation.md#L5)

## Files

- Plan: [neuron reader and memory design](../../../documentation/design/neural-learning/neuron-reader.md)
- Raw results: files in this folder; run outputs are on this laptop under `runs/memory-retention-2026-10-31/` and `runs/memory-retention-2026-11-01/`.
- [Development comparison](development-comparison-v2.json), [static feedback counts](feedback-path-feasibility-v1.json) and [source evidence](source-evidence/)
