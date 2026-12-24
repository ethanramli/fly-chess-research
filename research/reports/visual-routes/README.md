# Other visual routes

Volume 3, chapters 4 and 5. Phase A, step 4. Status 2026-12-24: rules written, run queued.

## Result

Not run yet.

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
