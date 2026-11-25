# Volume 2, Chapter 3 — To Learn: Stockfish position-value teaching

## Purpose and pass rule

This plan tests whether an engine-derived target improves a verified task choice without replacing the fly's learning test. It changes only the proposed target and keeps proof, choice, and search separate. A pass requires verified repair, retention, controls, and disjoint transfer; training remains paused.

Question: does an engine-derived target improve a verified task choice without replacing the fly model's learning test?

Stockfish may propose a move or bounded line. An independent verifier must certify the declared consequence. Keep engine score, task certificate, neural choice, and search-assisted choice separate. Do not call a lower engine loss reasoning.

## Conditions and cutoff

Freeze engine version, threads, hash, node or time budget, task horizon, source identities, and held-out families. Require verified target repair, sentinel retention, reset/restoration, matched-control superiority, and disjoint transfer.

## Historical result

The earlier target comparison found mate-deadline mismatch. Exact numbers and commands remain in the [archived design](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/archive/early-development/documentation/design/puzzle-learning/stockfish-value-teaching.md) and [report](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/archive/early-development/research/reports/stockfish-target-feasibility-v1-2026-10-07/README.md). Training is paused.
