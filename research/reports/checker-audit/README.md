# Can the chess teacher's answers and boards be trusted?

Volume 3 (*Can a Fly Play Chess?*, reasoning), chapters 4 and 5. **Status 2026-12-24 10:20:** the checker passed. The board generator had a fault, which is fixed. Older twin scores need a recount.

## Result

- **The checker is right on every move tested.** It agreed with Stockfish 19 and with separate board geometry on 14,374 moves, 103 en passant captures and 200 boards from the new Phase B and C sets. There were 0 mismatches.
- **The pair generator made impossible boards.** It edits one square of a real position, and it never counted pieces. Some boards had, for example, eight black pawns and three black rooks.
- **The Phase A screening twins contain such boards.** They affect 105 of the 428 pairs: 11 good boards and 94 bad boards. The 760 lesson boards contain none.
- **The fault does not hide a fly lead in the baseline.** On the 323 possible pairs, the fly's dense memory scores 0.576, 0.446 and 0.521 on seeds 37, 38 and 39. Eyes straight to the Kenyon cells scores 0.527, 0.619 and 0.508. Shuffled wiring scores 0.565, 0.588 and 0.618.

The generator now refuses a board when one side has more extra pieces than its missing pawns could have become. Every later pair set uses this rule.

## Which sets had impossible boards

| Set | Pairs | Pairs with an impossible board |
| --- | --- | --- |
| Phase A screening twins | 428 | 105 |
| Relationship trace, training | 207 and 132 | 43 and 32 |
| Relationship trace, development | 200 and 228 | 47 and 58 |
| Equal-count check | 411, 409 and 302 | 29, 32 and 14 |
| Fresh familiar pairs, games 1201 to 1500 | 119 | 34 |
| Fresh new-kind pairs, games 1501 to 1800 | 558 | 90 |

Results already reported on these sets keep their numbers. The [Phase A fixes](../phase-a-fixes/README.md) report gives its verdict under its written rule and a recount without the 105 pairs. The [reader ceiling](../reader-ceiling/README.md) dropped the impossible pairs before it read any activity.

## How the checker was tested

The checker says which replies can capture the piece that just moved, which attackers are pinned, and whether the move is safe. The audit worked out the same facts twice more:

1. Stockfish 19 listed the legal replies after each move.
2. Separate code found attackers and pins from the piece positions alone, without the chess library that the checker uses.

| Test | Moves | Can be recaptured | Pinned attacker | Opponent in check | Mismatches |
| --- | --- | --- | --- | --- | --- |
| 10,000 random game moves and both boards of 2,187 pairs | 14,374 | 6,371 | 76 | 752 | 0 |
| Every en passant capture in games 1201 to 2400 | 103 | 98 | 1 | 8 | 0 |
| 100 trial pairs from the Phase B and C sets | 200 | 124 | 88 | 6 | 0 |

The first try on the trial pairs reported 24 mismatches. The audit had scored the exchange-value boards with the plain recapture rule. After it used the protocol's exchange-value rule, none remained.

With 0 errors in 14,374 moves, the true error rate on moves like these is below about 0.02% (3 divided by 14,374, a 95% limit). Rare cases have weaker support: the main test held 76 moves with a pinned attacker and 23 promotions.

## What the Phase B and C generators do

One script now makes every set the [protocol](../../../documentation/design/research-goals/transfer-and-combination-protocol-2026-11-03.md) names. It tries all legal non-king moves in a random order and keeps at most one move per board.

- **Double pawn moves that lose the pawn en passant are left out.** The pawn is captured away from its landing square, so the checker calls the move safe. The main test met 49 of these.
- **Piece counts stay balanced.** The first trial pin pairs mostly added a white piece to the good board, so counting pieces would have given the answer. A pair is now skipped if it widens the running gap beyond 2 pieces or 9 points of material. Twenty pin pairs then ended with equal counts for the moving side, and 8 points of extra material on the good boards.
- **The exchange-value sets cannot be balanced.** The captured piece is worth more on the good board, because that is the idea being taught. The simple-learner and fixed-sum arms measure how far that shortcut goes.

## Limits

- The recapture and exchange-value test sets need about 6 to 7 games per pair, so each needs roughly 140 to 210 games.
- The script that seals locked sets covers only Phase A's quotas. It needs Phase B, C1 and C2 quotas before those sets can be sealed.
- The audit used training and development games only. No locked board was read.

## How to run it

Code: [`audit-landing-checker.mjs`](../../../.codebase/scripts/data/audit-landing-checker.mjs), [`find-phase-pairs.mjs`](../../../.codebase/scripts/data/find-phase-pairs.mjs), [`board-geometry.mjs`](../../../.codebase/src/search-and-feedback/board-geometry.mjs) and [`recount_possible_twins.py`](../../../.codebase/scripts/reasoning/recount_possible_twins.py). Outputs stay on the laptop in `runs/checker-audit-2026-12-24` and `runs/phase-pairs-try-2026-12-24`.

## Versions

| Version | Date | Change |
| --- | --- | --- |
| 1 | 2026-12-24 | Audit of the checker, the piece-count fault and the Phase B and C generators. |
