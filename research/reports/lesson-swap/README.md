# Why does the fly's dense memory fail to learn its taught boards?

Volume 3 (*Can a Fly Play Chess?*, reasoning), chapter 4. **Status 2026-12-22 19:50:** all five checks ran. Phase A step 1 is answered; step 2 is running.

## Result

The reading is **Codes**. The fly's memory fails because the fly's Kenyon cells respond almost the same way to every move on a board. Its choices and its update rule are not the cause.

- **Choices are ruled out (check 1).** The fly's memory still learns only 0.38 to 0.40 of its lessons when it is given either control memory's choices, against 0.315 with its own. Both control memories still learn 0.88 to 0.89 with the fly's choices.
- **A simple reader fails too (check 3).** A reader trained on the fly's Kenyon cells picks the safe move on 0.13 to 0.15 of the lesson boards. The same reader on the control cells gets 0.76 to 0.91, from the same moves and outcomes.
- **The moves on one board look alike (check 5).** On a fly board, one direction of Kenyon activity holds 0.73 of the differences between moves, and the code has about 1.8 effective directions. On the control wirings one direction holds 0.07 to 0.11, with 32 to 46 effective directions. A reader solved exactly on the fly's cells reaches 0.32, against 0.90 and 0.94 on the controls.
- **Scaling and the output wiring are ruled out (checks 4 and 5).** Removing the fly's 2,017 near-constant cells moves the replay from 0.245 to 0.258. Letting every Kenyon cell reach every output cell gives 0.215. Neither reaches the 0.70 cutoff.
- **Check 2's prediction failed.** The fly's moves share less activity across a board (0.024) than the controls' (0.036 and 0.045). Shared activity across all moves is not what blocks learning. The problem is that the differences between moves lie along very few directions.

By the written rules, check 5 reads **Neither**: no arm and no exact reader reaches 0.70. A later probe, not part of the rules, weakened the exact reader's penalty on lessons 1 to 4. With a penalty 1,000 times smaller it picks the safe move on 0.70 to 0.95 of those lessons' boards, and 0.95 to 1.0 when each board's average is removed first. The differences may therefore exist in very weak directions that the memory's update reaches too slowly. That probe kept the near-constant cells, so it may be fitting their rounding noise. It is exploratory, and the [Phase A fixes](../phase-a-fixes/README.md) test it directly: evening out all directions (whitening) and removing the strongest shared directions.

The [code collapse](../code-collapse/README.md) report finds where on the way from the eye those directions are lost.

Science Review of this result is below the design review.

## Versions

| Version | Date | Change |
| --- | --- | --- |
| 1 | 2026-12-22 | Rules written before any check ran. |
| 2 | 2026-12-22 | Checks 4 and 5 added before their runs; result of all five checks and an exploratory reader probe. |

## Why this check

The [dense memory](../dense-memory/README.md) on the fly's wiring picks the safe capture on only 0.130 of its 400 taught boards at the end of teaching. The same memory on the two control wirings keeps 0.875 (eyes straight to the Kenyon cells) and 0.940 (shuffled wiring). The [Phase A stop report](../phase-a-stop/README.md) never said why.

The failure starts inside each lesson, before any rest. A lesson shows the memory 20 boards, 200 times each, and gives feedback on the move it chose. At the end of that teaching, the fly's memory picks the safe capture on 0.31 of the lesson's boards on average; the control memories pick it on 0.96 (eyes straight) and 0.98 (shuffled wiring). Rest then keeps what teaching built, so the fly ends low.

Three causes could explain this.

1. **Too few safe captures chosen.** The fly's memory chose a safe capture in 0.068 of its teaching events, the controls in 0.33 and 0.35. A memory that rarely tries the right move gets little reward to learn from.
2. **The update rule.** Each update pushes the chosen move's output, and moves whose Kenyon activity looks alike get pushed too. If the fly's moves look alike, every push on an unsafe move also pushes down the safe one, and this rule needs very many steps to separate them. A different learner could still separate them from the same events.
3. **Kenyon codes too alike to separate.** If the fly's Kenyon cells barely tell one move on a board from another, no learner can separate them, whatever the events.

## What runs

All three checks reuse saved records from the dense-memory run (`runs/dense-memory-2026-12-20`, seed 37, learning rate 0.3, with rest). No new teaching run is needed. Each check replays saved inputs, so it takes minutes.

The three memories are the fly (`arms/tune-eta0.3-single0`), eyes straight to the Kenyon cells (`arms/eyes-to-kenyon`) and the shuffled wiring (`arms/shuffled-wiring`). Each has its saved slow-store weights before every lesson and its teaching events: the board shown and the move chosen, in order.

Code: checks 1 to 3 [`lesson_swap.py`](../../../.codebase/scripts/reasoning/lesson_swap.py), check 4 [`lesson_swap_scaling_check.py`](../../../.codebase/scripts/reasoning/lesson_swap_scaling_check.py) and [`lesson_swap_raw_look.py`](../../../.codebase/scripts/reasoning/lesson_swap_raw_look.py), check 5 [`lesson_swap_code_screen.py`](../../../.codebase/scripts/reasoning/lesson_swap_code_screen.py), and the exploratory probe [`lesson_swap_reader_probe.py`](../../../.codebase/scripts/reasoning/lesson_swap_reader_probe.py). Outputs stay on the laptop in `runs/lesson-swap-2026-12-22`.

### Check 1: swap the lessons

This answers cause 1. Each memory relearns each lesson's teaching from its own slow store at the start of that lesson, but makes the moves another memory chose. Feedback is the verified outcome of the move made. This is a 3 by 3 grid: three memories, each with the move choices of each of the three memories.

- **Measure:** for each lesson, the share of its 20 boards where the memory's top move after teaching is safe (ties count as the share of tied moves that are safe, as in the original code). Average over the 20 lessons.
- **Replay check:** a memory given its own choices must reproduce its recorded per-lesson scores to within 0.001. If any lesson misses, the check is invalid and the code is fixed first.
- **Lesson 11:** it starts from the weights saved after the delay phase, as in the original run.

### Check 2: how alike are the moves on one board?

This measures cause 3 directly. For each of the 400 taught boards, take each move's centred Kenyon activity, the same numbers the memory reads.

- **Shared share:** the squared length of the board's average move, divided by the average squared length of its moves. A value of 1 means every move on the board looks the same; 0 means the moves share nothing.
- **Safe-against-others cosine:** on boards with a safe capture, the cosine between the safe move and each other legal move, averaged.
- Report the median and the middle 50% over boards, for each wiring.

### Check 3: the same events, a different learner

This tells cause 2 from cause 3. For each lesson, fit a logistic reader on that lesson's teaching events: each distinct board and move tried, labelled safe or not safe by its verified outcome. The reader sees only moves that were chosen, as the memory did. It reads the same centred Kenyon activity, with an L2 penalty of 1e-3, 500 full-batch gradient steps from zero. Then score the lesson's 20 boards by the reader's top move.

- Run it on each memory's own events, and on the fly's events read from each wiring's Kenyon cells.
- Same measure as check 1.

### Check 4: does the scaling blow up some cells?

Added 2026-12-22 16:50, before any check 4 number was seen. The dense memory centres each Kenyon cell on its mean over the tune and delay boards and divides by its spread there, plus 1e-9. The taught boards are not in that fit. A cell that never changes on the fit boards but fires on a taught board is divided by about 1e-9, so its value can be millions of times larger than any other cell's. One such cell then sets the move's whole code, and the memory's update rule, which divides by the code's squared length, barely moves the other cells.

- **Floor cells:** cells whose spread on the fit boards is below 1e-6.
- **Floor share:** for each taught move, the part of its squared code length that comes from floor cells. Report the median over moves, for each wiring.
- **Saturation:** at the start of each lesson, the share of output-cell values with absolute value above 0.99 on that lesson's boards.

**Reading:** the fly has a scaling fault if its median floor share is above 0.5 while both controls' are below 0.1. Then step 2 first repairs the scaling (a spread floor taken from the fit boards, or a fit on every board's activity without outcomes) and reruns the fly and both controls. Otherwise check 4 rules this cause out and the checks above decide.

### Check 5: which part of the fly's code blocks learning?

Added 2026-12-22 17:20, after checks 1 to 4 had run on the fly and the eyes-to-Kenyon wiring. Those results pointed at the fly's code, not its choices, but the moves on a fly board were less alike than on a control board, not more. A raw look then showed that the fly's 2,017 floor cells barely change at all: they hold none of the raw variation between moves on a board, yet 38% of it after scaling. Scaling turns their rounding noise into a third of each move's code. A second suspect is the fixed wiring from Kenyon cells to output cells: if the fly's useful activity sits on cells wired to few output cells, each lesson moves the score very little.

Every arm replays the fly's recorded moves and outcomes, lesson by lesson, from an empty store, with the same update rule. Only the code or the wiring mask changes:

| Arm | Code | Mask |
| --- | --- | --- |
| Scaled, as in B87 | centred and divided by spread | real Kenyon-to-output wiring |
| No floor cells | as B87, floor cells set to zero | real wiring |
| Centred only | centred, not divided by spread | real wiring |
| Scaled, full mask | as B87 | every Kenyon cell reaches every output cell |

Each arm also runs on both control wirings' Kenyon cells with the same moves. The measure is check 1's, from an empty store. I also report, per move, how much one unit of update raises that move's own score.

Check 3's reader took 500 small steps, so a low score could mean the reader stopped early. Check 5 adds a reader that is solved exactly: least squares on each lesson's tried moves, with a small penalty. It also reports how the code spreads across directions: the share held by the largest direction and by the top ten.

- **Noise:** "No floor cells" or "Centred only" lifts the fly to 0.70 or more, and lifts it by at least 0.20 over "Scaled, as in B87". Step 2 repairs the scaling first.
- **Wiring:** only "Scaled, full mask" does that. The fly's code puts its activity where the real wiring reads little. Step 2 keeps the real wiring and tries a code change that moves activity onto read cells, or step 4 a new readout.
- **Slow learning:** no arm lifts the fly to 0.70, but the exact reader on the fly's scaled code scores 0.70 or more. The lesson is in the code, and the memory's update cannot reach it in 200 passes. Step 2 tries codes that spread activity more evenly, including removing activity shared by all boards.
- **Neither:** no arm lifts the fly to 0.70 and the exact reader stays below 0.70. The code carries too little learnable difference between moves; step 3 measures the ceiling and step 4 tries a new visual route.
- **Both:** report both and repair the scaling first, because it needs no change to the wiring.

"Scaled, full mask" is a diagnosis arm only. It breaks the real wiring, so no later version uses it.

## Reading the results

| Reading | Check 1 | Check 3 | Then |
| --- | --- | --- | --- |
| **Choices** | The fly's memory with either control's choices reaches 0.70 or more, and both control memories with the fly's choices fall to 0.50 or less. | | Step 2 changes how the memory explores, without giving it answers. |
| **Rule** | The fly's memory stays at 0.50 or less with both control's choices, and both control memories keep 0.70 or more with the fly's choices. | The reader on the fly's Kenyon cells reaches 0.70 or more with the fly's events. | Step 2 changes the update or removes shared activity before it. |
| **Codes** | As for Rule. | The reader on the fly's Kenyon cells stays at 0.50 or less. | Step 2 tries code changes; step 4 tries another visual route. |
| **Mixed** | Anything else. | | Report each effect size. Step 2 tests both choice and memory changes. |

Why these cutoffs: the fly scores 0.31 and the controls 0.96 to 0.98 in their own runs. A change to 0.70 or more closes most of that gap; a result of 0.50 or less leaves most of it open. These are chosen values, not measured ones. A result between them reads as Mixed.

Check 2 does not decide the reading alone. It explains the mechanism. If Rule or Codes holds, I predict the fly's shared share is higher than both controls' by more than the gap between the two controls.

**Inconclusive:** the replay check fails, or a memory's saved weights or events do not match its recorded run.

## Science Review before the run

Focused review of the design (Volume 3, chapter 4; Phase A step 1).

1. **The swap holds the slow store fixed to each memory's own path.** In a full swapped run, rest would also change. This check isolates learning within a lesson, which is where the failure starts. If the reading is Choices or Mixed, a full swapped run with rest follows before step 2 acts on it.
2. **The fly's choices may never try the safe move on a board.** Then check 3's reader can only learn that board from its other moves. That is fair: the memory faced the same limit. I report how many of each lesson's boards had the safe move tried at least once.
3. **Check 3 is a ceiling for one learner, not for all.** A logistic reader that fails does not prove that every learner fails. If the Codes reading holds, step 3 measures linear and nonlinear readers on all boards.
4. **The memories' saved events may show the boards in different orders.** The swap replays the borrowed events exactly, board and move, so a memory sees the boards in the same order as the memory whose choices it borrows. All three wirings use the same boards and moves; only their Kenyon activity differs.

No objection changes the design. The checks reuse development data already spent, so they inform diagnosis only.


## Science Review of the result

Focused review (Volume 3, chapter 4; Phase A step 1). It looked for the strongest reason the Codes reading could be wrong.

1. **Could the fly simply have harder lessons?** No. All three wirings use the same 400 boards, the same moves and the same outcomes. Only the Kenyon activity differs.
2. **Could the reader just be too weak?** Check 5's exact reader removes the early-stopping worry, and it still gives 0.32. The weak-penalty probe does reach 0.70 or more. With roughly 700 moves and 5,177 cells, a nearly unpenalised reader can fit almost any labels, so a high taught score from it does not show learnable structure. What decides this is whether a fix that uses those weak directions also helps on unseen twins. Step 2 measures that.
3. **Is the low spread caused by the eyes?** No. The eye stage is identical in all three wirings, so the difference comes from the wiring between the eyes and the Kenyon cells.
4. **Single seed.** These checks use memory seed 37 only. The reading changes the next step, not a claim, so one seed is enough here. The LIMIT rule needs three seeds before any final verdict.

No objection overturns the Codes reading. Objection 2 limits what the probe shows: it is a lead for step 2, not evidence.

[Phase A stop report](../phase-a-stop/README.md) · [Dense memory](../dense-memory/README.md) · [Reports](../README.md)
