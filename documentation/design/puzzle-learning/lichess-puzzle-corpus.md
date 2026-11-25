# Volume 2, Chapter 3 — To Learn: Lichess puzzle corpus

## Purpose and pass rule

This plan tests whether the corpus supplies candidate experiences without putting the answer in the input. It changes only import and audit data. A pass requires pinned provenance, legal rows, disjoint families, and unknown handling; only then may the corpus feed a lesson pipeline.

Question: can the Lichess corpus supply candidate experiences without making the answer part of the input?

Import only pinned, licensed rows. Validate FEN, side to move, legal actions, source line, task horizon, and family identity. Keep descendants and changed positions in one split. The corpus supplies candidates; it does not certify the neural consequence.

## Cutoff

Before training, independently audit a bounded sample, freeze source hashes and family splits, and define unknown handling. Reject rows with illegal state, missing provenance, or leaked solution features.

## Historical status

The 21 October update and source findings remain in the [archived page](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/archive/early-development/documentation/design/puzzle-learning/lichess-puzzle-corpus.md) and [report](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/archive/early-development/research/reports/lichess-puzzle-corpus-v1-2026-10-05/README.md).
