# Volume 2, Chapter 3 — To Learn: puzzle-learning system design

## Purpose and pass rule

This page defines the shared path from a public chess position to verified feedback and memory. It changes no experiment by itself. A design pass requires the fixed conditions and gates below; only an experiment-specific approval can then authorize a run.

Question: can verified chess consequences change the model's unaided legal choice and survive an unfamiliar board?

This page owns shared architecture. Individual experiments link here instead of repeating it. The model receives a public board, history, task criterion, and candidate action. A teacher independently verifies the consequence. The receiver updates only from measured local activity. Search may investigate bounded continuations, but search output is not a neural label.

## Fixed conditions

- Keep all legal actions available; never blacklist a bad move.
- Compare informative feedback with absent, shuffled, and disabled-plasticity controls using identical board/action/certificate sequences.
- Persist a pending receipt before acknowledgment and resume it without applying the update twice.
- Record every legal-action score before and after each event. Separate same-board repair, retention, unfamiliar transfer, and counterfactual transfer.
- Keep historical laptop guards: heap `256` MiB, RSS `768` MiB, free memory `256` MiB, and CPU duty `0.5`.

## Gates

Advance only after verified same-board repair, repeat/reset/restoration, non-regression of a trained sentinel, and matched-control superiority. Then test disjoint positions and a changed relation. A better reviewed margin, external search success, or immediate retry is not reasoning evidence.

## Historical command and result

```powershell
node --max-old-space-size=256 .codebase/scripts/puzzle-neural.mjs --out research/reports/puzzle-neural-v1-2026-10-06 --cpu-duty 0.5
```

The run delivered `32` receipts, `24` certificates, and `52` passing tests, but full-root choice failed. Exact evidence is in the [puzzle-neural report](../../../archive/early-development/research/reports/puzzle-neural-v1-2026-10-06/README.md). This architecture is a hypothesis, not a biological claim.
