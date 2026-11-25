# Volume 1, Failed Attempts: Can stronger gains change a move choice?

Ran on 2026-10-05. Result: [puzzle memory diagnostics](../../../research/reports/puzzle-memory-diagnostics/README.md).

This plan checks whether changing the model gains by hand can change its choice. It uses the same input and the same score rule for every comparison.

The [failed board/action association](../chess-input/board-action-association.md) did not change GF choices, and [saved-memory subset resets](memory-ablation.md) did not rescue them. This probe asks whether a fixed set of stronger, action-specific efficacy changes can change the existing decoder. The [specification](../../../archive/early-development/research/data/chess-memory-envelope-v1/protocol.json) was saved before measuring those interventions; its masks use cue membership and optional MBON subtype, never feedback labels.

For each of six existing informative seeds, start from naive gains. Set gains on A-only or B-only KC inputs to the existing numerical floor 0.2, either across permitted compartments or restricted to MBON12/MBON01. Leave all other gains at 1. Include a naive control. Every intervention retains released identities, wiring/signs and nonplastic parameters. Gain arrays and zero event counts explicitly mark artificial, untrained states. The floor is an unfitted engineering constraint, not a measured physiological limit or a guarantee that a learning mechanism can attain these profiles.

The original GF calibration, clipped decoder and raw/signed outputs remain fixed. No stimulation of reward neurons, `memory.observe`, teacher update, search or verifier runs. All naive responses must reproduce the original baseline exactly. Each completed intervention has an atomic checkpoint; guard thresholds, 256 heap and CPU duty match other bounded runners.
