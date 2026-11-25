# Volume 2, Chapter 3 — To Learn: Stockfish-target value learning

## Purpose and pass rule

This plan tests whether an engine consequence teaches a value distinction that transfers. It changes the teaching target but keeps verified task evidence separate from engine estimates. A pass requires the stated neural and held-out gates; a search win alone cannot advance it.

Question: can a certified engine consequence teach a value distinction that transfers to a new board?

Use the shared system design: all legal actions remain available, the teacher verifies the committed action, and controls replay the same sequence. Stockfish is a proposal source, not a neural label or proof of full-game value.

## Acceptance

Freeze target definition, engine settings, legal-action domain, seed, budget, and cutoffs. Require same-board repair, repeat/reset/restoration, sentinel non-regression, matched-control improvement, and held-out counterfactual transfer. A search win does not pass the neural gate.

## Historical status

The target mismatch and decision to set this aside for Stage 1 remain in the [archived page](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/archive/early-development/documentation/design/puzzle-learning/stockfish-value-learning.md) and [report](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/archive/early-development/research/reports/stockfish-target-feasibility-v1-2026-10-07/README.md). No new run is authorized.
