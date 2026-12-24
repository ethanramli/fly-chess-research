# Verdict for Volume 3, chapters 4 and 5

Volume 3 (*Can a Fly Play Chess?*), chapters 4 and 5. Final report for Phases A, B, C1 and C2. Status 2026-12-25: complete on development games. The locked sets were never opened.

## Result

**Did the fly combine three separately taught chess ideas on new boards? No.** It did not pass Phase A, so Phases B, C1 and C2 ran on development games only, as exploratory tests. None of the four phases meets its cutoffs, and the fly's Phase C2 score is below the 44-of-60 bar.

**Which signals drove its choices?** The choices came from distributed Kenyon-cell activity: swapping all Kenyon cells between the twins reversed every live answer in all 27 checks. Swapping one Kenyon-cell type reversed a share of answers above the 20 random groups of the same size in only some runs. In Phase C2, the type KCab-p passed that rule in all three seeds (54%, 51% and 56% reversed; random maxima 37%, 44% and 33%). No single type reversed every answer, so the choice was not carried by one type alone.

| Phase | Verdict | Main evidence |
| --- | --- | --- |
| A | Limit, not Pass | No memory change gives the fly a lead on either view; the information is lost before the memory. |
| B | Does not meet the cutoffs, exploratory | Main fly 30, 33 and 34 of 60 against 44 needed. |
| C1 | Does not meet the cutoffs, exploratory | Main fly 34, 30 and 30 of 60; its lead over the fixed sum was 7, -2 and 3. |
| C2 | Does not meet the cutoffs, exploratory | Main fly 27, 33 and 29 of 60; its lead over the fixed sum was 8, 5 and 1. |

## Phase A: why there was no passing memory

The failure begins one step after the eye. The visual projection cells tell safe and unsafe twins apart about as well as shuffled wiring does, but only 110 of the fly's 8,046 visual projection cells connect to the Kenyon cells, reaching 346 of 5,177 ([code collapse](../code-collapse/README.md)). In effective directions, the fly's Kenyon cells keep 2.1 directions on the landing view and 1.5 on Eyes v2, against 10.5 to 11.5 and 38.7 to 40.5 for shuffled wiring.

The [lesson swap](../lesson-swap/README.md) ruled out the memory's choices, scaling and output wiring. Then:

- **25 memory changes failed on the landing view** and again on Eyes v2 with seeds 37 to 41 ([Phase A fixes](../phase-a-fixes/README.md)). No biological fix reached a taught score of 0.70. The best, board centring with evening out at 0.01, averaged 0.65 and 0.673 on the two views, while the same fix averaged about 0.90 to 0.98 on the controls. The disclosed engineered nearest-match memory reached 0.70 on the landing view and 0.8085 on Eyes v2, but had no twin lead; exact lookup tied every twin. No version passes.
- **The reader ceiling ruled out a memory fix** ([reader ceiling](../reader-ceiling/README.md)). In all 16 settings the fly's Kenyon cells scored below every control wiring, and the highest 95% upper limit of its lead was -0.037. Raw eye input reached 0.798 to 0.944, so the answer is present earlier.
- **Other visual routes are closed** ([visual routes](../visual-routes/README.md)). Ring neurons, the fan-shaped body and the whole central complex never led shuffled wiring by 0.10 in any of 12 settings; the highest 95% upper limit was 0.024. Visual projection cells were level with shuffled wiring, confirming where the difference is lost.

The [stop report](../phase-a-stop/README.md) left one open lead, on Eyes v2. Version 3 tested that view and it failed. The failure repeats on five memory seeds, every fix listed in the goal and in the reports was tested, and the controls met the same cutoffs the fly missed. The verdict is Limit, not Pass.

## Phases B, C1 and C2: exploratory results

All 54 runs (three phases, three wirings, three seeds, two memories) finished on development games. The main memory is "Even out" at 0.01; the unchanged memory was also scored. Details, replay, signal swap, reader and ten-times-practice checks are in the [phase report](../phases-b-to-c2/README.md).

- **The practised task itself stayed below 0.70** in every main-fly run: 0.54 to 0.58 in B, 0.59 to 0.67 in C1, and 0.45 to 0.50 in C2 on development pairs.
- **The reader on the same practice moves** solved 50 to 51 of 60 B test pairs on the fly's Kenyon cells where the memory solved 30 to 34; in C1 it solved 30 and in C2 24. In B the activity holds the answer the memory misses. In C1 and C2 neither the practice nor the reader reaches 44.
- **Ten times the practice did not close the gap:** the main fly reached 37, 34 and 36 in B, 33, 27 and 29 in C1, and 31, 34 and 25 in C2; development accuracy stayed 0.53 to 0.69.
- **Every run fails the inputs score** because the development test sets hold 3 pairs in B, 5 in C1 and 3 in C2 whose raw eye inputs are identical. Those pairs cannot be answered by any arm. Counting all of them as correct would leave the main fly at most at 39 of 60, so no verdict changes. The pair generator needs an equal-input check before a locked set is built.
- **Replay agrees** in all 27 checks, with no wrong feedback, no changed answers and no test row in practice.

**Matching the protocol's arms and cutoffs.** Pass scores were the protocol's 44 of 60 overall, group minimums, a six-pair margin over every comparator with a positive 95% lower bound, retention, and zero repeat inputs. Phases B, C1 and C2 used the landing view, not Eyes v2, as stated in the [phase rules](../phases-b-to-c2/README.md); the protocol names Eyes v2, so this difference is a stated limit of the exploratory run. No cutoff was changed.

## Science Review

- **Supported sentence.** In the modeled fly, the failure to learn the chess capture relation is already present at the Kenyon cells, and no tested change to the view or memory repairs it or gives a lead over control wiring. On development games the fly does not combine three separately taught ideas above the protocol cutoffs, and no single Kenyon-cell type carries its answers alone.
- **Strongest rival.** A different reader or a different memory rule, especially one that reads visual projection cells directly, was not tested. The reader ceiling covers two readers; a useful readout at the visual projection cells could exist, but it would be an engineered readout, not a memory change. On the phases, the 60-pair tests have low power for small effects ([power calculation](../pass-score-power/README.md)), so a failed phase is not proof of no effect, only that no candidate reached the cutoffs.
- **What this does not show.** The 1,583 twin pairs were spent development pairs, not fresh locked games. The phase results are exploratory and are never reasoning evidence. A living fly could carry more or less through the same connections. Deep learning, or another task, may behave differently.

## Files

- [Phase A fixes](../phase-a-fixes/README.md), [reader ceiling](../reader-ceiling/README.md), [other visual routes](../visual-routes/README.md), [code collapse](../code-collapse/README.md)
- [Phases B, C1 and C2](../phases-b-to-c2/README.md), [C1 score check](../c1-score-check/README.md), [power calculation](../pass-score-power/README.md)
- [Current status](../../../documentation/current-status.md), [past decisions](../../../documentation/history.md)

## Versions

| Version | Date | Change |
| --- | --- | --- |
| 1 | 2026-12-25 | First and final report for the Volume 3 chapters 4 and 5 goal. |
