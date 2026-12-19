# Where does the recapture difference survive?

Volume 3 (*Can a Fly Play Chess?*, reasoning), chapter 4, process. **Status 2026-12-19 21:50:** done. Both views land on the branch "Lost in the cut". On pairs where a piece count cannot help, the eye and Kenyon cells still read the difference at 0.85–0.94, and the 256-cell code reads it at chance. No wider code up to 2,048 cells qualifies: after scaling, a one-square edit is about 1.6% of the difference between unrelated boards at the Kenyon cells, against 12% at the eye.

## Result

Both views land on the pre-set branch **Lost in the cut**. The recapture difference reads about as well from Kenyon cells as from the eye, then drops by 0.21–0.24 when the code is cut to 256 cells. Both readers show the drop, and its lower limits are well above 0.

The count reader ("the board with fewer opponent pieces is safe") scores 0.886, higher than every stage, so the main test alone cannot say whether the stages carry the relationship or only the count. The [equal-count check](#equal-count-check) settles this for one narrower set. On the 82 pairs whose two boards hold the same number of opponent pieces, the count reader scores 0.5. The eye and Kenyon cells still read those pairs at 0.85–0.94 in both views, which is **Beyond the count**. The sparse code reads them at 0.524, which is chance.

| View | Stage | Equal-count pairs: linear reader [95%] | Class-mean reader | Shuffled orientation |
| --- | --- | --- | --- | --- |
| Eyes v2 | Eye | 0.927 [0.866, 0.976] | 0.744 | 0.566 |
| Eyes v2 | Kenyon cells | 0.854 [0.768, 0.928] | 0.756 | 0.516 |
| Eyes v2 | Sparse code | 0.524 [0.416, 0.633] | 0.512 | 0.507 |
| Gaze | Eye | 0.902 [0.835, 0.963] | 0.890 | 0.451 |
| Gaze | Kenyon cells | 0.939 [0.882, 0.988] | 0.695 | 0.480 |
| Gaze | Sparse code | 0.524 [0.425, 0.628] | 0.512 | 0.476 |

82 pairs from 65 games. The readers were fitted once, on all training pairs.

The [code-width sweep](#code-width-sweep) found no code that qualifies under its fixed rule. Keeping more cells helps only a little, and on/off codes lose almost everything:

| View | Code | All pairs [95%] | Equal-count pairs [95%] | Pairs with identical codes |
| --- | --- | --- | --- | --- |
| Gaze | Kenyon cells, all | 0.822 [0.784, 0.859] | 0.939 [0.882, 0.988] | 0.089 |
| Gaze | Graded, 256 | 0.584 [0.538, 0.630] | 0.524 [0.425, 0.628] | |
| Gaze | Graded, 1,024 | 0.692 [0.650, 0.732] | 0.695 [0.588, 0.793] | |
| Gaze | Graded, 2,048 | 0.629 [0.586, 0.670] | 0.524 [0.421, 0.626] | |
| Gaze | On/off, 256 | 0.451 [0.405, 0.498] | 0.195 [0.114, 0.278] | 0.290 |
| Gaze | On/off, 1,024 | 0.519 [0.468, 0.569] | 0.244 [0.153, 0.338] | 0.203 |
| Eyes v2 | Kenyon cells, all | 0.857 [0.823, 0.890] | 0.854 [0.768, 0.928] | 0.000 |
| Eyes v2 | Graded, 1,024 | 0.724 [0.680, 0.768] | 0.756 [0.655, 0.849] | |
| Eyes v2 | On/off, 256 | 0.472 [0.425, 0.520] | 0.366 [0.277, 0.457] | 0.252 |

All 18 codes are in `code-width-sweep.json`.

- **Below chance is a tie effect.** When both boards get the same on/off code, the reader gives the pair a score of 0 and it counts as wrong. On/off codes are identical for 20–29% of all pairs and 44–57% of equal-count pairs. The shuffled-orientation reader also falls to 0.35–0.42 on these codes, which confirms that ties, not a reversed signal, pull the scores down. The sweep's rule did not foresee ties. It still selects nothing, because no code reaches the rule's bar even if every tie were scored 0.5.
- **The twin boards barely differ after the wiring.** Inside each kept set, the two boards share a median of 99% of cells (a median of 2–7 cells swap). Measured against the typical difference between unrelated boards, with each cell scaled by its spread over training boards, the twin edit is 11–13% at the eye and 1.4–1.8% at the Kenyon cells, about 8 times smaller. On raw activity the Kenyon figure is 0.16–0.27%, because a few cells with large swings dominate. Every Kenyon cell is active on every board, and most cells vary across boards by about 0.01% of their mean. A linear reader over all 5,177 cells can still find the small, consistent change. A code that keeps a few hundred cells mostly cannot.
- **What this means for the pilot:** the pilot counts a pair as correct only when the safe board scores strictly higher. If the memory's own codes tie as often as the on/off-256 codes here (29% in the gaze view), its best possible score is about 0.71, below the Go cutoff of 0.733. The memory scales cells over each board's own moves, which removes much of the board-level part, so its tie share may differ. The pilot scoring reports it.

Diagnostic outputs: the identical-code shares and the twin-to-unrelated distances were computed after the sweep, by direct commands on the same trace files. They are descriptive.

Data: 428 development pairs from 145 games; 339 training pairs from 113 games. Every pair had an irrelevant twin. The run is not inconclusive: both minimums are met and the shuffled-orientation reader stays near 0.5.

| View | Stage | Visible | Relevance ratio (median) | Linear reader [95%] | Class-mean reader | Shuffled orientation |
| --- | --- | --- | --- | --- | --- | --- |
| Eyes v2 | Eye | 1.000 | 0.74 | 0.869 [0.834, 0.902] | 0.815 | 0.502 |
| Eyes v2 | Kenyon cells | 1.000 | 0.58 | 0.860 [0.826, 0.892] | 0.738 | 0.522 |
| Eyes v2 | Sparse code | 1.000 | 0.73 | 0.645 [0.601, 0.688] | 0.563 | 0.502 |
| Gaze | Eye | 0.911 | 0.76 | 0.850 [0.816, 0.883] | 0.813 | 0.464 |
| Gaze | Kenyon cells | 0.911 | 0.68 | 0.822 [0.784, 0.859] | 0.745 | 0.457 |
| Gaze | Sparse code | 0.911 | 0.81 | 0.584 [0.538, 0.630] | 0.591 | 0.453 |

Count reader: 0.886 [0.863, 0.907].

Stage losses, with paired game resamples:

| View | Comparison | Linear reader drop [95%] | Class-mean drop [95%] |
| --- | --- | --- | --- |
| Eyes v2 | Eye to Kenyon cells | 0.009 [−0.026, 0.044] | 0.077 [0.040, 0.113] |
| Eyes v2 | Kenyon cells to sparse code | 0.215 [0.167, 0.265] | 0.175 [0.120, 0.230] |
| Gaze | Eye to Kenyon cells | 0.028 [0.000, 0.058] | 0.068 [0.033, 0.103] |
| Gaze | Kenyon cells to sparse code | 0.238 [0.185, 0.292] | 0.154 [0.107, 0.201] |

- **Eye to Kenyon cells:** only the class-mean reader shows a drop. The review below counts a loss only when both readers agree, so the wiring does not meet the "Lost in the wiring" rule.
- **The cut:** of the 5,177 Kenyon cells, 1,914 (Eyes v2) and 1,949 (gaze) never entered any training board's top 256. They carry nothing at the sparse stage.
- **Gaze against Eyes v2:** gaze reads no better at any stage. At the sparse code it reads worse (linear reader −0.061 [−0.120, −0.002]). In 8.9% of gaze pairs, the edited square lies outside the window, so the two boards look the same.
- **Relevance ratio:** below 1 at every stage. At the median, an irrelevant edit at the same distance moves each stage more than the relevant edit does. The stages respond to change in general more than to this relationship.
- **Predictions:** "gaze reads better than Eyes v2" was wrong. "Kenyon cells read no better than the eye" and "the sparse code reads worst" were right.

What this means for the next steps:

- **The trained memory reads the sparse code.** A linear reader that sees all training pairs gets 0.58–0.65 at that stage, so a pilot pass (0.733) through this code is unlikely unless the memory's own per-board scaling keeps more than the approximation here.
- **The cut is the first stage that loses the difference, but widening it is not enough.** No width up to 2,048 qualifies. The deeper cause is upstream: the wiring shrinks a one-square edit to a tiny, consistent change on top of a large board-wide response. Following the sweep's rule, the diagnosis returns to scaling, starting with the memory's own per-board centring (measured by the pilot scoring).
- **What the result cannot say:** it cannot say the fly uses or ignores the difference. That needs the intervention stage.

Outputs: `runs/relationship-trace-2026-12-19/readout.json`, `readout.out`, `equal-count.json`, `equal-count.out`, `code-width-sweep.json` and `code-width-sweep.out` (untracked). The equal-count job's manifest entry was written at the end of the run because the start entry failed; its rules were on this page before the run.

## Versions

| Version | Date | Change | Approval |
| --- | --- | --- | --- |
| Rules | 2026-12-19 | Stages, measures, controls, cutoffs and branches below. | Self-approved by Claude (researcher away) after a focused Science Review (below). |
| Legal boards | 2026-12-19 | Pairs rebuilt after a generator fix: an edit may no longer leave the side not to move in check. Development pairs capped at 3 per game, like training pairs, so more games are covered. Fixed before any stage was measured. | Self-approved by Claude. |
| Equal-count check | 2026-12-19 21:00 | Follow-up written after the main result and before its numbers were computed: the same readers scored only on pairs whose two boards hold the same number of opponent pieces. Rules under [Equal-count check](#equal-count-check). | Self-approved by Claude after a focused Science Review. |
| Code-width sweep | 2026-12-19 21:05 | Follow-up to choose the next memory version's code, written before computing. Rules under [Code-width sweep](#code-width-sweep). | Self-approved by Claude after a focused Science Review. |
| More games | 2026-12-19 18:05 | The first runs were on course for about 50 development games, below the 60 the rules need, so a second development run continues from the next game and training adds games 1501–1600. No pair had been measured. | Self-approved by Claude. |

## Question

The [first replay](../first-replay/README.md) showed that one choice can be rebuilt exactly. The next question in the [reasoning plan](../../../documentation/design/research-goals/reasoning-plan.md) asks where a chess relationship survives on its way from the board to a score. Here the relationship is the Phase A idea: after this capture, can the opponent capture back?

A twin pair holds two boards that differ in one square. On one board the capture is safe; on the other the opponent can capture back. The move is the same. If a stage of the fly's input path still separates the two boards in a way that holds across games, the difference survived to that stage.

## Data

- **Test pairs:** twin pairs from the 300 development games (`games-development-1-300`, task capture, recapture edits, at most 3 per game, from two consecutive generator runs: two hours, then 90 minutes starting after the first run's last game), built by `generate-twin-pairs.mjs`. The unit is the game.
- **Legal boards only:** the first pair runs placed edits that left the side not to move in check, on 22 of 160 development and 30 of 103 training safe boards (14–29%). Such a board cannot occur in a game. `applyEdit` now rejects them, and the pairs were rebuilt; the discarded files stay in the run folder.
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

## Equal-count check

**Why:** the count reader beat every stage, so the main result cannot say whether the stages carry the relationship or only "an enemy piece appeared". On pairs where both boards hold the same number of opponent pieces, the count reader scores exactly 0.5 and gives no help.

**Pairs:** the development pairs whose opponent non-king piece counts are equal: 82 of 428. In these pairs the edit swaps one opponent piece for another or adds a piece of the mover's own. This is a narrower set than the main test and is reported as such.

**Readers:** the readers already fitted on all 339 training pairs, unchanged. No refit and no new penalty choice. Game-level bootstrap, 10,000 resamples, seed 20261219.

**Reading, per view:**

- **Beyond the count:** the linear reader's lower limit is above 0.50 at the eye and at the Kenyon cells.
- **Count not ruled out:** either lower limit is at or below 0.50.
- **Inconclusive:** fewer than 30 games in the subset.

The sparse-code stage is reported but does not enter the reading. The check is descriptive. It does not change the main branch.

**Focused Science Review:**

- **Subset chosen after the result:** the subset is defined by a fixed board property (equal opponent piece counts) and was chosen before any of its numbers were computed. The rule matches the count reader's own definition. It is labelled as a follow-up.
- **Different edits:** piece swaps and own blockers are harder and rarer than additions. A low score could reflect harder pairs, so "count not ruled out" is the only conclusion a low score allows.
- **Power:** about 80 pairs give a bootstrap half-width near 0.10, which is enough to tell 0.75 from 0.5.

Verdict: ready to run.

## Code-width sweep

**Why:** the cut is the first stage that loses the difference, and the memory reads an even coarser code: only which 256 cells are on. Before building a new memory version, this sweep asks which code keeps the difference. It is a design aid and makes no claim about learning.

**Codes**, from the same traces and the same training-board scaling as the sparse stage: each board's top k cells for k = 256, 512, 1024 and 2048. Each width comes in two forms. **Graded** keeps the scaled activity of the kept cells. **On/off** sets the kept cells to 1. The rest are 0 in both forms.

**Readers and pairs:** the same linear and class-mean readers, fitted on the 339 training pairs per code. They are scored on all 428 development pairs and on the 82 equal-count pairs, with the game bootstrap as above.

**Choice rule, fixed before computing:** the next memory version takes the smallest k whose on/off code, in the gaze view, reads the equal-count pairs with a lower limit above 0.60 and all pairs within 0.05 of the Kenyon-cell reader. If no on/off width qualifies but a graded one does, the next version uses graded activity. If neither qualifies, the cut is not the only loss, and the diagnosis returns to the scaling.

**Focused Science Review:**

- **Selection:** eight codes are compared on development pairs, so the winner's score is optimistic. The sweep only picks a design. Any claim comes from the later Phase A run with matched controls on separate pairs.
- **Reader, not memory:** a linear reader that sees all training pairs is an upper bound on what a memory with one store per lesson can do with the same code.
- **Overlap cost:** wider codes overlap more across boards, which lowered capacity in Volume 2. The sweep reports the median share of kept cells shared by a pair's two boards, so the cost is visible next to the gain.

Verdict: ready to run.

## Science Review (focused, of the result)

- **Branch read correctly:** the rule needs a drop of 0.05 or more with a paired lower limit above 0. Kenyon cells to sparse code meets it in both views and under both readers. Eye to Kenyon cells meets it only under the class-mean reader, so it does not count.
- **Shortcut:** the count reader beats every stage on the full set. The equal-count check rules the count out for piece swaps and own blockers, but not for additions and removals, which are most pairs. Supported sentence: "before the cut, a linear reader separates safe from unsafe twins at 0.82–0.87, and at 0.85–0.94 on pairs a count cannot separate; after the cut, 0.58–0.65 and chance." The check does not say which board feature the reader uses on those pairs.
- **What the loss is:** the sparse stage keeps the scaled activity of each board's top 256 cells and sets the rest to 0, so the drop comes from keeping few cells. The memory itself goes further and uses only which 256 cells are on, and it scales cells over each board's own moves. The pilot scores the memory on its own codes, which tests whether the real code loses the difference too.
- **Leakage:** shuffled-orientation readers sit at 0.45–0.52, so the reader is not finding the answer through pair construction.
- **Generalisation:** development games only, one generator, recapture edits only. No locked set was used.

Verdict: the result stands as stated, with the count caveat in the first paragraph.

[Reports](../README.md)
