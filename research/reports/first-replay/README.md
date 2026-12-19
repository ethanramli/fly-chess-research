# Can we replay one chess choice?

Volume 3 (*Can a Fly Play Chess?*, reasoning), chapter 4, process, and chapter 5, evidence. **Status 2026-12-19:** rules written and self-approved under the researcher's away-mode grant; recorder and checker being built. No result yet.

## Result

None yet. This page fixes the rules before the replay runs.

## Versions

| Version | Date | What changed | Result |
| --- | --- | --- | --- |
| Rules | 2026-12-19 | Wrote the replay rules, tolerances and pass, fail and inconclusive branches. | Self-approved after a focused Science Review (below). |

## Why this test comes first

Later tests ask which signals made the model pick a move. That question only makes sense if we can rerun one pick and get exactly the same answer, then rebuild it with separate code. If the rebuild disagrees, any story about "why" the model chose a move could describe a different computation from the one that ran. So the first job is a recorder that writes down every piece of one choice, and a second program that rebuilds the choice from those notes without using the original code.

## What is replayed

The December retest that passed its memory grade is the reference (`retest86b`, verdict pass). Its code `stageB86.py` has sha256 `78cf0835…40c5`, matching `retest-records-check.md` and `retest86b-manifest.json` in `runs/sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/`. All data pins in that manifest match the files on this laptop. The accepted run's files are read and never changed.

**Selection rule, fixed before the rebuild:** seed 37, full-feedback arm, the first two lessons (40 boards from training games 1,201 to 1,600; no locked set). The two decisions traced in full are the first teaching draw of lesson 1 and the first teaching draw of lesson 2, plus the draw right after each. All other 8,000 teaching draws of those two lessons are checked in compact form. The boards were taught in the retest, so they are development positions with many legal moves.

I had already seen that the first lesson-1 draw picked `f2f3` below the top-scoring move. The rule names draw positions, not boards or results, so that knowledge cannot select a favourable case.

| Available on this laptop | Missing |
| --- | --- |
| `stageB86.py`, the chess data (`keys.json`, `kc-cache.f32`, `certificates.jsonl`, `positions.jsonl`), the exclude list, and the saved teaching events and records for seeds 37 to 39 in all five arms | Weight snapshots: the retest ran without `SAVEW`, so the memory at any draw must be rebuilt by rerunning from the start |
| `.cache/sparse-memory-matrices.npz` (sha256 `2fda384c…18d0`) | That file's hash is not pinned in the retest manifest. The replay pins it now; a different file on another machine would show as a pin mismatch |

## How a choice works in this model

Each legal move has 5,177 saved Kenyon-cell values. The code subtracts the board's average over its legal moves, divides by a spread fitted on non-test boards, and keeps the 256 largest cells. The memory has one weight per (cell, output) pair for 31 output cell types. A move's output is `tanh` of the summed weights of its 256 cells; its score is that output times a fixed value vector. The model then draws a move at random with chance proportional to `exp((score − best) / T)`, `T = 1.0`. After the draw, the certificate says whether the move was a safe capture (+1), an unsafe capture or quiet move (−1), or unknown (no update). Then the fast memory moves toward that outcome. Because centring uses every legal move, the recorder keeps all candidates, not only the chosen one.

## What gets recorded

1. **Starting state.** Board id, position and move history from `positions.jsonl`, legal moves in their stored order, cache rows, certificate category and hash for every move, data and code hashes, the slow memory at each lesson start, the fit-board list and every setting.
2. **Every candidate.** The 256 chosen cells per move, each move's output vector and its score, written so the float value round-trips exactly. For the traced draws: the full slow and fast memory before and after, the centred and scaled values, and the boundary gap between cell 256 and 257.
3. **Preference apart from chance.** The top-scoring set (ties included), every selection probability, the random generator state just before the draw, the drawn move, the certificate outcome, the outcome given and whether the draw was skipped. The state is read without drawing.

## Checks and fixed tolerances

| Check | What is compared | Allowed difference | What it rules out |
| --- | --- | --- | --- |
| A. Re-execution | Recorder draws against the retest's own saved events for lessons 1 and 2 (move, row, top move, scores, probability, outcomes, skips) | None | A recorder that runs a different computation. Lesson 2 draws depend on the first rest, so this also checks the rest phase |
| B. Recording off and on | Memory, generator state and every draw at each lesson end | None | Recording that changes what it records |
| C. Reversed order | Scores computed with candidates reversed, then put back in stored order before the draw | None | Scores that depend on scoring order |
| D. Independent rebuild | A second program that reads only the raw data files and the record rebuilds centring, scaling, the 256 cells, scores, probabilities, the draw and the memory update, in 64-bit floats | Scores and probabilities within 1e-4; memory within 1e-5; cells identical; same drawn move | A replay that only copies its own answer |
| E. Generator continuity | Within one pass, the state before a draw equals the state after one draw from the previous state | None | Hidden extra random draws |

**Why these tolerances.** The original runs in 32-bit floats, which keep about 7 digits. A score sums 256 weights and passes through `tanh` and a 31-term product, so rounding stays near 1e-6. The 1e-4 limit leaves 100 times that headroom and stays far below the score gaps that decide picks in the saved events. A draw can still flip if the random number lands within rounding of a boundary between two moves. So the rebuild also measures the distance from the random number to the nearest boundary. Below 1e-4 it labels the draw "near boundary", which check A then settles exactly; that label alone is not a failure. A tie in the 256-cell cut is reported and both cell sets are accepted.

## Trying to break the recorder

| Case | Source | Expected |
| --- | --- | --- |
| Sampled move below the top score | First lesson-1 draw | Rebuilt draw matches |
| Tie | Saved events where the drawn move's score equals the top score but its index differs (32 in seed 37 over 20 lessons); if none fall in lessons 1 and 2, a synthetic tie in the checker's unit tests, labelled synthetic | Tie set recorded and rebuilt |
| Unknown outcome | 31 skipped draws in lessons 1 and 2 | No memory change, rebuilt |
| Corrupted record | Six copies, each with one change: a score, the drawn move, one cell, the generator state, one memory byte, the outcome given | Each copy fails, naming the field |

## Decision branches

- **Pass:** checks A to E pass with no unexplained difference, every break case behaves as expected, and the costs are measured. Then the recorder is used for the declared cases and the Phase A work in the [reasoning plan](../../../documentation/design/research-goals/reasoning-plan.md).
- **Fail:** any difference outside the table blocks interpretation. Find the first draw that differs, list explanations (data, order, float type, random state, code copy), run the smallest check that separates them, fix the recorder or checker as a new version, and rerun.
- **Inconclusive:** a pinned file is missing or its hash differs. Then build a fresh development fixture, label it separately, and replay that.

## Science Review (focused, 2026-12-19)

Design review of these rules before running. Track: engineering. Rows at risk: method design and rigour.

1. **Strongest rival:** the rebuild agrees only because it reads the recorder's own answers. Check: the checker is written from this page by a separate agent that does not see the recorder, does not import `stageB86.py` or `sparse_memory_chess.py`, and rebuilds the cells from `kc-cache.f32`. It reads the record only for inputs (memory at lesson start, generator state) and for the values it must match.
2. **Rest phase not rebuilt independently.** The rebuild covers teaching draws only. Lesson 2 draws use the memory after the first rest, and check A requires an exact match there, so a wrong rest would show. An independent rest rebuild stays open and is named as a limit.
3. **Tolerance could hide a flipped pick.** Covered by the boundary distance and the exact check A.
4. **One seed and two lessons.** This verifies one computation, as the plan says. Costs are measured here; repetition across declared cases comes after a pass.

No material objection remains. Approved to run under the 2026-12-19 away-mode grant; the approval is recorded in the run's `manifest.json`.
