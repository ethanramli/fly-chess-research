# On fresh games, does the fly keep its lead on equal-count twin pairs?

Volume 3 (*Can a Fly Play Chess?*, reasoning), chapter 4. **Status 2026-12-21 01:30:** rules self-approved; pair generation started 01:24 (run folder `runs/equal-count-check-2026-12-21`).

## Result

Not run yet.

## Versions

| Version | Date | Change |
| --- | --- | --- |
| 1 | 2026-12-21 | Rules written before any pair was generated. |

## Why this check

The [Phase A stop report](../phase-a-stop/README.md) left one lead open. On Eyes v2, on twin pairs where both boards have the same number of opponent pieces, the fly's memory picks the safe twin far more often than every control. This held on both halves of the old development pairs: 0.726 and 0.647 for the fly, against 0.21 to 0.39 for the shuffled wiring, eyes straight to the Kenyon cells and the raw-input learner. The subset was found after the fact, in pairs already used several times. This check repeats it on games no experiment has used.

The check cannot reopen Phase A. Phase A's bar is on all pairs, and the fly scores 0.476 on pairs where the twins differ in piece count.

## Data

- Games: development games 301 to 1200 in the fixed sample order (`runs/restart-data-2026-12-21`), fetched 2026-12-21. Games 1 to 300 held every earlier development pair, so none of these games was used before.
- Pairs: `generate-twin-pairs.mjs --task capture --bucket development`, the same generator and settings as the earlier pairs, run on each block of 300 games for at most 5,400 s.
- Kept: pairs whose two boards have the same number of opponent pieces, judged from the FENs alone before any scoring.
- Boards: `build-twin-boards.mjs --view v2`, then the same control caches as the [Eyes v2 arms](../eyes-v2-arms/README.md) (`build_control_cache.mjs`, graph seed 1, view v2) for the shuffled wiring and for eyes straight to the Kenyon cells.

## Arms

Every store is frozen. Nothing is taught again.

| Arm | Store |
| --- | --- |
| Fly | the Eyes v2 fly store, seed 37 (rival checks, `fly-s37-v2`) |
| No feedback | Eyes v2 arms `nofb` |
| Plasticity off | the fly store's first snapshot |
| Shuffled wiring | Eyes v2 arms `shuffled-wiring`, scored on shuffled-wiring caches |
| Eyes straight to Kenyon cells | Eyes v2 arms `eyes-to-kenyon`, scored on its caches |
| Raw-input learner | `raw_learner.py` on the fly's events, step 1e-3 (chosen earlier on discovery pairs) |

## Measure and judge

Scoring uses `score_twin_pairs.py`. A pair is correct when the store scores the capture higher on the safe twin. The unit is the game: the mean of its pairs. The fly's lead over each arm gets a game-level 95% range from 10,000 resamples, seed 20261221. All kept pairs count: there is no discovery and confirmation split.

## Branches (fixed before the runs)

| Branch | Rule | Next step |
| --- | --- | --- |
| Holds | Against every arm, the fly's lead is ≥ 0.10 with a lower limit above 0 | Record a chapter 4 finding: the fly's wiring and memory carry a signal on equal-count pairs that the controls lack. Next, a controlled intervention to find which cells carry it. |
| Fails | Against any arm, the lower limit is at or below 0 | The lead was selection or chance. Correct the stop report's open lead. |
| Inconclusive | Fewer than 30 games or 40 kept pairs, or a scorer check fails | Fetch development games 1201 to 1800 and repeat once with the same rules. |

**Also reported, not a branch:** accuracy split by the opponent material difference (unsafe minus safe twin). On the old pairs, 56 of 82 equal-count pairs swap a pawn for a defending minor piece (+2). There the controls score 0.13 to 0.18 and the fly 0.714.

**Prediction, written before data:** Holds against the shuffled wiring, eyes straight to the Kenyon cells and the raw-input learner. Against no feedback, the lead may fall below 0.10 (old halves +0.13 and +0.22).

## Focused Science Review

- **Claim at risk.** "The fly's wiring carries a recapture signal on equal-count pairs that control wirings lack."
- **Selection.** The subset was chosen after looking. Fresh games and fixed branches answer that.
- **Comparator going wrong.** The controls score below chance there, so a lead can come from their error rather than the fly's skill. The report states both numbers, and a Holds result says "lacks", not "reads recapture".
- **Single seed.** All stores are seed 37. A Holds result is limited to that seed until seeds 38 and 39 are taught.
- **Locked sets.** None are built or read.

Approved by Claude on 2026-12-21. The researcher is away, and the approval is recorded in the run's `manifest.json`.

[Reports](../README.md)
