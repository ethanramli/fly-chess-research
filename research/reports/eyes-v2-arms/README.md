# On Eyes v2, does the dense memory beat every Phase A comparator?

Volume 3 (*Can a Fly Play Chess?*, reasoning), chapters 4 and 5, Phase A preparation. **Status 2026-12-21 01:15:** finished. Branch: Not ahead. Next: the [Phase A stop report](../phase-a-stop/README.md).

## Result

**Not ahead.** On the confirmation pairs (228 pairs, 77 games, 10,000 game-level resamples):

| Arm | Accuracy | Fly's lead (95% range) |
| --- | --- | --- |
| Fly | 0.513 | |
| No feedback | 0.422 | +0.091 (−0.000 to +0.182) |
| Shuffled feedback | 0.426 | +0.087 (+0.013 to +0.160) |
| Plasticity off | 0.422 | +0.091 (−0.000 to +0.182) |
| Eyes straight to Kenyon cells | 0.519 | −0.006 (−0.100 to +0.084) |
| Shuffled wiring | 0.574 | −0.061 (−0.156 to +0.030) |
| Raw-input learner (step 1e-3) | 0.437 | +0.076 (−0.030 to +0.180) |

The prediction held: the fly scored below 0.733. Discovery pairs gave the same order (fly 0.539, shuffled wiring 0.618).

**Also reported (version 2).** Same piece count (44 pairs) and one more opponent piece (180 pairs): fly 0.647 and 0.476, shuffled wiring 0.343 and 0.629, eyes straight to Kenyon cells 0.314 and 0.569, no feedback 0.426 and 0.442, raw-input learner 0.157 and 0.507. No ties. As the rules said, the shuffled wiring scores below 0.5 on equal-count pairs, so part of the gap there comes from the comparator going wrong. Overall, the controls lead by preferring the board with fewer opponent pieces.

Outputs: `runs/eyes-v2-arms-2026-12-20/summary.json` and `split.json` (not tracked).

## Versions

| Version | Date | Change |
| --- | --- | --- |
| 1 | 2026-12-20 | Rules written before the runs. |
| 2 | 2026-12-20 15:14 | Added one also-reported measure, before any arm was scored. Branches unchanged. |

## Why this check

The [rival checks](../rival-checks/README.md) left one rival open. On Eyes v2, a learner given the fly memory's events reads the fly's Kenyon cells at 0.588 on discovery pairs and the shuffled wiring's at 0.333, a lead of 0.255. Their fixed rule says to run every Phase A arm of the [dense memory](../dense-memory/README.md) on Eyes v2. The reasoning plan keeps Eyes v2 as the reference view for Phase A.

## Arms

All arms use memory version B87 with the setting chosen in the dense memory test (`ETA` 0.3 with rest replays), seed 37, the Eyes v2 training boards (`boards-train-1201-1600`) and the same lessons. The setting is not tuned again.

| Arm | What changes |
| --- | --- |
| Fly | nothing (the [rival checks](../rival-checks/README.md) Eyes v2 fly arm, same version, setting and seed) |
| No feedback | `FB=off` |
| Shuffled feedback | `FB=shuffle` |
| Plasticity off | the fly arm's first saved store |
| Eyes straight to Kenyon cells | Eyes v2 training and twin caches rebuilt under that wiring (graph seed 1) |
| Shuffled wiring | Eyes v2 caches under the shuffled wiring (graph seed 1, built in the rival checks) |
| Raw-input learner | logistic learner on the Eyes v2 eye input, replaying the fly arm's events, step size chosen on discovery pairs from 1e-4, 1e-3 and 1e-2 |

Each arm's store is scored on the Eyes v2 twin boards with `score_twin_pairs.py`. The judge (`judge_split.py`) uses the **confirmation pairs** (228 pairs, 77 games), 10,000 game-level resamples and seed 20261219, as in the dense memory test. Those pairs were used once already, for the landing-square version, so this is development evidence. The locked pairs are still not built.

A new job starts only while at least 3.6 GiB of memory is available, so the run keeps 3 GB free.

## Branches (fixed before the runs)

| Branch | Rule | Next step |
| --- | --- | --- |
| Go | Fly accuracy ≥ 0.733, and the lead over every other arm is ≥ 0.10 with a lower limit above 0 | Repeat with seeds 38 and 39 on Eyes v2, then new-kind development pairs, then seal the locked pairs. |
| Ahead but short | Lower limit above 0 against every arm, but accuracy < 0.733 or a lead < 0.10 | Phase A still fails on its own bar in this view. Record it in the stop report as the one view where the fly leads the shuffled wiring. |
| Not ahead | Against any arm, the lead's lower limit is at or below 0 | The view rival is ruled out. Write the stop report. |
| Inconclusive | A scorer code check fails or an arm fails to run | Fix and rerun. |

**Also reported (version 2), not a branch:** each arm's confirmation accuracy split by the unsafe twin's extra opponent pieces (0 or 1). On discovery pairs, the online learner on the shuffled wiring's Eyes v2 cells scores 0.342 on equal-count pairs and 0.329 on pairs where the unsafe twin has one more opponent piece. So a piece-count feature does not explain its below-chance score. In the landing-square view, the fly and the shuffled wiring score alike on both kinds (0.895 and 0.921 on equal count, 0.722 and 0.715 with one more piece). If an Eyes v2 memory arm on the shuffled wiring also scores below 0.5, the fly's lead over it comes from the comparator going wrong, and the report says so beside the branch.

**Prediction, written before data:** the fly arm scores below 0.733. The learner on its events reached only 0.588 on discovery pairs, and the memory has scored below the learner every time so far.

## Focused Science Review

- **Fairness:** the same version, setting, seed, lessons, scorer and judge for every arm. Both wiring controls use graph seed 1, as Phase A fixes.
- **No tuning to the view:** the setting comes from the landing-square tuning and is not refit on Eyes v2.
- **Warning carried forward:** the shuffled wiring's far-below-chance learner score may come from a feature the events teach with the wrong sign. The memory arms test whether that carries over to the memories themselves.
- **Limits:** one seed, development pairs, familiar kinds only.

Verdict: ready to run.

[Reports](../README.md)
