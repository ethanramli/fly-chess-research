# Other visual routes

Volume 3, chapters 4 and 5. Phase A, step 4. Status 2026-12-25: done. Verdict: Closed.

## Result

**Closed. No tested learning site outside the mushroom body gives the fly a lead over shuffled wiring.** In all 12 settings (ring neurons, fan-shaped body and whole central complex, two views, two readers) the fly did not lead all three shuffled wirings by 0.10. Its highest 95% upper limit over any shuffled wiring was 0.024, and over most of the settings the fly was behind. The noise check kept the same result.

| Cells | View | Reader | Fly accuracy | Shuffled accuracy range | Highest 95% upper limit of fly lead |
| --- | --- | --- | --- | --- | --- |
| Ring | Landing | Linear | 0.827 | 0.829 to 0.842 | 0.018 |
| Ring | Landing | Nonlinear | 0.828 | 0.867 to 0.869 | -0.022 |
| Ring | Eyes v2 | Linear | 0.846 | 0.853 to 0.877 | 0.024 |
| Ring | Eyes v2 | Nonlinear | 0.855 | 0.924 to 0.930 | -0.043 |
| Fan-shaped | Landing | Linear | 0.764 | 0.848 to 0.867 | -0.062 |
| Fan-shaped | Landing | Nonlinear | 0.819 | 0.878 to 0.885 | -0.040 |
| Fan-shaped | Eyes v2 | Linear | 0.779 | 0.877 to 0.899 | -0.066 |
| Fan-shaped | Eyes v2 | Nonlinear | 0.829 | 0.929 to 0.946 | -0.075 |
| Central complex | Landing | Linear | 0.828 | 0.893 to 0.894 | -0.049 |
| Central complex | Landing | Nonlinear | 0.843 | 0.888 to 0.890 | -0.030 |
| Central complex | Eyes v2 | Linear | 0.810 | 0.956 to 0.963 | -0.117 |
| Central complex | Eyes v2 | Nonlinear | 0.905 | 0.941 to 0.966 | -0.016 |

The visual projection cells were read for reference only and cannot win. They scored 0.894 to 0.969 and stayed level with the shuffled wirings (lead -0.004 to +0.025), so the difference is already lost between the eye and these cells. This confirms the second prediction in the [code collapse](../code-collapse/README.md) report.

## Science Review

- **Supported sentence.** On the 1,583 spent twin pairs, no linear or Gaussian-kernel reader on ring neurons, the fan-shaped body or the whole central complex gives the fly's wiring a 0.10 lead over shuffled wiring in either view, with or without 1% noise.
- **Strongest rival.** Only two kinds of reader were tested. A different readout could do better, though the pattern matches the visual projection cells and the central complex losing the difference.
- **What this cannot show.** A reader that finds the answer would still not be a fly that learned it. No memory rule was trained at these sites; this check only measures whether the activity holds the answer. No locked pair was used.

## Question

The mushroom body is not the only place where a fly learns about what it sees. Does another learning site in this wiring map tell a safe capture from its unsafe twin better than the same site does in shuffled wiring?

## Why these cells

| Cells | Count | Evidence that flies learn there |
| --- | --- | --- |
| Ring neurons of the ellipsoid body | 278 | Restoring one learning enzyme in some ring neurons brings back [visual pattern memory](https://learnmem.cshlp.org/content/16/5/289). Their links to compass cells are [reported to change with experience](https://elifesciences.org/articles/66039). |
| Large-field cells of the fan-shaped body | 421 | Restoring the same enzyme there also brings back [pattern memory](https://learnmem.cshlp.org/content/16/5/289). |
| Whole central complex | About 2,840 | Holds both groups above. |
| Visual projection cells | About 8,050 | None used here. They carry the eye's output to the central brain, so they show what is lost on the way. They cannot win. |

These sources were read as abstracts and search excerpts, not as full papers.

## Rules (written before the run)

**Boards, folds, training labels and bootstrap.** The same as the [reader ceiling](../reader-ceiling/README.md): 1,583 spent pairs from 340 games. The labels never reach the move policy.

**Inputs.** The activity of each cell group for the capture, saved in the same brain pass as the Kenyon cells. Wirings are the fly and shuffled graph seeds 1, 2 and 3, in both views.

**Readers.** The linear and nonlinear readers, trained on all of the training games. That makes 12 settings for the three groups that can win. Each is read clean and with noise of 1% of each cell's spread.

| Verdict | Condition | Next step |
| --- | --- | --- |
| Candidate | In one setting the fly leads all three shuffled wirings by at least 0.10, each with a 95% lower limit above 0, clean and with noise. | Build the eyes-straight control for that group, and require the same lead over it. Then repeat that one setting on the fresh pairs. |
| Closed | In all 12 settings, the 95% upper limit of the lead over at least one shuffled wiring is below 0.10. | No tested site gives the fly its lead. |
| Inconclusive | Anything else. | Repeat the settings that are still open on the fresh pairs, once. |

**When it counts.** This decides Phase A only if the reader ceiling says no lead is possible at the Kenyon cells, or if no memory change passes. It runs either way, because its data come free with the ceiling.

**What this cannot show.** A reader that finds the answer is not a fly that learned it. A candidate still needs a memory rule at that site, trained on verified outcomes alone. The known rule for ring neurons links a visual cue to a heading, and [dopamine released during turns](https://www.nature.com/articles/s41586-022-05485-4) speeds it up. That is not learning from a good or bad outcome, so an outcome rule there would be an assumption of the model.

## How to run it

[`build_control_cache.mjs`](../../../.codebase/scripts/reasoning/build_control_cache.mjs) with `--routes` saves the cells. [`read_visual_routes.py`](../../../.codebase/scripts/reasoning/read_visual_routes.py) picks the cells, reads them and applies the verdict rule. Activity is saved in `runs/reader-ceiling-2026-12-24/caches` on the laptop.

## Versions

| Version | Date | Change |
| --- | --- | --- |
| 1 | 2026-12-25 | First and only run. |
