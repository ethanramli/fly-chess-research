# Does a memory that reads every Kenyon cell prefer the safe twin, and beat Phase A's comparators?

Volume 3 (*Can a Fly Play Chess?*, reasoning), chapters 4 and 5, Phase A preparation. **Status 2026-12-20 08:25:** branch Not ahead. The first-wrong-step check found no fly edge in the Kenyon code against the shuffled wiring; the [threshold check](../threshold-check/README.md) is next.

## Result

**Not ahead.** On the 228 confirmation pairs from 77 games, the dense memory picked the safe twin in 0.688 of pairs. It learned: no feedback and plasticity off scored 0.485, and shuffled feedback 0.355. The leads are 0.203 [0.117, 0.290] and 0.333 [0.238, 0.424]. But the same memory on Phase A's control wirings did as well: 0.688 with the eyes wired straight to the Kenyon cells (lead 0.000 [−0.061, +0.061]) and 0.699 on the shuffled wiring (lead −0.011 [−0.074, +0.050]). The raw-input learner reached 0.725 (lead −0.037 [−0.108, +0.035]). The fly arm is also under the 0.733 bar. The prediction, 0.65–0.75, held.

| Arm | All pairs | Equal-count pairs (44, 34 games) | Taught-board safe share | Twin-board safe share |
| --- | --- | --- | --- | --- |
| Fly | 0.688 | 0.740 | 0.130 | 0.154 |
| No feedback | 0.485 | 0.191 | 0.080 | 0.055 |
| Shuffled feedback | 0.355 | 0.436 | 0.077 | 0.051 |
| Plasticity off | 0.485 | 0.191 | 0.080 | 0.055 |
| Eyes straight to Kenyon cells | 0.688 | 0.897 | 0.875 | 0.473 |
| Shuffled wiring | 0.699 | 0.868 | 0.940 | 0.507 |
| Raw-input learner, step 1e-2 | 0.725 | 0.858 | | |
| Count reader | 0.784 | | | |

Twin-board numbers are over all development twin boards; pair numbers are confirmation games only. Every arm ties on 20 to 22 pairs, which count as wrong.

The control-wiring memories keep their taught boards (0.875 and 0.940) and choose safe captures in a third of their teaching events (0.329 and 0.352). The fly memory keeps 0.130 and chooses safe captures in 0.068 of its events, about the 0.04 of shuffled feedback. The fly memory transfers to twins without learning to choose well on the boards it is taught.

Run: `runs/dense-memory-2026-12-20` (`summary.json`, `records.jsonl`, `extras.json`). The shuffled-wiring arm was stopped at lesson 14 when free memory fell under 3 GB, and rerun alone from the start with the same settings (`resume.py`); no rule changed.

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

## First wrong step (rules written 2026-12-20 08:15, before the check)

The Not-ahead branch says to compare the fly arm with the simple learner on the same events, then with its own choices. The simple learner is the dense logistic learner of the [transfer check](../transfer-check/README.md) (`raw_learner.py --width 5177`). Each run replays one arm's unskipped teaching events once, in order, and is scored on **discovery pairs only** (200 pairs, 68 games). The step size is chosen on discovery pairs from 1e-4, 1e-3 and 1e-2 for each input.

| Run | Events from | Kenyon cells from |
| --- | --- | --- |
| 1 | fly memory | fly wiring |
| 2 | eyes-straight memory | eyes-straight wiring |
| 3 | shuffled-wiring memory | shuffled wiring |
| 4, 5 | fly memory | each control wiring |
| 6 | eyes-straight memory | fly wiring |

Readings, fixed now. The memory's discovery accuracy is 0.681 for the fly.

- **Learning rule loses the fly's edge:** run 1 beats runs 4 and 5 by 0.10 or more, and beats the fly memory by 0.05 or more. The next version changes how the memory learns.
- **Choices hold it back:** run 6 beats run 1 by 0.05 or more. The fly code reads better when the memory chooses well, so the next version changes how the memory explores or chooses, still under the restart plan's feedback rules.
- **No fly edge in the code:** run 1 is within 0.05 of runs 2 and 3. A better memory on this code would not lead the control wirings; the next step is a new angle on the input or the code.

More than one reading can hold. Confirmation pairs are not used again for this check.

## Focused Science Review

- **Claim at risk:** "a mushroom-body memory reading every Kenyon cell learns a recapture relation that transfers." Settled by the lead over no feedback, shuffled feedback and plasticity off, which share the code and the boards.
- **Selection:** settings are chosen on discovery games only, and all arms are judged on confirmation games. The comparators share the fly's chosen setting, as Phase A requires ("the same rule"), and nothing is tuned for them except the raw learner's step size, which is chosen on discovery pairs as the comparator design says.
- **Wiring comparators:** the control caches were built and checked in the control-wiring transfer check (row counts match; a built row equals the trace row).
- **Biology:** every Kenyon cell is active in this simulation, so a dense code is what the simulated cells give. The 256-cell cut was a modelling choice, not a property of the wiring. This is stated as a new model version, not a discovery about flies.
- **Limits:** one seed, development pairs, familiar kinds only. A Go result leads to more seeds and new kinds before any locked pair is opened.

Verdict: ready to run.

## First wrong step: outcome

None of the three fixed readings held. Discovery pairs, best step size per run:

| Run | Events from | Kenyon cells from | Step | Discovery accuracy |
| --- | --- | --- | --- | --- |
| 1 | fly memory | fly wiring | 1e-2 | 0.750 |
| 2 | eyes-straight memory | eyes-straight wiring | 1e-3 | 0.667 |
| 3 | shuffled-wiring memory | shuffled wiring | 1e-3 | 0.779 |
| 4 | fly memory | eyes-straight wiring | 1e-3 | 0.632 |
| 5 | fly memory | shuffled wiring | 1e-2 | 0.745 |
| 6 | eyes-straight memory | fly wiring | 1e-4 | 0.725 |

- **The memory rule costs about 0.07:** on the same events, the simple learner reading the fly's cells scores 0.750 against the memory's 0.681.
- **The fly's Kenyon code has no edge over the shuffled wiring:** with identical events, 0.750 against 0.745. It leads the eyes-straight wiring by 0.118.
- **The memory's own choices do not hold it back:** the fly code read with the eyes-straight memory's better-chosen events scores 0.725, not more.

The earlier [control-wiring transfer](../control-wiring-transfer/README.md) found a lead of 0.17 over the shuffled wiring, with the pilot memory's events and one fixed step size, 1e-3. Here, at that step, the fly leads by 0.039 (0.740 against 0.701). With the step chosen per input, the lead is 0.005. So the Phase A bar of a 0.10 lead over the shuffled wiring cannot be met by improving the memory alone. Output: `runs/dense-memory-2026-12-20/diag/summary.json`.

## Result Science Review

- **Claim settled:** the dense memory learns a preference that transfers to twin boards (lead over no feedback 0.203, lower limit 0.117). The claim that the fly's wiring is needed is not supported: both control wirings match it.
- **Validity:** all arms share the setting, seed, lessons and scorer. Plasticity off equals no feedback exactly, as expected when the first store is the untouched start. The shuffled-wiring rerun used the same seed and settings; the stopped copy left no saved store.
- **Rival reading:** the controls may win on choices rather than on code. Their memories keep taught boards and choose safe captures far more often, so they also get more reward events. The first-wrong-step check separates these.
- **Limits:** one seed, development pairs, and confirmation pairs are now spent for this version. A later version is judged on discovery and confirmation again only as development evidence; the locked pairs stay sealed.

Verdict: Not ahead, as the fixed rule says. Proceed to the first-wrong-step check.

[Reports](../README.md)
