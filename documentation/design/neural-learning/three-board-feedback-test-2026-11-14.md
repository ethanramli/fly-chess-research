Volume 2, *The Classroom*, chapters 3 and 5. Does lowering background activity help verified feedback move a safe capture closer to first place on three development boards?

# Three-board feedback test

This test compares the current background drive with a lower-background, rescaled activity condition on three open development boards. It matters because feedback may be hidden by baseline activity. The predeclared cutoffs decide whether the condition is worth a sealed follow-up; approval is required before each graph run.

The test is built and needs the researcher's approval for each graph run. The sealed games stay closed. The [scale check](../../../research/reports/fly-connections-memory-v1-2026-11-07/calibration-replay-2026-11-14/README.md) gives the calibration results. [Original protocol and worked decisions](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/design/neural-learning/three-board-feedback-test-2026-11-14.md)

## What changes

Both circuits use the six-type attraction-minus-avoidance score, local inhibition and the same learning rule on 6,046 Kenyon-cell connections. The [earlier probe](../../../.codebase/scripts/neural-learning/probe-wide-learning-v2.mjs) preserves that rule.

| Setting | Current circuit | Lower background and rescaled activity |
| --- | --- | --- |
| Background drive | 0.01 per neuron | 0 |
| Kenyon-cell activity used by the rule | `max(0, rate) / 1.5` | `min(1, max(0, rate) / 0.014047)` |
| Dopamine signal | Mean nonnegative rate divided by 1.5 by cell type, then the fixed 10-entry matrix | Same |

The scale was fixed from activity alone. The comparison tests the combined effect of the lower background drive and the changed rate scale.

## Boards and feedback

Use three boards from the pinned JSONL packet. Give two verified safe captures followed by two verified unsafe captures.

| Board | Reward | Punishment |
| --- | --- | --- |
| `Q04sIPQ5:13` | d6c5, e5e4 | e5h2, e5b2 |
| `SjmcbcGu:16` | f2e3 twice | c3d5 twice |
| `5XRGyGSj:13` | g8g7 twice | c6d4 twice |

Give each board fresh memory in every condition, for 18 starts. Repeat the four lessons six times, with 24 lessons and 12 pulses of each label. True feedback sends 0.75 current to each PAM07 and PAM02 dopamine cell after a safe capture, or to each PPL101 and PPL103 cell after an unsafe capture. Swapped feedback reverses those labels on the same moves. Learning-off delivers true labels with changes disabled.

## Record and check

Save every legal move score before feedback and after each pass. Recompute the best safe capture and the strongest rival at each checkpoint. For every lesson record the move, pulse, mean activity for the five dopamine cell types, signals for the six output types, changed connections and counts at limits 0.2 and 1.8. Use `check_scale.mjs`'s per-connection weighting. Compare each lesson's activity with all legal moves before teaching and the other lessons in its pass. Record surviving differences, the share of active values at the cap, and which capped cells were also active in the rival at the start of the pass.

1. Learning-off scores must be bit-identical at all seven checkpoints and connections stay fixed.
2. Require `0.5 × |learning signal| ≤ 1` in every lesson. With saturation 1.5 the configured maximum step is 0.65.
3. Require at least 99% of move differences to survive every cap comparison during lessons.
4. Require the current circuit's starting scores on `Q04sIPQ5:13` to match the [saved baseline](../../../research/reports/fly-connections-memory-v1-2026-11-07/calibration-replay-2026-11-14/replay-files/valence-baseline/probe.json), including f6e4 0.0038446924882009625 and b8d7 0.003851270070299506.
5. The six manifests must complete. Check board order, all 24 moves and labels, seven checkpoints and every legal score against the pinned packet. Require identical starting scores within each circuit. Recompute each gap from the scores and verified safe captures.

## Cutoffs

The gap is the strongest rival's score minus the best safe capture's score. Closure after 24 lessons is `(starting gap − final gap) / starting gap`. A 100% closure ties the rival. The true-feedback advantage subtracts swapped closure from true closure. A board is eligible in a circuit when its initial gap is at least 100 times the tie tolerance, `1e-9 + 1e-7 × largest |score|`. Report raw scores, gap as a share of score range, rank and closure.

Apply the first rule that matches:

1. **Inconclusive** if any check fails or fewer than two boards are eligible in both circuits.
2. **Expand to 12 boards** if at least two boards eligible in both circuits meet all three cutoffs. In the new circuit true closure reaches 20%, its advantage over swapped reaches 20 points, and that advantage exceeds the current circuit's by at least 10 points.
3. **Drop** if the new circuit's advantage is below 5 points on every board eligible for it.
4. **Inconclusive** otherwise.

Values within 1e-9 count as equal to a cutoff. The boundary example 0.19999999999994725 counts as 20%. Exactly five points does not drop. Expansion uses the first 12 in file order of the 13 unused development boards, with predeclared gates and an absent-pulse control.

## Commands after approval

The [probe](../../../.codebase/scripts/neural-learning/probe-wide-learning-v3.mjs) checks the pinned packet, graph and configuration and refuses an existing output folder. The [shared rules](../../../.codebase/src/neural-learning/three-board-feedback-v1.mjs) hold the update, cap and verdict logic. Its [24 fixture tests](../../../.codebase/tests/neural-learning/three-board-feedback-v1.test.mjs) exercise the loop, exact cutoffs and incomplete runs.

```sh
node --max-old-space-size=512 .codebase/scripts/neural-learning/probe-wide-learning-v3.mjs --config runs/replay-calibration-inputs/calibration-config.json --circuit current --condition correct --out runs/three-board-feedback-2026-11-14/current-correct
node .codebase/scripts/neural-learning/apply-three-board-rules-v1.mjs --runs runs/three-board-feedback-2026-11-14 --baseline research/reports/fly-connections-memory-v1-2026-11-07/calibration-replay-2026-11-14/replay-files/valence-baseline/probe.json --packet runs/replay-calibration-inputs/boards.jsonl --out runs/three-board-feedback-2026-11-14/decision.json
```

Run each circuit with correct, swapped and off into its own folder before applying the rules. Keep runs serial. The plan estimates 814 passes per run, 4,884 in total, about 280 MiB per run and two hours serially. This retained runner uses a 512 MiB heap and has no duty pacing. Save the manifest with process ID, arguments, input hashes, dates and chapter. [Current status](../../current-status.md)
