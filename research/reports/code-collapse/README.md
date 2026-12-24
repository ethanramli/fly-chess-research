# Where does the fly lose the difference between a safe and an unsafe board?

Volume 3 (*Can a Fly Play Chess?*, reasoning), chapters 4 and 5. Phase A, step 1. Status 2026-12-24: done. Exploratory.

## Result

**The loss begins one step after the fly's visual cells.** The visual projection cells, which carry the eye's output to the central brain, tell twin boards apart in as many ways as shuffled wiring does. The Kenyon cells, where the memory sits, do not.

The table counts effective directions: how many independent ways a cell group's activity differs between a safe board and its unsafe twin. The shuffled column gives the range over three shuffled wirings.

| Cells, in order from the eye | View | Fly | Eyes straight to Kenyon cells | Shuffled |
| --- | --- | --- | --- | --- |
| Eye input | Landing | 16.4 | 16.4 | 16.4 |
| Visual projection cells | Landing | 13.4 | 13.5 | 11.5 to 12.2 |
| Central complex | Landing | 7.7 | 3.9 | 11.0 to 13.6 |
| All Kenyon cells | Landing | **2.1** | 12.5 | 10.5 to 11.5 |
| Eye input | Eyes v2 | 39.6 | 39.6 | 39.6 |
| Visual projection cells | Eyes v2 | 44.4 | 44.4 | 38.4 to 41.4 |
| Central complex | Eyes v2 | **2.7** | 3.4 | 38.7 to 42.7 |
| All Kenyon cells | Eyes v2 | **1.5** | 31.5 | 38.7 to 40.5 |

**The wiring map shows why.** Only 110 of the fly's 8,046 visual projection cells connect to any Kenyon cell, and they reach 346 of the 5,177.

| Kenyon cells | Count | Input from visual projection cells | Input from smell cells | Input from the two APL cells | Effective directions, landing / Eyes v2 |
| --- | --- | --- | --- | --- | --- |
| Visual types | 423 | 36% | 4% | 23% | 8.5 / 6.2 |
| All other types | 4,754 | 0.2% | 73% | 21% | 1.4 / 1.4 |

Input is counted in synapses. A chess board gives the fly no smell, so the other 4,754 cells get almost no direct news of it. Between them, the two APL cells make 4,752 connections to these cells, so nearly every one gets the same inhibitory signal. That is the likely source of their single shared direction. It was not tested by silencing APL.

Published anatomy agrees. A [study of the same connectome](https://pmc.ncbi.nlm.nih.gov/articles/PMC11228034/) finds that about 8% of Kenyon cells are mainly visual, that each takes 1 to 7 inputs, and that the main visual inputs see large areas of the eye. It counts the same 423 cells of these two types. It was read as search excerpts, not in full.

## What this means for Phase A

- **A better memory cannot fix this.** The difference between twins is mostly gone before it reaches the memory. That fits the [25 memory changes](../phase-a-fixes/README.md) that failed.
- **A lead over shuffled wiring looks out of reach at the Kenyon cells.** Shuffling spreads the board over all 5,177 cells. The fly gives it to 423.
- **Reading earlier would give a tie, not a lead.** At the visual projection cells the fly and the shuffled wirings are level.

Two predictions, written on 2026-12-24 at 13:08, before either result existed:

1. The [reader ceiling](../reader-ceiling/README.md) on Eyes v2 will put the fly behind the eyes-straight wiring and all three shuffled wirings.
2. The [other visual routes](../visual-routes/README.md) will read Closed. The central complex holds both of the learning sites tested there, and the fly's directions are fewer there too.

If either fails, effective directions are a poor guide to what a reader can use, and this page's meaning for Phase A must be withdrawn.

Both predictions held. The [reader ceiling](../reader-ceiling/README.md) found No lead is possible, with the fly behind every control in all 16 settings, and [other visual routes](../visual-routes/README.md) returned Closed, with the highest 95% upper limit of the fly's lead at 0.024.

## Method

The boards are the 1,583 twin pairs of the reader ceiling, with the activity saved there. For each cell group, the script subtracts the unsafe board from the safe one and divides each cell by its spread over all boards, as the memory and the readers do. Effective directions are the squared sum of the eigenvalues divided by the sum of their squares. No answer is fitted, and no verdict uses this.

The reading was written before the run: the loss begins at the first group where the fly has less than half the shuffled wirings' median count. On the landing view that is the Kenyon cells. On Eyes v2 it is the central complex and the Kenyon cells, which both sit one step after the visual projection cells.

## Science Review

- **Supported sentence.** On these twin pairs, the fly's wiring keeps the variety of the boards up to its visual projection cells and loses most of it at the Kenyon cells, in both views.
- **Strongest rival.** A low count does not mean the answer is absent, because a weak direction can still hold it. A reader still picks the safe board for the fly 77% to 80% of the time on the landing view. So the count explains why learning is hard, not that it is impossible.
- **What this does not show.** The model runs eight steps with fixed cell properties. A living fly could carry more, or less, through the same connections.

## Versions

| Version | Date | Change |
| --- | --- | --- |
| 1 | 2026-12-24 | First and only run. |

## Files

- [`code_collapse.py`](../../../.codebase/scripts/reasoning/code_collapse.py) counts the directions. [Every row](directions.jsonl).
- [`kenyon_inputs.py`](../../../.codebase/scripts/reasoning/kenyon_inputs.py) counts the inputs. [Its output](kenyon-inputs.json).
