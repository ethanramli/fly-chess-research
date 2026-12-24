# Reader ceiling

Volume 3, chapters 4 and 5. Phase A, step 3. Status 2026-12-24: done. Verdict: no lead is possible.

## Result

**No lead is possible.** Across all 16 settings (two views, two readers, four training sizes), the fly's best reader never matched any control wiring, let alone led it by 0.10. In every setting all four controls scored higher than the fly, and the 95% upper limit of the fly's lead over every control was below zero (the highest was -0.037).

| Pair set | Noise | Settings | Fly accuracy | Control accuracy | Fly lead, estimate (range) | 95% upper limit |
| --- | --- | --- | --- | --- | --- | --- |
| All 1,583 pairs | No | 16 | 0.700 to 0.849 | 0.801 to 0.963 | -0.145 to -0.058 | -0.123 to -0.037 |
| All 1,583 pairs | 1% | 4 | 0.765 to 0.782 | 0.839 to 0.960 | -0.179 to -0.058 | -0.152 to -0.021 |
| Equal-count pairs | No | 16 | 0.518 to 0.770 | 0.622 to 0.931 | -0.338 to -0.076 | -0.284 to -0.036 |
| Equal-count pairs | 1% | 4 | 0.447 to 0.582 | 0.816 to 0.962 | -0.475 to -0.276 | -0.403 to -0.202 |

- **Both views show the loss.** On the landing view the fly's best accuracy is 0.803, against 0.895 for eyes straight to the Kenyon cells and 0.892 for the shuffled wirings. On Eyes v2 its best is 0.849, against 0.961 and 0.955.
- **The answer is present earlier.** Raw eye input reaches 0.798 to 0.944 in the same settings, above the fly's Kenyon cells.
- **The noise check does not rescue a lead.** At full size the fly remains behind every control with 1% noise; the upper limits stay negative.
- **No lead means a memory change cannot create the Phase A lead.** The route goes to step 4, [other visual routes](../visual-routes/README.md). This confirms the first prediction in the [code collapse](../code-collapse/README.md) report.

## Science Review

- **Supported sentence.** On 1,583 twin pairs from 340 games, neither a linear nor a Gaussian-kernel ridge reader on the fly's Kenyon cells matches the same reader on eyes-straight or shuffled wiring in either view, with or without 1% noise.
- **Strongest rival.** The ceiling covers only these two readers and the chosen penalties and kernel widths. A different kind of reader could do better, though the gap is wide on every setting.
- **What this does not show.** It does not test the fly's memory circuit, only readers given every correct label. It also uses development and training pairs only; no locked pair was touched.

## Question

How well can any simple reader tell a safe capture from its unsafe twin, using only the Kenyon cells? If the best reader on the fly's cells cannot lead the best reader on control cells by 0.10, changing the memory cannot create the lead Phase A needs. Phase A asks for 6 more correct pairs out of 60, which is 0.10.

## Rules (written before the run)

**Boards.** The spent development and training twin pairs, 1,889 in all from 343 games: 428 pairs from the [pilot](../phase-a-pilot/README.md), 339 from the [relationship trace](../relationship-trace/README.md) and 1,122 from the [equal-count check](../equal-count-check/README.md). No fresh pair and no locked game is used. Exact repeats are removed. Pairs with more pieces than a real game allows are removed too, such as eight pawns and three rooks on one side. That leaves 1,583 pairs from 340 games.

**Inputs.** Kenyon-cell activity for the capture on each board, from five wirings: the fly, eyes straight to the Kenyon cells, and shuffled wiring with graph seeds 1, 2 and 3. Each wiring is run in the landing-square view and in Eyes v2. The raw eye input is read too, for reference.

**Readers.** A linear ridge reader and a nonlinear ridge reader with a Gaussian kernel. Both learn from the correct labels of the training pairs, which no fly memory ever gets. The labels stay inside this test and never reach the move policy.

**Scoring.** Five folds, split by game. The penalty and kernel width are chosen by three inner folds of the training games. A pair counts as correct only when the safe board scores strictly higher, so a tie is wrong. Accuracy is averaged within each game, then over games. Differences use a bootstrap over games with 10,000 resamples and seed 20261103.

**Training sizes.** One eighth, one quarter, one half and all of the training games. The smaller sizes are averaged over three draws.

**Noise check.** The full-size readers are repeated with random noise of 1% of each cell's spread. A real cell cannot hold a difference finer than that, so a lead that needs exact decimals does not count.

| Verdict | Condition | Next step |
| --- | --- | --- |
| A lead is possible | In one view, with one reader and one training size, the fly leads all four controls by at least 0.10, each with a 95% lower limit above 0. At full size it must also hold with noise. | Build a memory that works like that reader, then test it on fresh pairs. There are 16 settings, so one win could be luck. |
| No lead is possible | In all 16 settings, the 95% upper limit of the fly's lead over at least one control is below 0.10. | Go to step 4: another visual route or readout. |
| Inconclusive | Anything else. | Add the fresh development pairs and rerun once. |

**Precision.** With 340 games and a spread of about 0.45 per game in the difference, the 95% range is about 0.05 either side. A true lead of 0.10 would show a lower limit near 0.05.

**Also reported.** The same table on pairs whose two boards hold the same number of opponent pieces. Counting pieces cannot solve those pairs. They do not change the verdict.

**What this cannot show.** The ceiling covers these two readers. A different kind of reader could do better.

**Change before any result.** The impossible-piece rule was added on 2026-12-24 at 09:46, after the [checker audit](../checker-audit/README.md) found such boards. The run had only listed its boards by then. No Kenyon-cell activity had been built and no reader had been scored.

## How to run it

The reader is [`reader_ceiling.py`](../../../.codebase/scripts/reasoning/reader_ceiling.py). The caches come from [`build_control_cache.mjs`](../../../.codebase/scripts/reasoning/build_control_cache.mjs), where `--control none` keeps the fly's own wiring. `--routes` also saves the cells that [step 4](../visual-routes/README.md) reads, without changing the Kenyon cells. Outputs are saved in `runs/reader-ceiling-2026-12-24` on the laptop.

## Versions

| Version | Date | Change |
| --- | --- | --- |
| 1 | 2026-12-24 | First and only run. |
