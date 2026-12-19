# Does a memory that reads every Kenyon cell prefer the safe twin, and beat Phase A's comparators?

Volume 3 (*Can a Fly Play Chess?*, reasoning), chapters 4 and 5, Phase A preparation. **Status 2026-12-20 04:30:** tuning finished and chose `ETA` 0.3 with rest replays; the development arms are running.

## Result

Not run yet.

## Versions

| Version | Date | Change | Approval |
| --- | --- | --- | --- |
| Rules | 2026-12-20 00:50 | Model version, tuning, arms, measures and branches below, written before any tuning run. | Self-approved by Claude (researcher away) after a focused Science Review (below). |

## Question

The [Phase A pilot](../phase-a-pilot/README.md) found that the Stage B memory, which reads each move as 256 on/off Kenyon cells, learns its taught boards and carries nothing to twin boards from unseen games. A simple learner on all Kenyon cells, given the same feedback, carried the lesson over ([transfer check](../transfer-check/README.md)), and did so far better than on Phase A's control wirings ([control-wiring transfer](../control-wiring-transfer/README.md)). This experiment builds that idea into the memory model itself and runs it, and every Phase A comparator, on development pairs.

## Model version

[stage_b87_dense.py](../../../.codebase/scripts/reasoning/stage_b87_dense.py), version B87. With `CODE=sparse` it is the Stage B memory (`stageB86.py`) unchanged: a short two-lesson run gave identical logs, lesson scores, end scores and code hashes. With `CODE=dense`, two things change:

- **Code:** each move is its graded activity over all 5,177 Kenyon cells, scaled by each cell's mean and spread over every row of the tune and delay boards. There is no per-board centring, which cost the simple learner 0.27 on equal-count pairs.
- **Drive and update:** output-cell drive is the move's activity times the weights, instead of the sum of 256 weight rows. Each update is the move's activity divided by its squared length, times the same output-cell vector as before, masked by the Kenyon-to-output wiring. One update changes the chosen move's drive by the same amount as in the Stage B memory.

Everything else is unchanged: choices from the full legal list by softmax, feedback only on the chosen move (reward a safe capture, punish an unsafe capture or a quiet move, nothing on unknown), lessons, rest replays, delay phase, seeds and records.

## Split of the development pairs

The relationship trace's 428 development pairs (145 games) are split by game with the existing hash (`sha256("fly-discovery-v1:" + game)`, even first byte):

- **Discovery:** 68 games, 200 pairs. Used only to choose settings.
- **Confirmation:** 77 games, 228 pairs. Used only to judge the arms.

## Stage 1: tuning (fly arm only)

Seed 37, landing view, the pilot's settings, `CODE=dense`. Six runs: fast-store step `ETA` 0.1, 0.3 or 1.0, each with rest replays (`SINGLE=0`) or without (`SINGLE=1`). The chosen setting has the highest pair accuracy on discovery pairs. Ties go to the smaller step, then to rest replays. Taught-board safe share and retention (end against right after) are reported for each run.

Tuning outcome, 2026-12-20 04:10. Discovery pairs are 68 games and 200 pairs. Taught-board safe share is the share of taught boards where the memory's top move is a safe capture. The no-feedback memory scores 0.080 on that share.

| `ETA` | Rest replays | Discovery pair accuracy | Taught-board safe share right after | At the end |
| --- | --- | --- | --- | --- |
| 0.1 | yes | 0.397 | 0.105 | 0.098 |
| 0.1 | no | 0.574 | 0.190 | 0.115 |
| **0.3** | **yes** | **0.681** | 0.182 | 0.130 |
| 0.3 | no | 0.505 | 0.270 | 0.095 |
| 1.0 | yes | 0.588 | 0.170 | 0.100 |
| 1.0 | no | 0.564 | 0.287 | 0.078 |

The dense memory barely keeps its taught boards: every run ends between 0.078 and 0.130, against 0.743 for the 256-cell memory in the [pilot](../phase-a-pilot/README.md). Discovery accuracy is not a confirmation result; the branch is judged on confirmation pairs only.

## Stage 2: development arms, chosen setting

All arms use the chosen setting, seed 37 and the same lessons. They are scored on confirmation pairs only.

| Arm | What changes |
| --- | --- |
| Fly | nothing |
| No feedback | `FB=off` |
| Shuffled feedback | `FB=shuffle`, outcomes permuted within each board once |
| Plasticity off | the fly arm's first saved store |
| Eyes straight to Kenyon cells | training and twin caches rebuilt under that wiring (graph seed 1) |
| Shuffled wiring | same, shuffled graph (graph seed 1) |
| Raw-input learner | logistic learner on the gaze eye input, replaying the fly arm's events, step size chosen on discovery pairs from 1e-4, 1e-3 and 1e-2 |

## Measures

- **Pair accuracy:** correct when the move scores strictly higher on the safe board. Ties count as wrong. Averaged within games, then across games.
- **Leads:** fly minus each arm, per game, game-level bootstrap (10,000 resamples, seed 20261219).
- **Also reported:** equal-count pairs, all-legal safe share on twin boards and taught boards, retention (end against right after, as Stage B reports it), and the count reader.

## Branches (fixed before the run)

On confirmation pairs, mirroring Phase A's per-run bar (44 of 60 = 0.733) and margin (6 of 60 = 0.10):

| Branch | Rule | Next step |
| --- | --- | --- |
| Go | Fly accuracy ≥ 0.733, and the lead over every other arm is ≥ 0.10 with a lower limit above 0 | Repeat with seeds 38 and 39, then build new-kind development pairs and test them, then seal the locked pairs. |
| Ahead but short | Lower limit above 0 against every arm, but accuracy < 0.733 or a lead < 0.10 | Diagnose the shortfall on discovery pairs only; any fix is a new version. |
| Not ahead | Against any arm, the lead's lower limit is at or below 0 | Find the first wrong step: compare the fly arm with the simple learner on the same events, then with its own choices. |
| Inconclusive | A scorer code check fails, the sparse-mode check is not reproduced, or an arm fails to run | Fix and rerun. |

**Prediction, written before data:** fly accuracy 0.65–0.75. The memory makes its own choices and has rest replays, so it may land a little below the simple learner's 0.749.

## Focused Science Review

- **Claim at risk:** "a mushroom-body memory reading every Kenyon cell learns a recapture relation that transfers." Settled by the lead over no feedback, shuffled feedback and plasticity off, which share the code and the boards.
- **Selection:** settings are chosen on discovery games only, and all arms are judged on confirmation games. The comparators share the fly's chosen setting, as Phase A requires ("the same rule"), and nothing is tuned for them except the raw learner's step size, which is chosen on discovery pairs as the comparator design says.
- **Wiring comparators:** the control caches were built and checked in the control-wiring transfer check (row counts match; a built row equals the trace row).
- **Biology:** every Kenyon cell is active in this simulation, so a dense code is what the simulated cells give. The 256-cell cut was a modelling choice, not a property of the wiring. This is stated as a new model version, not a discovery about flies.
- **Limits:** one seed, development pairs, familiar kinds only. A Go result leads to more seeds and new kinds before any locked pair is opened.

Verdict: ready to run.

[Reports](../README.md)
