# Earlier position-scoring proposal

**Date:** 2026-09-28. **Status:** historical proposal; it is not the current primary question.

This draft asked whether a fly-inspired model could learn strategic evaluation from labeled chess positions. It treated chess as a controlled test of generalization, not as proof that a living fly understands chess. The later project direction asks whether a simple organism-derived system can reason through experience and verified consequences. Use the [current research goals](../../documentation/design/research-goals/README.md) for that question.

## Draft question

> Can a connectome-constrained model acquire task-relevant strategic evaluation from explicit position-assessment supervision and use that understanding on unseen chess positions?

## Draft hypothesis

Explicit evaluation criteria might generalize better than move prediction or outcome labels alone. The proposed criteria included central control, king safety, piece activity, threats and tactical opportunities.

## Evidence the draft would have needed

- held-out positions and puzzle families;
- new combinations of familiar strategic motifs;
- criterion-level assessment of tactical blunders and opportunities;
- matched performance with and without external search;
- multiple training seeds and uncertainty intervals; and
- compute, parameter, memory and latency measurements.

A high playing rating alone would not support the cognitive interpretation. The comparison would need ablations showing whether performance came from learned evaluation rather than search depth, legal-move filtering or memorized training data.

## Limits

This was a computational proposal, not evidence that a biological fly plays chess. It did not establish human-like or master-level evaluation. A positive result would have shown what one constrained model can compute under stated assumptions; a negative result would have bounded that design.

The proposal remains useful as historical supervised-comparison material. Do not use it to replace the current reasoning and transfer question.
