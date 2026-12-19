# Can we replay one chess choice?

Volume 3 (*Can a Fly Play Chess?*, reasoning), chapter 4, process, and chapter 5, evidence. **Status 2026-12-19:** passed on seed 37, lessons 1 and 2, and repeated on seeds 38 and 39.

## Result

One chess choice can be recorded and rebuilt exactly. The recorder re-ran the first two lessons of the accepted retest and matched all 8,000 saved teaching draws with no difference. A separate program rebuilt every draw from the raw cell cache, wiring matrices and certificates without the run's code. All five checks passed. The first reversed-order check failed in the eighth digit. The cause was a float32 detail in the recorder, not the model; after the fix it passed exactly.

| Check | Result |
| --- | --- |
| A. Re-execution | 0 mismatches in 8,000 of 8,000 draws (move, row, top move, both scores, probability, outcomes, skips) |
| B. Recording off and on | Memory hash and generator state equal at both lesson ends. Draws are not stored with recording off, but any different draw would change the memory hash |
| C. Reversed order | v1 failed: picks, memory and generator equal on all 8,000 draws, but scores up to 2.4e-6 apart. v2 passed with no difference in any field (see below) |
| D. Independent rebuild | Pass. Largest score gap 1.96e-6, probability 3.3e-7, memory 8e-10 against the four full snapshots. Cells equal for 1,457 moves; one move had a tie at the 256-cell cut and was accepted under the rule. 70 draws landed within 1e-4 of a boundary; check A settles those exactly |
| E. Generator continuity | Pass on every consecutive pair within a pass |

| Break case | Result |
| --- | --- |
| Sampled move below the top score | 5,198 of 8,000 draws, including the first lesson-1 draw (`f2f3`); all rebuilt |
| Tie | 172 draws had two moves sharing the top score; all rebuilt. Both tied pairs (`d3e4`/`e2e4`, `d6e5`/`d7e5`) have identical 256-cell sets, though their raw cell values differ. The memory reads only which cells are in the set, so it cannot tell those moves apart at all (each pair sends a different piece to the same square) |
| Unknown outcome | 31 skipped draws; memory unchanged in each, rebuilt |
| Corrupted record | Each of the six copies (score, drawn move, cell, generator state, memory, outcome) failed, and each failure named its own check first |

**Why v1 failed check C.** The reversed pass gave the same output-cell values bit for bit. The difference came only from the last step, score = outputs times values. In float32, that product on a reversed view of the array adds in a different order than on a fresh array. Copying the reversed result into stored order before scoring reproduces run A's scores exactly; the check on saved snapshot 4001 shows the same. So scoring does not depend on candidate order. Separately, a float32 score can move by about 5e-7 with memory layout alone, which the checker's 1e-4 limit absorbs.

**Costs.** Two lessons (8,000 draws) take about 6 minutes on one CPU with full records, 5 minutes without. Each run peaks at about 806 MB, mostly the shared cell cache. A full record is 35 MB: 17 MB of compact draws per lesson and about 4 MB per full snapshot. A whole 20-lesson run would need about 350 MB as compact records, so full snapshots stay limited to selected draws.

**Repetition.** Seeds 38 and 39 (same two lessons, same 40 boards, different random draws) also matched all 8,000 of their saved draws exactly. The independent rebuild passed for both, with the largest score gap 7.0e-6 (seed 38) and 2.1e-6 (seed 39).

**Explorer.** The [move explorer](../../../.codebase/scripts/reasoning/replay_explore.py) compares two moves at a saved snapshot. At the first lesson-2 draw, the top move `c1a1` and the drawn move `c1c4` share 4 of their 256 cells. The 2.1-point score gap comes from slow memory (lesson memory is still zero there), led by output cells MBON05 and MBON09. That shows where a gap sits in the computation. It does not say which board feature caused it; that is the next stage's question.

**Limits.** The rest phase between lessons is checked only through check A, not rebuilt independently. The recorder covers the full-feedback arm only.

## Versions

| Version | Date | What changed | Result |
| --- | --- | --- | --- |
| Rules | 2026-12-19 | Wrote the replay rules, tolerances and pass, fail and inconclusive branches. | Self-approved after a focused Science Review (below). |
| Recorder v1, checker v1 | 2026-12-19 | Recorder re-runs `stageB86.py` lessons and writes every draw; checker rebuilds them from raw files. | Checks A, B, D, E and all break cases passed; C failed by 2.4e-6. |
| Recorder v2 | 2026-12-19 | Reversed scores are copied into stored order before the score product. | C passed with no difference. |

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

## Science Review of the result (focused, 2026-12-19)

Track: engineering. Rows at risk: method rigour, evidence trail.

**Strongest supported sentence:** for the first two lessons of the accepted retest, seeds 37 to 39, the recorder reproduces every saved teaching draw exactly, and code that shares nothing with the run rebuilds every draw within 7e-6.

1. **Checker edited after its first run.** The first checker run crashed because records hold only lesson boards, while scaling needs all fit boards. I changed it to read those rows from `keys.json`. That came after a crash, before any comparison, and adds data rather than loosening a test. Kept.
2. **Independence is in code, not in understanding.** The checker's author read the rules page, which explains the computation. A shared misreading of that page would pass both programs, but check A ties the recorder to the saved run. So a shared misreading would also have to match the retest's own records. Accepted.
3. **Same 40 boards in every seed.** The split fixes the lesson boards, so the repetition varies random draws and memory, not positions. Later stages use other boards.
4. **Rest phase.** Still checked only through check A. Named as a limit.

Verdict: pass, with the two limits above. The recorder can be used for the next stage.

## Science Review of the rules (focused, 2026-12-19)

Design review of these rules before running. Track: engineering. Rows at risk: method design and rigour.

1. **Strongest rival:** the rebuild agrees only because it reads the recorder's own answers. Check: the checker is written from this page by a separate agent that does not see the recorder, does not import `stageB86.py` or `sparse_memory_chess.py`, and rebuilds the cells from `kc-cache.f32`. It reads the record only for inputs (memory at lesson start, generator state) and for the values it must match.
2. **Rest phase not rebuilt independently.** The rebuild covers teaching draws only. Lesson 2 draws use the memory after the first rest, and check A requires an exact match there, so a wrong rest would show. An independent rest rebuild stays open and is named as a limit.
3. **Tolerance could hide a flipped pick.** Covered by the boundary distance and the exact check A.
4. **One seed and two lessons.** This verifies one computation, as the plan says. Costs are measured here; repetition across declared cases comes after a pass.

No material objection remains. Approved to run under the 2026-12-19 away-mode grant; the approval is recorded in the run's `manifest.json`.
