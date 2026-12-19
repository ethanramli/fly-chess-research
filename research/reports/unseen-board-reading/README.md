# Can a reader pick safe captures on boards from games it never saw?

Volume 3 (*Can a Fly Play Chess?*, reasoning), chapters 4 and 5. Exploratory probes on 2026-12-17, run without learning in the fly model. No experiment rule was fixed before these probes, so they guide the design and are not evidence for a claim.

## Result

A simple trained reader picked a safe capture on about 70% of boards from unseen games, whatever it read: the fly's Kenyon cells, the simulated eyes, or a plain list of pieces on squares. Picking at random gave 43%. The fly's wiring neither added nor removed anything the reader could use.

The view of the board mattered far more than the wiring. When the board was shifted so the landing square of the move always sat in the same place, like a fly turning to look at one spot, the plain piece list reached 92% and the eyes reached 82%. The Kenyon cells reached 74%, 4 points above their fixed view. The memory's sparse code (the 25 most active cells per move) kept only 60%.

In this data "safe" means exactly one thing: after the capture, no opponent piece can legally capture on the landing square. All 1,052 safe captures had an unattacked landing square, and all 1,530 unsafe captures had an attacked one. So this probe tests one concept, not a combination of concepts.

## Versions

| Version | Date | What changed | Result |
| --- | --- | --- | --- |
| Fixed view | 2026-12-17 | Readers on Kenyon cells, eyes and a piece list, board seen from the mover's side as the model sees it. | About 0.70 for every input; random 0.43. |
| Concept split | 2026-12-17 | Checked what makes a capture safe and read the parts separately. | Safe equals "landing square not attacked" on all 2,582 captures. Reading parts separately did worse. |
| Landing-square view | 2026-12-17 | Re-centred the board on the landing square. | Piece list 0.92 to 0.94; eyes 0.82; Kenyon cells 0.74; sparse memory code 0.60. |

## What was tested

The boards are the 760 certified boards from training games 1,201 to 1,600 that the finished memory used ([memory report](../sparse-consolidating-memory/README.md)). They come from 398 games. Each board has at least one safe and one unsafe capture, 2,582 captures in all. A certificate from a chess engine says whether each capture is safe.

Each reader is a linear scorer (logistic regression with an L2 penalty). It learned from boards of 90% of the games and was tested on boards of the other 10%, so no game appears in both. The games were split into 10 parts with a fixed shuffle (seed 2026), and every part was tested once. On each test board, the reader picked its highest-scoring capture. The score is the share of the 760 boards where that pick was safe. Brackets give a 95% range from resampling boards 2,000 times (seed 7). The penalty strength (0.001 or 0.1) was chosen inside the training games only.

The inputs:

- **Kenyon cells:** the activity of the brain's 5,177 Kenyon cells after one pass of the eye input through the full wiring (8 steps, seed 47), from the saved board cache. Centred means the board's average over its captures was subtracted.
- **Eyes:** the photoreceptor input itself (Eyes v2), before the wiring.
- **Piece list:** which of 12 piece kinds sits on each of 64 squares after the move, as the mover sees the board.
- **Landing-square view:** the same pieces, but with squares counted from the landing square, so the landing square always has the same position. The eye and Kenyon-cell versions show an 8 by 8 window with the landing square on the fourth file and rank of the window.

## Results

The fixed view, as the model sees the board today:

| Reader input | Safe picks | Range |
| --- | --- | --- |
| Random pick | 0.432 | 0.421 to 0.443 |
| Material only (piece values of mover and captured piece) | 0.609 | 0.575 to 0.643 |
| Kenyon cells, centred | 0.704 | 0.671 to 0.734 |
| Eyes, centred | 0.701 | 0.671 to 0.733 |
| Piece list | 0.701 | 0.670 to 0.732 |

Kenyon cells minus eyes: +0.003 (−0.021 to +0.028). The wiring passes on what the eyes show and adds nothing a linear reader can use.

The landing-square view:

| Reader input | Safe picks | Range | Change from fixed view |
| --- | --- | --- | --- |
| Piece list, whole board | 0.855 | 0.830 to 0.880 | +0.154 (+0.121 to +0.188) |
| Piece list, 5 by 5 squares around landing square | 0.945 | 0.928 to 0.961 | +0.243 (+0.212 to +0.276) |
| Piece list, 8 by 8 window | 0.924 | 0.905 to 0.942 | |
| Eyes, 8 by 8 window | 0.817 | 0.790 to 0.843 | +0.116 over eyes |
| Kenyon cells, 8 by 8 window | 0.743 | 0.713 to 0.775 | +0.040 (+0.007 to +0.074) |
| Kenyon cells, 8 by 8 window, top 25 cells as on or off | 0.601 | 0.567 to 0.636 | |
| Hand-built attack lines (pieces along the 8 lines and 8 knight jumps from the landing square) | 0.943 | 0.926 to 0.959 | |

The hand-built attack lines are an upper reference: they encode the concept directly and the fly model does not have them.

Between the 8 by 8 piece list and the Kenyon cells, the signal drops in two places. The eyes lose 0.107 (0.079 to 0.136) and the wiring loses another 0.074 (0.045 to 0.101).

Reading the concept in parts did not help. "Landing square attacked" was read with an area under the curve of 0.82 from Kenyon cells, and "captured piece worth at least the capturing piece" with 0.74. Combining the two read-outs picked safe on 0.671 of boards, 0.033 below reading "safe" directly (−0.058 to −0.008).

## Why the wiring keeps little

The simulated wiring gives every neuron a small constant push and a smooth response, so all 5,177 Kenyon cells are active on every board and none is silent. On 10 sampled boards the board changed their activity by only 2% to 5% of its resting level. Showing two boards at once gave close to the sum of the two separate responses: the error was 1% to 21% of the response, with a median of 3%. Doubling one board's input did not double the response (error 3% to 47%), so the response saturates as the input grows. In this state each Kenyon cell mainly adds up its inputs. It does not respond only when two inputs arrive together, which a reader needs to tell "a bishop on this line with nothing in between" from "a bishop on this line behind a pawn". Real Kenyon cells fire sparsely and need several inputs at once to fire, so the model's cells behave unlike the real ones here. [Check script](probes/linearity.mjs) · [Output](probes/linearity.log)

More training games help the inputs that already carry the signal. With a quarter, half and all of the training games, the 8 by 8 piece list scored 0.820, 0.884 and 0.924. The eyes scored 0.738, 0.762 and 0.817, and the landing-square Kenyon cells 0.690, 0.700 and 0.743. The Kenyon-cell reader also fits its own training boards poorly (0.779), so it is limited by what the code holds, not by overfitting. [Output](probes/curve_probe.log)

Making the code sparse after the fact did not recover the signal. Keeping only each board's top 5% or 10% of Kenyon cells (scaled by each cell's spread) scored 0.626 to 0.661, 0.08 to 0.12 below the full code, and these readers fit every training board. A random sparse expansion of the eyes (each of 5,177 units sums 7 photoreceptors, then the same top 5% or 10%) scored 0.745 and 0.758, no better than the Kenyon cells and below the eyes read directly (0.817). With about 2,300 training captures a sparse code gives a linear reader too many ways to fit noise. [Output](probes/sparse_probe.log)

## What this means

The current input makes every reader learn "attacked" separately for each square. A capture on a square the reader rarely saw attacked in training gives it little to go on. Fixing the view on the landing square makes the same idea look the same on every square, so it carries to new games.

The fly's wiring keeps part of that gain, and the memory's sparse code keeps less. Making the Kenyon cells sparse after the fact did not help (next section), so the loss is not fixed by a simple threshold. A memory that stores the sparse code cannot reach the landing-square result on new boards unless the code keeps more of the signal.

Real flies do turn to fixate an object. A landing-square view would still be an engineered aid, and the researcher allowed such aids on 2026-11-01 if they are declared and tested with component controls.

## Limits

- No rule was fixed before these probes. Readers, views and penalty choices were picked while looking at the results. The numbers guide design only.
- The reader is an outside linear scorer, trained with labels. It shows what information is present, not what the fly model would choose.
- All boards come from one pool. Training games 1,201 to 1,600 were also used to build and teach the memory.
- Only captures were scored. Quiet moves were not.
- One concept is tested. The reasoning claim needs several concepts combined on unfamiliar problems.

## Next step

Write the Phase A rules of the [transfer and combination protocol](../../../documentation/design/research-goals/transfer-and-combination-protocol-2026-11-03.md) with the landing-square view as a declared aid, a fixed-view control and a no-wiring control, on a fresh pool of games. The researcher must approve that design before any run counts.

## What the window hides

Added 2026-12-19. The 8 by 8 window can leave out the piece that captures back. Of the 1,530 unsafe captures, 21 (1.4%) have every such piece outside the window and 38 (2.5%) have at least one outside. So no reader on this window can call those 21 captures unsafe from the board alone. A 15 by 15 window centred on the landing square hides nothing, but the eye has only 64 square seats, so Phase A uses the 8 by 8 window and reports this blind spot as a ceiling. ([check](probes/crop_check.mjs))

## Files

The [probes folder](probes/) holds the scripts and their printed output (`.log`). The scripts read the board cache in `runs/restart-data-2026-12-09/boards-train-1201-1600/` and intermediate files (`eyes.json`, `concepts.json`, `gaze_eyes.json`, `gaze_kc.f32`) that exist only on the laptop; the `dump_*.mjs` and `gaze_kc.mjs` scripts rebuild them.

[Experiment reports](../README.md)
