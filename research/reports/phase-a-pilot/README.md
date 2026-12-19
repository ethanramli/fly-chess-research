# Does the trained memory prefer the safe twin?

Volume 3 (*Can a Fly Play Chess?*, reasoning), chapters 4 and 5, Phase A preparation. **Status 2026-12-19 17:25:** rules self-approved and the scorer is built. The arms start once the landing-view training cache is merged; the twin boards follow the rebuilt development pairs.

## Result

Not run yet.

## Versions

| Version | Date | Change | Approval |
| --- | --- | --- | --- |
| Rules | 2026-12-19 | Arms, measures, cutoffs and branches below. | Self-approved by Claude (researcher away) after a focused Science Review (below). |
| Shared pairs | 2026-12-19 17:50 | Uses the relationship trace's rebuilt development pairs (at most 3 per game, legal boards only) instead of every pair from all 300 games. Changed before any data. | Self-approved by Claude. |
| Shuffled arm | 2026-12-19 20:12 | With feedback off, `stageB86.py` never changes the store, so the no-feedback store equals the untrained one (largest weight change 0). A shuffled-feedback landing arm (`FB=shuffle`: each board's outcomes permuted across its moves once) was added before any pair was scored. It is reported beside the branches and does not change them. | Self-approved by Claude. |

## Question

Phase A asks the fly to score a capture higher on the board where it is safe than on its twin, where the opponent can capture back ([restart plan](../../../documentation/design/research-goals/restart-plan-2026-10-30.md)). Before building the remaining comparators and sealing 60 locked pairs, this pilot asks the same question on development games: does the memory from the [Stage B retest](../sparse-consolidating-memory/README.md), trained with checked feedback, prefer the safe twin, and by more than the same memory trained without feedback?

This is a development check. It chooses the next step and catches pipeline faults. It makes no Phase A claim.

## Arms

All arms use the Stage B retest settings (`retest86b-manifest.json` env), seed 37, the training boards `boards-train-1201-1600`, and save the slow store after every lesson. A copy of `stageB86.py` with the same hash runs in the run folder, so the retest outputs stay untouched.

| Arm | View | Feedback |
| --- | --- | --- |
| Fly, landing view | landing-square 8 by 8 window | checked feedback |
| Fly, landing view, no feedback | same | off |
| Fly, Eyes v2 | Eyes v2 | checked feedback |
| Plasticity off | landing view | none: the first saved store, before any lesson |
| Fly, landing view, shuffled feedback (added 20:12, reported only) | landing view | outcomes permuted within each board |

The Eyes v2 arm also reruns the retest seed 37. Its lesson scores must match the saved retest output exactly; otherwise the run is a pipeline fault.

## Measures

- **Twin pairs.** The relationship trace's development pairs: capture twin pairs from `games-development-1-300`, at most 3 per game, from two consecutive generator runs (two hours, then 90 minutes from the next game), with illegal boards rejected. Each pair is built into two boards with every legal move, its certificate and the Kenyon-cell rows for the arm's view (`build-twin-boards.mjs`). The memory is frozen.
- **Pair score.** A pair is correct when the move scores strictly higher on the safe board. Ties count as wrong. Accuracy is averaged within a game, then across games.
- **All-legal choice.** On each twin board with at least one safe and one unsafe move, the fraction of safe moves among the top-scoring moves. The same on the retest's own test boards.
- **Count reader.** Picks the board with fewer opponent pieces. Reported beside every arm.
- **Uncertainty.** Game-level bootstrap, 10,000 resamples, seed 20261219, on the per-game difference between the landing-view arm and each other arm.

## Cutoffs and branches

The cutoffs mirror Phase A's per-run bar (44 of 60 = 0.733) and margin (6 of 60 = 0.10).

| Branch | Rule | Next step |
| --- | --- | --- |
| Go | Landing-view accuracy ≥ 0.733, lead over no feedback ≥ 0.10 with a positive lower bound | Build the remaining comparators and the new-kind pairs; run seeds 38 and 39. |
| Weak | Lead over no feedback has a positive lower bound, but accuracy < 0.733 or lead < 0.10 | Diagnose with the [relationship trace](../relationship-trace/README.md): find the first stage that loses the difference, then try a new version with matched controls. |
| No learning | Lead over no feedback ≤ 0, or its lower bound ≤ 0 | Diagnose the first wrong step: twin codes, the training-set z-scores, then the learned scores on the retest's own test boards. |
| Inconclusive | Fewer than 60 development games with pairs, the scorer's code check fails, or the Eyes v2 rerun differs from the retest | Fix the fault and rerun. |

**Prediction, written before data.** An outside reader picked a safe capture 74% of the time from Kenyon cells with the landing view ([unseen-board reading](../unseen-board-reading/README.md)). The memory reads Kenyon cells only through its output cells, so landing-view accuracy should fall between 0.60 and 0.70, which is the weak branch.

## Focused Science Review

- **Claim at risk.** "Checked feedback makes the memory prefer the safe twin." Settled by the lead over the no-feedback arm, which shares the view, the code and the training boards.
- **Rival 1: a piece-count shortcut.** The unsafe twin often holds one more opponent piece. The count reader is reported; if it scores at least as high as the landing-view arm, the result is labelled "consistent with counting".
- **Rival 2: board-centring.** Each board's codes are centred over its own moves, and the edit changes other moves too. The no-feedback and plasticity-off arms carry the same centring, so the lead removes it.
- **Rival 3: leakage.** Development and training games come from disjoint split buckets. No training board shares a game with a twin pair.
- **Rival 4: a lucky checkpoint.** Only the final store is scored. Choosing among saved stores happens later, on development data only.
- **Limit.** One seed. A go result is repeated on seeds 38 and 39 before any comparator work is trusted.

## Files

- Run folder: `runs/phase-a-pilot-2026-12-19/` (manifest, outputs; not tracked).
- Scorer: [score_twin_pairs.py](../../../.codebase/scripts/reasoning/score_twin_pairs.py).
- Twin boards: [build-twin-boards.mjs](../../../.codebase/scripts/neural-learning/build-twin-boards.mjs).
- Arms: one copy of the pinned `stageB86.py` per arm, run by `run_arm.py` in the run folder with the retest env plus the arm's own settings.

[Reports](../README.md)
