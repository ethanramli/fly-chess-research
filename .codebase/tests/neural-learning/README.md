# Neural feedback and memory tests

Run `npm test` from the repository root. These checks use fixed inputs to test how the code learns, replays saved activity and restores the last complete state.

- [Association and controls](association-validation.test.mjs) check bounded association outcomes and their matched controls.
- [Reader](neuron-reader.test.mjs) checks the named cells, returned activity and rejection of invalid inputs.
- [Recorded feedback](memory-assay-recorded.test.mjs) checks receipt accuracy, error handling and safe restart.
- [Eye memory replay](eye-memory-audit.test.mjs) and [recovery](eye-memory-recovery.test.mjs) check the saved activity and exact return to the last complete state.
- [Readout capacity](eye-readout-capacity.test.mjs) tests score bounds and refuses to open data from an active run.
- [Brain viewer](test_brain_viewer.py) checks the scores, timeline, look-alike matching and the self-contained HTML page, using synthetic data only.
- [Twin board builder](build-twin-boards.test.mjs) tests check ids, key order, pair rows and values on two fixed development pairs, and that two shards merge to the same cache as one run; they skip when `.cache/full.npz` is absent.

[All software tests](../README.md) · [Neural-learning plans](../../../documentation/design/neural-learning/README.md)
