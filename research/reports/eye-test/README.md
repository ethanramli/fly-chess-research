# Can the simulated eyes distinguish chess positions?

## Result

Two read-only tests checked whether activity from the simulated eyes and brain carried information about chess positions. The first test distinguished a white knight from a white bishop on e4 in 48/48 real positions, meeting its fixed “sees” threshold of at least 44/48. The second test scored 26/48 from the brain's 5,177 Kenyon cells, but its positive control scored 41/48 instead of at least 44/48, so the frozen rule makes that run inconclusive. Its raw-eye decoder scored 38/48, meeting the separate shortcut threshold of 36/48. These results show that one simple piece difference was linearly readable from memory-cell activity, while the broader safe-or-unsafe fixture had a failed pipeline control and a visible raw-input shortcut; neither test establishes living-fly vision or general chess judgement.

## Versions

| Version | Date | What changed | Result |
| --- | --- | --- | --- |
| Seeing test version 1 | 2026-11-03 | Tested a simple knight-versus-bishop difference on e4 in real positions, with no chess judgement required. | Brain memory cells scored 48/48, above the 44/48 “sees” threshold. |
| Eye test version 2 | 2026-11-03 | Tested 48 safe-versus-unsafe capture twin pairs and added token and raw-eye controls. | Positive control scored 41/48, below 44/48, so the run does not count as evidence either way; raw eyes scored 38/48 and graph activity scored 26/48. |

## What was tested

The version 1 test used 48 real positions, one from each of 48 different training-bucket Lichess games (ply 16 or later, White to move, e4 empty). Each position was made twice, identical except for a white knight or a white bishop on e4. Both versions had the same number of pieces and the same proposed move, so no chess judgement was needed. Eyes v2 on the real retina made one full pass through the fly's brain for each board: 96 passes in 86 seconds, with memory unchanged. A leave-one-game-out linear decoder learned from 47 pairs and named the knight board in the 48th. The rule was fixed before the run: at least 44/48 means the fly sees, while 30/48 or less means the image is lost.

| Decoder reads | Score | Chance |
| --- | --- | --- |
| Raw eye input (photoreceptors) | 48/48 | 24/48 |
| Brain's memory cells (5,177 Kenyon cells) | **48/48** | 24/48 |

The version 2 test used 48 twin pairs (one capture, safe on one board and unsafe on the other) from 48 different training-bucket Lichess games. Earlier games were excluded: the exclusion check scanned 48,432 files, found 2,347 old game codes, and confirmed the old split rule on 2,390 rows with 0 mismatches. It ran 576 full-graph passes in about 7 minutes (14:18 to 14:25 local), and the memory fingerprint was unchanged at the end. The command was `fly.cmd --config "python actions/eye-test-v2-step.json" start eye-test` (process 3680); all safety checks before the run passed, and no other brain-model process was running.

| Measure | Result | Rule | Met? |
| --- | --- | --- | --- |
| Tokens (positive control: the old cue states the answer) | 41/48 | at least 44/48, else pipeline fault | **No: pipeline fault** |
| Raw eyes (decoder on the photoreceptor input itself) | 38/48 | 36/48 or more means a shortcut | **Yes: shortcut** |
| Graph (decoder on the brain's 5,177 Kenyon cells) | 26/48 | at least 36/48 to pass; 30/48 or less means no | **No** (chance is 24/48) |
| Strength M, Graph | 0.0000085 | at least 10% of Tokens | **No**: 0.04% of Tokens |
| Strength M, Tokens | 0.0225 | must be above 0 | yes |

The rules set the order: a pipeline fault is read first, so the version 2 run does not count. All rows are reported. The raw photoreceptor pattern alone scored 38/48 because the unsafe board of each pair has one extra opponent piece that can recapture. The token input told the boards apart in all 48 pairs (0 identical); the same decoder on token counts, with no brain, scored 46/48, above the 44 needed. The token control was therefore lost between the tokens and the Kenyon cells, supporting the rebuilt-token-pool explanation as a hypothesis. The raw-eye shortcut is independent of the tokens.

Under the tested decoder, the brain's response did not carry the safe-or-unsafe answer: graph scored 26/48, close to chance. Under reachable gains, the brain's output cells changed about 2,600 times less than with the token cue. This does not show that the fly can never see the board, and it does not show that Eyes v2 is wrong; as software, Eyes v2 passed all its checks.

The version 1 result concerns information that an external decoder could read from simulated activity. The decoder was trained on labeled activity from 47 board pairs and tested on the pair from the remaining game, repeating this split across all 48 games; model memory stayed unchanged. It does not show that the fly uses the information to choose moves. The tested scope was one square (e4), one shape pair (knight versus bishop), and one colour. The model is deterministic, so there is no noise; a real fly's response is noisy.

Possible causes of the version 2 pipeline failure, not tested, were that the eye signal was weak by the time it reached the Kenyon cells, about 5% of the token drive in earlier measurements; that the token pools were rebuilt from the graph rather than copied from archived Stage 1 runs; and that the decoder had 94 training boards and 5,177 features.

## What went wrong

- On 2026-11-03, the version 2 positive control scored 41/48, below its required 44/48. The frozen rule makes the run inconclusive, so it cannot establish whether the brain carried the safe-or-unsafe answer.
- The token pools were rebuilt from the graph rather than copied from archived Stage 1 runs. This may explain the 41/48 control result, but it was not tested as the cause.
- The version 2 fixture differed somewhere on every twin pair, so a decoder could use the visible raw-input difference. Fixing the token path would not change the raw-eye shortcut result.
- The earlier version 1 statement that version 2 failed at the chess-judgement step was unsupported. The version 2 token control failed its pipeline threshold, so that run does not count as evidence either way. The separate version 1 seeing test does not establish why version 2 scored 26/48.
- The earlier version 2 statement that the plan required “stop and talk” after a pipeline fault was wrong. The plan says “fix the pipeline; result does not count”; “stop and talk” applies to shortcut, no and grey outcomes. No rerun or new measurement was made after this clarification.

The version 1 interpretation was corrected on 2026-11-09: its claim that version 2 failed at the chess-judgement step was unsupported because version 2's own token control failed. The report label was clarified on 2026-11-18: “sees” is the predefined label for the decoder reaching its threshold, and the test concerns an external decoder reading simulated activity, not learning by the connectome. The version 2 interpretation was clarified on 2026-11-18: 26/48 describes the tested decoder score, not proof that the activity contained no useful information; 38/48 supports the recorded raw-input shortcut concern, but does not establish perception as a living fly would experience it. No rerun or new measurement was made for either clarification.

Researcher instruction for version 1: "just make a simple test that tell you whethe ror not the eyes work, not whetehr or not the fly can count pieces".

Researcher instruction for version 2: "i want you to test the eyes too. see if the fly can actually see teh fucking board".

## Additional saved measurements

### Glyph contrast in the first eye test

- The worst mean difference also improved (0.0527 against 0.0207 to 0.0347). [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-31-eyes-v1.md#L10)
- Change: crop to the glyph and fit it to 87.5% of the tile (0.0527). [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-31-eyes-v1.md#L11)

## Files

- [Restart plan](../../../documentation/design/research-goals/restart-plan-2026-10-30.md#read-only-eye-test). The recorded registration paths on this laptop are `python actions/seeing-test-v1-step.json` and `python actions/eye-test-v2-step.json`.
- [Seeing test code](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/.codebase/scripts/neural-learning/run-seeing-test-v1.mjs)
- Raw results (on this laptop): `runs/seeing-test-2026-11-03/seeing-test-v1/summary.json`, `runs/seeing-test-2026-11-03/seeing-test-v1/pairs.jsonl`, `runs/eye-test-v2-2026-11-03/eye-test-v2-v1/summary.json`, `runs/eye-test-v2-2026-11-03/eye-test-v2-v1/records.jsonl`, `runs/restart-data-2026-11-03/eye-test-pairs-train/manifest.json`, `runs/restart-data-2026-11-03/old-game-exclusion/report.json`
- Related review: [peer-review report](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/reports/overnight-peer-review-2026-11-02/README.md)
