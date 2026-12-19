# Where does the recapture difference survive?

Volume 3 (*Can a Fly Play Chess?*, reasoning), chapter 4, process. **Status 2026-12-19 17:10:** rules self-approved. The first pair runs were stopped because 14–29% of their boards were illegal; the fixed generator is rebuilding the pairs.

## Result

Not run yet.

## Versions

| Version | Date | Change | Approval |
| --- | --- | --- | --- |
| Rules | 2026-12-19 | Stages, measures, controls, cutoffs and branches below. | Self-approved by Claude (researcher away) after a focused Science Review (below). |
| Legal boards | 2026-12-19 | Pairs rebuilt after a generator fix: an edit may no longer leave the side not to move in check. Development pairs capped at 3 per game, like training pairs, so more games are covered. Fixed before any stage was measured. | Self-approved by Claude. |
| More games | 2026-12-19 18:05 | The first runs were on course for about 50 development games, below the 60 the rules need, so a second development run continues from the next game and training adds games 1501–1600. No pair had been measured. | Self-approved by Claude. |

## Question

The [first replay](../first-replay/README.md) showed that one choice can be rebuilt exactly. The next question in the [reasoning plan](../../../documentation/design/research-goals/reasoning-plan.md) asks where a chess relationship survives on its way from the board to a score. Here the relationship is the Phase A idea: after this capture, can the opponent capture back?

A twin pair holds two boards that differ in one square. On one board the capture is safe; on the other the opponent can capture back. The move is the same. If a stage of the fly's input path still separates the two boards in a way that holds across games, the difference survived to that stage.

## Data

- **Test pairs:** twin pairs from the 300 development games (`games-development-1-300`, task capture, recapture edits, at most 3 per game, from two consecutive generator runs: two hours, then 90 minutes starting after the first run's last game), built by `generate-twin-pairs.mjs`. The unit is the game.
- **Legal boards only:** the first pair runs placed edits that left the side not to move in check, on 22 of 160 development and 30 of 103 training safe boards. Such a board cannot occur in a game. `applyEdit` now rejects them, and the pairs were rebuilt; the discarded files stay in the run folder.
- **Training pairs:** twin pairs from 300 training games (`games-train-1201-1500`, at most 3 per game). Readers are fitted on these only.
- **Irrelevant twin:** for each test pair, a one-square edit of the safe board that leaves the move legal and the recapture certificate unchanged (same attackers, pins and values). Its square sits at the same distance from the landing square as the relevant edit when one exists.
- No locked set is built, opened or read.

## Stages

Each board passes through two views and three stages, all with the fixed simulation used for the chess boards (`steps: 8`, `seed: 47`).

| Stage | What it is |
| --- | --- |
| Eye | Photoreceptor input, Eyes v2 (whole board) or the gaze view (8 by 8 window, landing square at seat 3,3) |
| Kenyon cells | Activity of the 5,177 Kenyon cells after the simulated pass |
| Sparse code | The 256 Kenyon cells with the highest activity, after each cell is scaled by its mean and spread over the training boards |

## Measures

1. **Visible:** share of test pairs whose two boards differ at this stage at all.
2. **Relevance ratio:** per pair, the distance between the safe and unsafe boards divided by the distance between the safe board and its irrelevant twin. The median is reported.
3. **Readout (main measure):** a linear reader on the difference between the two boards of a pair, fitted on training pairs and tested on development pairs. A test pair counts as correct when the reader puts the safe board on the safe side. Features are scaled with training statistics. The penalty is chosen from 1e-4, 1e-3, 1e-2, 1e-1 and 1 by 5-fold cross-validation grouped by training game. The same procedure runs at every stage.
4. **Robustness reader:** nearest class mean on the same difference vectors, which has no fitting choices.

Uncertainty: game-level bootstrap, 10,000 resamples, seed 20261219. Stage-to-stage differences use paired resamples of the same games.

## Controls

| Control | Purpose |
| --- | --- |
| Count reader: the board with fewer opponent pieces is safe | Shows how much a reader can get from "an enemy piece appeared" without reading lines. Stage results are compared with it |
| Shuffled-orientation training | Reader fitted with random safe/unsafe orientation, 20 times at the main penalty. A single flip can line up with the signal by chance, so the control uses the mean accuracy over the 20 flips. A mean above 0.60 means leakage and makes the run inconclusive. Changed 2026-12-19 before any real data, after a fixture showed 0.87 from one flip |
| Irrelevant twin | Separates "this stage changes when anything changes" from "this stage changes with the relationship" |

## Branches (fixed before the run)

For each view:

- **Never visible:** the eye readout's 95% lower limit is at or below 0.50.
- **Lost in the wiring:** the eye readout's lower limit is above 0.50, and the Kenyon readout is lower than the eye readout by 0.05 or more with the paired lower limit above 0.
- **Lost in the cut:** the same comparison between Kenyon cells and the sparse code.
- **Survives:** no stage loss meets the rule above.
- **Inconclusive:** fewer than 60 development games with a pair, fewer than 200 training pairs, or the shuffled-orientation reader above 0.60 on average over its 20 flips.

Predictions from the [unseen-board probes](../unseen-board-reading/README.md), written before the run: the gaze view reads better than Eyes v2; Kenyon cells read no better than the eye; the sparse code reads worst.

## Science Review (focused, before the run)

- **Claim at risk:** "the fly's wiring loses the recapture relationship." A stage loss could come from the reader, not the stage, because the stages have different sizes. The same fitting procedure with a cross-validated penalty, plus the fitting-free class-mean reader, covers this. A loss counts only if both readers show it in the same direction.
- **Shortcut:** an edit often adds or removes an enemy piece, so "fewer enemy pieces means safe" may score well without reading lines. The count reader measures this. If it matches the best stage, the result says the stages carry that count, not the relationship.
- **Repeated games:** several pairs come from one game; the bootstrap resamples games.
- **Approximate sparse code:** the trained memory scales cells over all moves of a board; here each move is scaled over training boards. This is stated as an approximation; the sparse-code stage is descriptive.
- **Strongest sentence this design can support:** "On development twin pairs, the recapture difference is linearly readable at stage X and not after stage Y, under view V." It cannot say the fly uses the difference; that needs the intervention stage.

Verdict: ready to run.

[Reports](../README.md)
