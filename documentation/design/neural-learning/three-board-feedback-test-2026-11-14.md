# Volume 2, The Classroom, chapters 3 and 5: Does quieter activity help feedback rank a safe capture first?

**Approval:** Software is built. Each graph run needs the researcher’s approval.

On three boards, see whether correct feedback moves a safe capture closer to first place than swapped feedback does. A safe capture is one the opponent cannot legally take back. Compare the current circuit with a quieter one. After approval, [run the six comparisons](#run-only-after-approval), [check their records](#record-and-check) and apply the [cutoffs](#cutoffs-for-changing-both-settings-together) before advancing to 12 open boards. Keep sealed games closed. [Calibration report](../../../research/reports/fly-connections-memory-v1-2026-11-07/calibration-replay-2026-11-14/README.md) · [Original protocol](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/design/neural-learning/three-board-feedback-test-2026-11-14.md)

## What changes

Lower the circuit's background activity and rescale the signal that carries each move into memory. Keep the same learning rule on all 6,046 connections. Both circuits still rank moves by subtracting three groups' avoidance activity from three groups' attraction activity. [Earlier probe](../../../.codebase/scripts/neural-learning/probe-wide-learning-v2.mjs)

| Setting | Current circuit | Lower background and rescaled activity |
| --- | --- | --- |
| Background drive | 0.01 per neuron | 0 |
| Move signal into memory (Kenyon-cell activity) | `max(0, rate) / 1.5` | `min(1, max(0, rate) / 0.014047)` |
| Teaching signal from dopamine cells | Mean nonnegative rate for each cell type divided by 1.5, then mapped to the output groups by the fixed 10-entry matrix | Same |

The calibration chose the smallest scale that kept at least 99% of each move pair's weighted activity difference before teaching. That set the scale to 0.014047. The test changes the background drive and rate scale together. [How the scale was chosen](../../../research/reports/fly-connections-memory-v1-2026-11-07/calibration-replay-2026-11-14/README.md)

## Boards and feedback

Use three boards from the pinned JSONL packet. Give two verified safe captures followed by two verified unsafe captures.

| Board | Reward | Punishment |
| --- | --- | --- |
| `Q04sIPQ5:13` | d6c5, e5e4 | e5h2, e5b2 |
| `SjmcbcGu:16` | f2e3 twice | c3d5 twice |
| `5XRGyGSj:13` | g8g7 twice | c6d4 twice |

Start every board with fresh memory in each condition, for 18 starts. Repeat its four lessons six times, for 24 lessons and 12 pulses of each label.

| Condition | What the circuit receives |
| --- | --- |
| Correct | Safe moves activate the reward cells (PAM07 and PAM02). Unsafe moves activate the punishment cells (PPL101 and PPL103). Each cell in the chosen groups gets 0.75 current. |
| Swapped | The same moves get the opposite pulses. |
| Learning off | The same correct pulses arrive. Memory stays fixed. |

## Record and check

Any failed check makes the test inconclusive. The checks first establish that both circuits saw the intended lessons and started from the right scores. They then check that teaching preserves enough signal to tell the moves apart.

<details>
<summary>Required records and exact checks</summary>

| When | What to save or recompute |
| --- | --- |
| Before feedback and after each pass | Every legal score, best safe capture and strongest rival. |
| Every lesson | Move, pulse, mean activity from five dopamine types, signals from six output types, changed connections and counts at 0.2 and 1.8. |
| Every activity comparison | Surviving differences against all legal moves before teaching and the other lessons in the pass. Use the per-connection weighting from `check_scale.mjs`. |
| Capped activity | Share of active values at the cap and which capped cells were also active for the rival at the start of the pass. |

| Check | Required result |
| --- | --- |
| Complete runs | Six completed manifests. Check board order, all 24 moves and labels, seven checkpoints and every legal score against the pinned packet. |
| Equal starts | Starting scores match within each circuit. The current circuit matches the [saved baseline](../../../research/reports/fly-connections-memory-v1-2026-11-07/calibration-replay-2026-11-14/replay-files/valence-baseline/probe.json) on `Q04sIPQ5:13`, including f6e4 0.0038446924882009625 and b8d7 0.003851270070299506. |
| Learning stays off | Connections stay fixed and scores match bit for bit at all seven checkpoints. |
| Safe update size | Every lesson meets `0.5 × \|learning signal\| ≤ 1`. At saturation 1.5 the largest configured step is 0.65. |
| Moves remain distinguishable | At least 99% of each move pair's difference survives capping during lessons. |

Recompute each gap from the saved scores and verified safe captures.

</details>

## Cutoffs for changing both settings together

This comparison can decide whether the quieter, rescaled condition should advance. To tell which of the two changes helped would require a different comparison.

The gap is how far the best safe capture trails its strongest rival. **Closure** is the share of that gap recovered after 24 lessons: `(starting gap − final gap) / starting gap`. At 100% the two moves tie. To count a board, its starting gap must be at least 100 times the tie tolerance, `1e-9 + 1e-7 × largest |score|`.

**Advantage** is true-feedback closure minus swapped-feedback closure. If true feedback closes 40% and swapped feedback closes 10%, the advantage is 30 points. Apply the decision rows in order. Show scores, gap as a share of the score range, rank and closure.

| Outcome | Rule |
| --- | --- |
| Inconclusive, failed check | A required check failed. |
| Inconclusive, too few shared boards | Fewer than two boards are eligible in both circuits. |
| Expand to 12 boards | At least two boards eligible in both circuits meet three thresholds. In the quieter circuit, true feedback closes at least 20% of the gap and beats swapped feedback by at least 20 points. That advantage must exceed the current circuit’s by at least 10 points. |
| Stop pursuing the quieter circuit | Its advantage is below 5 points on every board eligible for it. |
| Inconclusive, between thresholds | The comparison meets both prerequisites and neither the expansion nor stopping rule. |

Values within 1e-9 count as equal to a cutoff. For example, 0.19999999999994725 counts as 20%. Exactly five points does not trigger stopping. For expansion, use the first 12 of the 13 unused development boards in file order. Declare the cutoffs and add a condition that gives the same lessons without sending teaching pulses.

## Run only after approval

The [probe](../../../.codebase/scripts/neural-learning/probe-wide-learning-v3.mjs) checks the pinned packet, graph and configuration and refuses an existing output folder. The [shared rules](../../../.codebase/src/neural-learning/three-board-feedback-v1.mjs) hold the update, cap and verdict logic. Its [24 fixture tests](../../../.codebase/tests/neural-learning/three-board-feedback-v1.test.mjs) exercise the loop, exact cutoffs and incomplete runs.

Run both circuits serially with correct, swapped and off feedback and save each in its own folder. Verify the manifests before running the decision script. Expansion requires a separate approval.

```sh
node --max-old-space-size=512 .codebase/scripts/neural-learning/probe-wide-learning-v3.mjs --config runs/replay-calibration-inputs/calibration-config.json --circuit current --condition correct --out runs/three-board-feedback-2026-11-14/current-correct
node .codebase/scripts/neural-learning/apply-three-board-rules-v1.mjs --runs runs/three-board-feedback-2026-11-14 --baseline research/reports/fly-connections-memory-v1-2026-11-07/calibration-replay-2026-11-14/replay-files/valence-baseline/probe.json --packet runs/replay-calibration-inputs/boards.jsonl --out runs/three-board-feedback-2026-11-14/decision.json
```

The plan estimates 814 passes per run, 4,884 in total, about 280 MiB per run and two hours serially. This retained runner uses a 512 MiB heap and has no duty pacing. Save the manifest with process ID, arguments, input hashes, dates and chapter. [Current status](../../current-status.md)
