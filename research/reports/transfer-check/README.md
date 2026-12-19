# Can a simple learner taught by the fly's feedback prefer the safe twin?

Volume 3 (*Can a Fly Play Chess?*, reasoning), chapter 4, process. **Status 2026-12-19 23:05:** done. Reading **The memory blocks**: a simple learner on the dense Kenyon cells, given the fly's own feedback, prefers the safe twin in 0.749 of pairs and 0.879 of equal-count pairs.

## Result

The reading is **The memory blocks**. Taught only by the fly's own 79,908 feedback events on its taught boards, a logistic learner on the dense Kenyon cells prefers the safe twin in 0.749 of the 428 development pairs. On the 82 pairs whose boards hold the same number of opponent pieces, it scores 0.879. The trained memory, which reads the same Kenyon cells through its 256-cell code, scores 0.420 and 0.264.

| Learner | Step | All pairs [95%] | Equal-count pairs [95%] |
| --- | --- | --- | --- |
| Eye | 1e-4 | 0.651 [0.605, 0.694] | 0.274 [0.177, 0.382] |
| Eye | 1e-3 | 0.682 [0.638, 0.723] | 0.436 [0.331, 0.544] |
| Eye | 1e-2 | 0.648 [0.602, 0.692] | 0.436 [0.331, 0.544] |
| Kenyon, dense | 1e-4 | 0.706 [0.662, 0.747] | 0.864 [0.779, 0.938] |
| **Kenyon, dense** | **1e-3** | **0.749 [0.708, 0.789]** | **0.879 [0.800, 0.949]** |
| Kenyon, dense | 1e-2 | 0.708 [0.664, 0.752] | 0.710 [0.600, 0.815] |
| Kenyon, centred | 1e-4 | 0.553 [0.508, 0.598] | 0.559 [0.449, 0.667] |
| Kenyon, centred | 1e-3 | 0.703 [0.662, 0.745] | 0.613 [0.505, 0.721] |
| Kenyon, centred | 1e-2 | 0.683 [0.639, 0.724] | 0.590 [0.482, 0.697] |
| Trained memory (pilot) | | 0.420 [0.376, 0.464] | 0.264 [0.169, 0.364] |
| Count reader | | 0.784 [0.743, 0.823] | 0.5 by construction |

145 games for all pairs, 65 for equal-count pairs. Paired differences by game bootstrap, at step 1e-3:

| Comparison | Difference [95%] |
| --- | --- |
| Dense Kenyon minus eye | +0.068 [+0.022, +0.114] |
| Dense Kenyon minus centred Kenyon | +0.046 [+0.014, +0.078] |
| Dense Kenyon minus trained memory | +0.330 [+0.269, +0.389] |
| Dense Kenyon minus count reader | −0.034 [−0.097, +0.028] |
| Eye minus trained memory | +0.262 [+0.209, +0.315] |

- **The teaching is enough.** The fly's feedback on its taught boards teaches simple learners this relationship, so the block is not in what the fly is shown.
- **The Kenyon cells add something the eye lacks.** On equal-count pairs, the eye learner is at or below chance at every step size, and the dense Kenyon learner is at 0.71–0.88. The eye learner's overall score therefore leans on the piece count. The Kenyon cells carry the relationship in a form a linear learner can use on new boards. The [Kenyon shrink](../kenyon-shrink/README.md) check found that the wiring shrinks a one-square edit, but a small and consistent change is still usable when a learner sees every cell.
- **The memory loses it.** The memory's code keeps 256 cells on or off, and the cells it keeps are each board's most unusual ones, which mostly reflect the whole board. Centring by board costs the dense learner 0.046 overall and 0.27 on equal-count pairs, so the memory's centring is part of the block.
- **Not yet a Phase A comparison.** The dense Kenyon learner leads the eye learner by 0.068, below Phase A's margin of 0.10 (6 of 60). It has not met the control wirings, and it is not the fly's memory model.

Outputs: `runs/transfer-check-2026-12-19/summary.json`, the nine learner outputs and `manifest.json` (untracked). The equal-count numbers were computed after the run from the same outputs, with the relationship trace's pair definition.

## Versions

| Version | Date | Change | Approval |
| --- | --- | --- | --- |
| Rules | 2026-12-19 23:00 | Learners, inputs, readings below, written after the pilot result and before any learner ran. | Self-approved by Claude (researcher away) after a focused Science Review (below). |

## Question

The [Phase A pilot](../phase-a-pilot/README.md) landed on "No learning". The memory learned its taught boards (safe share 0.07 to 0.74) and carried none of it to the twin boards (0.07 to 0.08). The pilot's next step is to find the first wrong step. Three places could block transfer:

1. **The teaching:** the fly's feedback events, on its taught boards, may not hold what any learner needs to prefer the safe twin.
2. **The wiring:** the [Kenyon shrink](../kenyon-shrink/README.md) check found that the real wiring blurs a one-square edit.
3. **The memory:** its 256-cell code, per-board centring and one-store-per-lesson rule.

This check replays the fly's own teaching events into simple learners on different inputs. The learners see the same feedback, in the same order, once each.

## Learners

All are online logistic regression, from [raw_learner.py](../../../.codebase/scripts/reasoning/raw_learner.py). Each replays the 79,908 unskipped teaching events of the pilot's landing arm (seed 37), with label "outcome above 0", then scores the 428 twin pairs.

| Learner | Input | Scaling |
| --- | --- | --- |
| Eye | gaze eye input of the move (5,543 photoreceptor cells) | each cell by its mean and spread over the taught rows |
| Kenyon, dense | the move's 5,177 Kenyon-cell activities, gaze view | same |
| Kenyon, centred | same, after subtracting the mean over all legal moves of the same board, as the memory does | same |

Step sizes 1e-4, 1e-3 and 1e-2 are all reported. The comparator design chooses the step size on development pairs. Here the reading uses the best of the three, which makes every learner's score optimistic by the same amount.

## Measures

Pair accuracy as in the pilot: correct when the move scores strictly higher on the safe board, averaged within games, then across games. Game-level bootstrap, 10,000 resamples, seed 20261219.

## Readings (fixed before the run)

A learner **transfers** when its best accuracy has a lower limit above 0.50.

- **The memory blocks:** the dense Kenyon learner transfers. The fly's wiring and teaching carry enough, and the memory loses it.
- **The wiring blocks:** the eye learner transfers and the dense Kenyon learner does not.
- **The teaching blocks:** the eye learner does not transfer. The fly's feedback on its taught boards does not teach a simple learner this relationship, even from the eye.
- **Centring:** the centred Kenyon learner is reported beside the dense one. If the dense learner transfers and the centred one does not, the memory's centring is part of the block.

The count reader (0.784 per game on these pairs) is reported beside every learner.

## Focused Science Review

- **Claim at risk:** "the fly's teaching cannot teach this relationship." A logistic learner is one learner. A failure says that this simple learner, with this teaching, does not transfer. A stronger learner might.
- **Optimistic step size:** choosing the best of three on the scored pairs inflates every score a little. A learner that still fails to beat 0.50 is not rescued by that bias.
- **Same events:** the learners see exactly the fly's events. Nothing from the twin pairs reaches training.
- **No locked set:** development pairs and training boards only.

Verdict: ready to run.

## Science Review (focused, of the result)

- **Reading correct:** the dense Kenyon learner's lower limit (0.708) is above 0.50, so the reading is The memory blocks. The eye learner also transfers overall (0.638), which excludes the teaching branch.
- **Optimism:** the best step size was picked on the scored pairs. All three dense Kenyon step sizes stay at 0.706 or above, so the reading does not depend on the choice.
- **Count:** overall, the dense learner does not beat the count reader. On equal-count pairs, where the count gives nothing, it scores 0.879. That subset was defined in the relationship trace before this check.
- **Leakage:** the learners were trained on teaching events from training games 1201–1600 and scored on development games 1–300. No twin board reached training.
- **What it supports:** "a logistic learner on the fly's dense Kenyon cells, given the fly's own feedback, prefers the safe twin on boards from unseen games, including pairs a piece count cannot separate; the trained 256-cell memory does not." It does not say the fly's memory model can do this. That needs a new memory version.

Verdict: the result stands as stated.

[Reports](../README.md)
