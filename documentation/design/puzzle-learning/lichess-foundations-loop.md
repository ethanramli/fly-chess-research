# Volume 2, Chapter 3 — To Learn: Lichess foundations loop

Question: can a frozen, auditable Lichess puzzle source provide verified experiences without leaking the answer?

This page owns source-to-experience flow. The [system design](system-design.md) owns the receiver and feedback contract. Import only licensed, pinned rows. Validate the FEN, side to move, legal actions, main line, and task horizon before training. Split by puzzle family so descendants and changed positions cannot cross train and test sets.

## Loop

1. Import a row and pin its source hash.
2. Present the board and all legal actions without the solution.
3. Record the model's unaided choice.
4. Independently verify the committed action and bounded alternatives.
5. Deliver only the certified consequence, with an explicit unknown outcome when verification is incomplete.
6. Rehearse and evaluate on held-out families; publish all legal scores.

Promotion requires verified same-board repair, retention after intervening lessons, reset/restoration, and disjoint transfer. Search-assisted success is reported separately. Do not call repetition, ranking shift, or external Stockfish analysis learning.

## Historical status

The dated `2026-10-24` addendum and earlier implementation sequence are folded into this plan. The [Lichess corpus report](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/design/puzzle-learning/lichess-puzzle-corpus.md) and [capture-comparison report](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/design/puzzle-learning/lichess-capture-comparisons.md) hold source findings and result numbers. Training remains paused pending researcher approval.
