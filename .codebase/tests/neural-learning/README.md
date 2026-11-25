# Neural feedback and memory tests

Run `npm test` from the repository root. These checks use fixed inputs to test how the code learns, replays saved activity and restores the last complete state.

- [Association and controls](association-validation.test.mjs) check bounded association outcomes and their matched controls.
- [Reader](neuron-reader.test.mjs) checks the named cells, returned activity and rejection of invalid inputs.
- [Recorded feedback](memory-assay-recorded.test.mjs) checks receipt accuracy, error handling and safe restart.
- [Eye memory replay](eye-memory-audit.test.mjs) and [recovery](eye-memory-recovery.test.mjs) check the saved activity and exact return to the last complete state.
- [Readout capacity](eye-readout-capacity.test.mjs) tests score bounds and refuses to open data from an active run.

[All software tests](../README.md) · [Neural-learning plans](../../../documentation/design/neural-learning/README.md)
