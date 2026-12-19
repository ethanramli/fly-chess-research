# Does the trained memory prefer the safe twin?

Volume 3 (*Can a Fly Play Chess?*, reasoning), chapters 4 and 5, Phase A preparation. **Status 2026-12-19 23:00:** done. Branch **No learning**: the trained memory prefers the safe twin no more often than the untrained one, and below chance.

## Result

The branch is **No learning**. With the landing view, the trained memory picks the safe twin in 0.420 of pairs, against 0.423 without feedback. Its lead is −0.003 [−0.067, +0.059]. None of the inconclusive conditions holds: there are 145 development games with pairs, the scorer rebuilt all 400 taught boards' codes exactly, and the Eyes v2 rerun matched the retest line for line. The prediction (0.60–0.70) was wrong.

| Arm | Pair accuracy | Pairs with tied scores | Safe share, twin boards | Safe share, taught boards |
| --- | --- | --- | --- | --- |
| Fly, landing view | 0.420 | 52 of 428 | 0.083 | 0.743 |
| No feedback | 0.423 | 52 of 428 | 0.066 | 0.075 |
| Plasticity off | 0.423 | 52 of 428 | 0.066 | 0.075 |
| Fly, Eyes v2 | 0.402 | 130 of 428 | 0.121 | 0.815 |
| Shuffled feedback (reported only) | 0.441 | 52 of 428 | 0.043 | 0.050 |

Count reader: 0.784 per game. Leads of the landing arm, game bootstrap: over no feedback −0.003 [−0.067, +0.059]; over plasticity off the same, since the two stores are identical; over Eyes v2 +0.017 [−0.046, +0.083]; over shuffled feedback −0.022 [−0.083, +0.039].

- **The memory learns its taught boards and nothing carries over.** On its own taught boards, feedback lifts the safe share of the top-scoring moves from 0.075 to 0.743 (Eyes v2: 0.815). On the twin boards, from unseen games, it moves from 0.066 to 0.083.
- **Below chance comes from ties and the board's own centring.** In 52 pairs (12%) the move gets the same score on both boards, and ties count as wrong. On the rest the memory is at chance. The untrained memory shows the same below-chance score, so it is not learned.
- **Eyes v2 ties more often** (30% of pairs). A likely reason, not tested here: in Eyes v2 the edited square looks the same in every move's input, so centring over the board's moves removes most of it.
- **Rival explanations:** the code check rules out a mismatch between the scorer's codes and the trained memory's codes. The counting shortcut is moot, because the memory is not even at the count reader's level.

Next step, from the branch table: diagnose the first wrong step. The [relationship trace](../relationship-trace/README.md) and the [Kenyon shrink](../kenyon-shrink/README.md) check had already found that the real wiring blurs a one-square edit and that the 256-cell code then often ties. The [transfer check](../transfer-check/README.md) asks whether a simple learner given the same feedback can transfer from the eye or from the Kenyon cells.

Outputs: `runs/phase-a-pilot-2026-12-19/score-*.json`, `compare-landing-vs-*.json` and `manifest.json` (untracked).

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

## Science Review (focused, of the result)

- **Branch read correctly:** the lead's lower limit (−0.067) is at or below 0, so the branch is No learning. The inconclusive checks all pass.
- **Not a pipeline fault:** the same scorer finds the learned effect on the taught boards (0.075 to 0.743), so it can see learning where learning exists.
- **What it supports:** "on development twin pairs, the Stage B memory trained with checked feedback does not prefer the safe twin; it learns its taught boards without transfer." It is one seed, which is enough for a null this flat, because more seeds cannot raise the safe-twin rate above the untrained memory's.

Verdict: the result stands as stated.

## Files

- Run folder: `runs/phase-a-pilot-2026-12-19/` (manifest, outputs; not tracked).
- Scorer: [score_twin_pairs.py](../../../.codebase/scripts/reasoning/score_twin_pairs.py).
- Twin boards: [build-twin-boards.mjs](../../../.codebase/scripts/neural-learning/build-twin-boards.mjs).
- Arms: one copy of the pinned `stageB86.py` per arm, run by `run_arm.py` in the run folder with the retest env plus the arm's own settings.

[Reports](../README.md)
