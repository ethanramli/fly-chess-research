# Graph simulation and storage tests

These checks cover loading wiring, updating activity, saving model state and recovering the last complete checkpoint.

[Tests guide](../README.md) · [Code guide](../../README.md)

- [circuit.test.mjs](circuit.test.mjs)
- [graph-controls.test.mjs](graph-controls.test.mjs): the wiring shuffle keeps degrees, signs and synapse totals and repeats with its seed; direct eye inputs reach Kenyon cells from excitatory eye cells only.
- [sparse-accumulator.test.mjs](sparse-accumulator.test.mjs)
- [storage.test.mjs](storage.test.mjs): disk checkpoint inference and resumed SGD/Adam updates in both precisions.
- [source-closure.test.mjs](source-closure.test.mjs): import-closure walk, package/Node identity and manifest-hash sensitivity on a temp tree.

Run `npm test` from the repository root. Software checks do not establish biological validation or useful learning.
