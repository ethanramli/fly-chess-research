# Board input checks and audits

[Scripts guide](../README.md) · [Code guide](../../README.md)

[Design and scientific boundaries](../../../documentation/design/chess-input/README.md)

- [audit-chess-cue-learning.mjs](audit-chess-cue-learning.mjs)
- [audit-chess-cues.mjs](audit-chess-cues.mjs)
- [audit-compartment-input.mjs](audit-compartment-input.mjs)
- [audit-compartment-preflight.mjs](audit-compartment-preflight.mjs)
- [audit-relational-cues.mjs](audit-relational-cues.mjs)
- [audit-representation-learning.mjs](audit-representation-learning.mjs)
- [compare-representation-learning.mjs](compare-representation-learning.mjs)
- [preflight-compartment-input.mjs](preflight-compartment-input.mjs)
- [probe-chess-cues.mjs](probe-chess-cues.mjs)
- [probe-relational-cues.mjs](probe-relational-cues.mjs)
- [validate-chess-cue-learning.mjs](validate-chess-cue-learning.mjs)
- [validate-compartment-input.mjs](validate-compartment-input.mjs)
- [build-eyes-v1-pictures.py](build-eyes-v1-pictures.py): one-off generator of the frozen Eyes v1 pictures.
- [check-eyes-v1.mjs](check-eyes-v1.mjs): static Eyes v1 check; no graph simulation.

Run from the repository root. Use the documented resource guards for experiments. Frozen protocols pin old source identities; use their archived sources for historical reproduction.

- [run-input-pattern-check.mjs](run-input-pattern-check.mjs) measures move separation and simple comparisons after exact-run approval. See the [paused input check](../../../documentation/design/chess-input/input-pattern-check-2026-11-23.md).
