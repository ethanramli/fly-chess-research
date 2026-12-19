# Can a simple learner taught by the fly's feedback prefer the safe twin?

Volume 3 (*Can a Fly Play Chess?*, reasoning), chapter 4, process. **Status 2026-12-19 23:00:** rules self-approved; eye input being written.

## Result

Not run yet.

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

[Reports](../README.md)
