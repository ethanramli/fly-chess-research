# Memory estimate calculation

A table slot for every possible pair of cells would take 72.048 GB with four-byte numbers. Storing only the connections the graph contains takes 23.691 MiB for the wiring arrays. A running program also uses memory for other work. The sources behind the old estimates of **64 GB** and **about 250 MB** remain unidentified. [Volume 1, Chapter 4 plan](04-experimental-process.md)

## Estimate wiring memory from rows, connections and bytes

The file `.cache/full.npz` is 39,910,529 bytes. Its headers give 134,209 neurons, 2,700,513 directed connections and 34,153,566 individual synapses. Each stored connection combines synapses between the same two cells. The source has 139,255 neurons before filtering. The file uses a five-synapse threshold. Its SHA-256 is `4d63295f5e0d9b9ca7b4cf7802f975c2fc9fad87f29ee451305ccab5de02abe2`. [Graph loader](../../../../.codebase/src/runtime/graph.mjs)

GB and MB use powers of 1,000. GiB and MiB use powers of 1,024. The calculations below cover the named arrays. Loading, model parameters, gradients, cached weights and the runtime use additional memory.

| Allocation | Calculation | Size |
| --- | --- | ---: |
| Dense directed float32 graph | 134,209 × 134,209 × 4 | 72,048,222,724 bytes, 72.048223 GB, 67.100136 GiB |
| Dense directed float64 graph | 134,209 × 134,209 × 8 | 144,096,445,448 bytes, 144.096445 GB, 134.200273 GiB |
| One float32 table after rounding down to 131,072 cells | 131,072 × 131,072 × 4 | 68,719,476,736 bytes, 68.719477 GB, exactly 64 GiB |
| Sparse pointers, indices and weights | 134,210 × 4 + 2,700,513 × 8 | 22,140,944 bytes, 21.115250 MiB |
| Sparse graph with signs | Add one byte per stored connection | 24,841,457 bytes, 23.690660 MiB or 24.84 MB |
| Sparse graph with two state vectors | Add 2 × 134,209 × 4 | 25,915,129 bytes, 24.714593 MiB |
| Sparse graph with 17 vectors saved across eight steps | Add 9,126,212 bytes | 33,967,669 bytes, 32.394094 MiB |
| Sparse graph, 17 vectors and the input and output indices | Add 13,852 bytes for 2,048 inputs and 1,415 outputs | 33,981,521 bytes |

The dense table has 18,012,055,681 cells and includes absent connections. In the chapter the dense estimate is rounded to 72.05 GB or 67.10 GiB (67.100 GiB at three decimals), and sparse wiring to 23.69 MiB. Sparse wiring uses about 1/2,900 of the float32 table's storage. The rounded graph example explains one way to calculate exactly 64 GiB. The earlier estimate's assumptions remain open. [Full derivation and provenance](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/literature/writings/01-methodology/04-memory-estimate-calculation.md)

## When search needs extra memory

The search runner defaults to 32 simulations and at most 4,096 search nodes. It reuses one brain and evaluates one position at a time. A 32-copy dense design would use 2,305.543127 GB for wiring alone. Six private dense models would use 432.29 GB. A separate hypothetical with 2,048 simultaneous sparse copies and a 17-vector history would use 69.565786 GB or 64.788187 GiB. The number of serial rollouts alone does not set either memory cost. [Search code](../../../../.codebase/src/search-and-feedback/monte-carlo-puzzle-search.mjs)

A 256-position training batch across eight steps would need 1.023933 GiB for the saved states and 2.575410 GiB for one full edge-by-batch buffer. The serial implementation avoids that buffer. [Training plan](../../../../documentation/design/supervised-baselines/low-memory-training.md)

## Recorded process memory

Resident set size, or RSS, measures process memory in use. Compare measurements only at matched workloads.

| Workload | Recorded peak |
| --- | ---: |
| September 29 artificial-target training | 130.01171875 MiB. [Saved record](../../../../archive/early-development/research/reports/lowram-feasibility.json) |
| Two evaluations and 48 candidate presentations in one Monte Carlo profile | 118.375 MiB. [Saved record](../../../../archive/early-development/research/reports/monte-carlo-neural-profile-v2-2026-10-07/report.json) |
| October 31 response test, 64 steps and 18 samples | 244.09765625 MiB, about 244.098 MiB or 255.954944 MB. The exact command is missing. |
| Native latency comparison | 250.8203125 MiB. [Saved record](../../../../archive/early-development/research/reports/training-latency-2026-10-19/wasm-reuse-latency-v2/round0-nativeOriginal/report.json) |
| November 3 pathway trace and second engineered memory test | 275.23046875 and 330.46875 MiB respectively, sampled. |
| November 4 fourth memory test dry run, 1,705 passes of eight steps | 279.2 MiB (292.8 MB), with 8 minutes 40 seconds elapsed and a 33 MiB cell cache. |
| Full third memory test, with 21,054 cached passes | 1,058 MiB. |
| November 8 own-connections dry run, 8,922 passes per worker | 274–281 MiB per worker, measured with six workers. [Run report](../../../reports/fly-connections-memory-v1-2026-11-07/README.md) |

The exact fourth dry-run command and artifact paths are in the [original record](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/literature/writings/01-methodology/04-memory-estimate-calculation.md#L276). A 250 MB measurement would be 238.418579 MiB. A 250 MiB measurement would be 262.144 MB. Neither the nearby measurements nor the 256 MiB Node heap flag identify the original run. To retain the original claim, find that run's exact command, inputs and whole-process RSS receipt.
