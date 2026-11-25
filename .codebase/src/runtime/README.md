# Graph simulation and storage

These modules load the wiring map, calculate activity on its existing connections, and save model state.

[Src guide](../README.md) · [Code guide](../../README.md)

- [blocks.mjs](blocks.mjs)
- [circuit.mjs](circuit.mjs)
- [graph.mjs](graph.mjs)
- [storage.mjs](storage.mjs)

- [sparse-accumulator.mjs](sparse-accumulator.mjs): WebAssembly accumulator with bounded memory and no package dependency. It stores the sparse matrix by row. See the [candidate validation](../../../archive/early-development/research/reports/move-latency-wasm-2026-10-10/README.md).
