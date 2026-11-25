# How CesP99’s chess program searches

FlyChess reuses the published placement of light receptors on the board. This choice supplies the geometry for the eye input. CesP99’s program also uses trained weights to score and search moves. The scores and trained input weights fall outside FlyChess’s learning rules. [Retina evidence and retained source files](../cesp99-retina-2026-10-28/README.md)

## How one board gives many move scores

The model reads 20 layers of 64 squares, or 1280 values. The side to move sees its own and the other side’s pieces in layers 0–5 and 6–11. Layers 12–15 encode castling. Layer 16 gives the en-passant square, 17 is all ones, 18 is the halfmove clock divided by 100, and 19 marks repetition. The board mirrors for Black. The model sends these layers through trained projections at every step. One pass gives an estimated board value and ranks 4168 possible from-to moves. A legal-move filter leaves only choices the player can make.

| Mode | How it chooses a move |
| --- | --- |
| Larva | Samples a legal move using the model’s scores. |
| Fly | Evaluates the positions after the top 3 moves and chooses the one with the lowest value for the opponent. |
| Superfly | Usually tries 200 search simulations in Python. The browser module defaults to 200 and lets its caller choose a budget. |

At each position the search adds all legal moves to its tree. A priority score balances learned scores, remembered outcomes and how often a move has been explored. Terminal outcomes come from chess rules. Visit counts select the move. Python batches leaves from active games and may reuse the tree. The browser loops over a batch and reuses typed arrays. Batching and tie differences can change which branches get visited. The search can still miss a reply.

FlyChess’s mapped puzzle assessment runs once per candidate. The comparison suggests a future way to test whether one pass could support many move choices with fixed wiring and a locally learned memory. The review measured neither its speed nor its effect on learning.

## What the eye input reuses

The original dense route used 2,048 of 14,663 sensory or related neurons, including smell and touch cells. Its learned projection was 2048 × 1280. Version 3’s retina route places 5,543 photoreceptors on grid columns (785 left, 796 right) and bins them across chess squares. R7 and R8 use their columns directly. R1–6 use the strongest lamina partner among L1, L2 and L3. The left eye covers files a–d, the right eye files e–h. The default binning gives 67–107 cells per square.

Each receptor received the 20 layers of its assigned square through trained weights and a bias. Version 3 used 16 steps, gates for neuromodulation and data-fitted gains. The later eye input adopts the receptor placement. Whether a fixed image will reach the model’s learning cells with useful strength remains open. The code is MIT and FlyWire-derived data are CC BY-NC 4.0.

## Source

The researcher recalled “cesp6”. The 2026-10-07 inspection suggests that CesP99’s repository is the project discussed. The 2026-10-28 input review read the retina, configuration and encoder without executing the model. The README reports about 58M positions for 2014. The model card reports 229M human and 30M engine-evaluated positions. The retina account describes about 100M imitation positions before self-play. These figures count positions, and the review did not verify the claim of 52M games. [Pinned source](https://github.com/cesp99/fly-chess/tree/3c83567dfb6fa71cecc1556c75f17c8bb38fd5cf) · [Model card](https://huggingface.co/cesp99/fly-chess) · [Original inspection](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/literature/cesp99-calculation-2026-10-07/README.md)
