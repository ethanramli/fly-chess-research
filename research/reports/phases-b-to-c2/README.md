# Transfer and combination on development games

Volume 3, chapters 4 and 5. Phases B, C1 and C2. Status 2026-12-24: all 54 runs are scored on development games; no phase meets its cutoffs. Replay, signal swap, reader and ten-times-practice checks are running.

## Result

**Exploratory, never reasoning evidence. None of Phases B, C1 or C2 meets its cutoffs on development games.** The main memory ("Even out" at 0.01) with the fly's wiring scored 30 to 34 of 60 in Phase B, 30 to 34 in C1, and 27 to 33 in C2, below the 44 needed. Every run also missed the group and margin pass scores. Retention failed in C1 seed 39 and C2 seed 38. The unchanged memory did no better, and no wiring passed any phase: all 54 runs fail the overall cutoff.

Main fly runs, memory "Even out" at 0.01. Groups are correct pairs; each B group and each C1 group holds 30 pairs, and each C2 group holds 20. Best other arm is the comparator with the most correct answers in that run; its lead is fly minus that arm, with the 95% lower limit.

| Phase | Seed | Correct | Groups | Retention (lowest) | Best other arm (correct; lead, lower) |
| --- | --- | --- | --- | --- | --- |
| B | 37 | 30 | ordinary 19, new kinds 11 | 1.07 | simple-learner 48 (-18, -26) |
| B | 38 | 33 | ordinary 15, new kinds 18 | 1.03 | simple-learner 48 (-15, -24) |
| B | 39 | 34 | ordinary 21, new kinds 13 | 0.97 | fresh 44 (-10, -18) |
| C1 | 37 | 34 | pin 13, recapture 21 | 0.96 | simple-learner 37 (-3, -12) |
| C1 | 38 | 30 | pin 11, recapture 19 | 1.00 | plasticity-off 35 (-5, -16) |
| C1 | 39 | 30 | pin 9, recapture 21 | 0.84 | only-idea-1 29 (+1, -8) |
| C2 | 37 | 27 | pin 10, recapture 11, value 6 | 0.95 | simple-learner 44 (-17, -26) |
| C2 | 38 | 33 | pin 10, recapture 15, value 8 | 0.69 | without-idea-1 40 (-7, -17) |
| C2 | 39 | 29 | pin 10, recapture 15, value 4 | 0.97 | shuffled 35 (-6, -18) |

- **Pass scores:** the overall cutoff failed in every run. The group cutoffs failed in every run (22 new kinds in B; 22 per idea group in C1; 15 per group in C2). The margin cutoff failed in every run, and the fly's lead over the fixed sum was 7, -2 and 3 in C1 and 8, 5 and 1 in C2. Retention failed once in C1 (0.84) and once in C2 (0.69).
- **The practised task itself failed.** On development pairs the main fly reached only 0.54, 0.46 and 0.58 in B, 0.67, 0.60 and 0.59 in C1, and 0.50, 0.50 and 0.45 in C2. No run reached 0.70 overall. This points to learning, not only transfer.
- **Inputs failed for a test-set fault.** Every run's inputs score fails because the test sets hold pairs whose raw eye inputs are identical: 3 pairs in B, 5 in C1 and 3 in C2. Those pairs cannot be answered by any arm. Counting all of them as correct would still leave the main fly at most at 39 of 60, so no verdict changes. The pair generator needs an equal-input check before a locked set is built.
- **Replay agrees in all 27 checks.** No wrong feedback, no changed answers and no test row in practice. The largest weight gap is 1e-6, and changing cells off the wiring changes nothing.
- **Signal swap.** Swapping all Kenyon cells reversed every live answer in all 27 checks (55 to 57 live pairs each). Main fly: on B seed 37, C1 seeds 37 and 38 no cell type passed the driver rule; B seed 38 had KCg-d (61% of answers reversed, random maximum 47%); B seed 39 had KCapbp-ap2 (54%, 47%) and KCapbp-m (51%, 49%); C1 seed 39 had KCg-d (62%, 44%); C2 had KCab-p in all three seeds (54%, 51% and 56%, random maxima 37%, 44% and 33%).
- **Reader on the same practice moves.** In B the fly Kenyon reader solves 50, 50 and 51 of 60 test pairs where the memory solved 30, 33 and 34; raw eyes solve 48, 49 and 49. In C1 the fly Kenyon reader solves 30 of 60 (raw eyes 41), and in C2 24 (raw eyes 32); none reaches 44.
- **Ten times the practice did not close the gap.** All 27 ten-times runs finished. The main fly scored 37, 34 and 36 of 60 in B, 33, 27 and 29 in C1, and 31, 34 and 25 in C2, still below 44 in every run. Its taught development score stayed between 0.53 and 0.69 in every phase and seed. Practice length is not the limit.
- **Verdict: Does not meet them in B, C1 and C2.** The replay audit agrees, so each phase fails at least one pass score in all three runs. The [other visual routes](../visual-routes/README.md) job now runs.
- [All 54 runs and every lead with its 95% range](leads.csv).

## What this run can and cannot show

Phase A has not passed, so Phases B, C1 and C2 run on development games only. Every result here is **exploratory** and is never evidence of reasoning. If a phase meets every cutoff, the finding is a reason to build a new version and test it on a locked set.

The arms, trial counts, pair groups and cutoffs come from the [protocol](../../../documentation/design/research-goals/transfer-and-combination-protocol-2026-11-03.md). This page adds only what the protocol leaves open. All of it was written before any Phase B, C1 or C2 training.

## Choices the protocol leaves open

| Choice | Value |
| --- | --- |
| Runs | Memory seeds 37, 38 and 39 are runs 1, 2 and 3. Each run uses its own practice order from the protocol. |
| Memories | "Even out" at 0.01 is the main memory. It taught the fly best in the [fix screen](../phase-a-fixes/README.md). The unchanged dense memory is the second. Both are reported; only the main one gives the verdict. |
| Wirings | The fly, eyes connected straight to the Kenyon cells, and shuffled wiring. The two control wirings run every arm. They are extra to the protocol. |
| One trial | The memory sees one board and picks among that task's labelled moves. Feedback covers only the pick. The update rule is the Phase A rule, unchanged. |
| Practice boards | Boards that hold both a good and a bad labelled move, from the taught Phase A games. When a task has fewer than 480, they repeat in a new order. |
| Pin practice | 240 generated twin pairs from training games. Each twin is one trial with one move, so the memory has no choice of move there. |
| Start of C1 and C2 | The untrained memory. A Phase A memory already holds idea 1, which would spoil the arm that must lack it. |
| Filler trials | The same boards with the Kenyon cells relabelled by one fixed random order, and random outcomes. |
| Shuffled feedback | The outcomes of a task are dealt out at random over all its candidate moves, once. |
| Simple learner | Logistic regression on the raw eye input. It replays the full fly's own picks and feedback. The best of three learning rates is kept, by development pairs. |
| Similar-board recall | The answer stored for the most similar raw eye input among the full fly's picks. In Phase B it is run with and without the Phase A picks, and the better one by development pairs is kept. |
| Snapshot | Checkpoint every 96 trials, scored on the development pairs of the ideas that arm was taught. Arms taught nothing real use all the phase's development pairs. |
| Retention in C1 and C2 | Each idea's development count at the snapshot is at least 90% of its highest count at any earlier checkpoint. |
| Retention in B | The Phase A twin pairs, on boards with possible piece counts, keep at least 90% of their earlier count. |
| Ties | A pair with equal scores counts as wrong. |

Test and development pairs come from different games, and one game gives one pair. No pair is on a practice board.

**Difference from the protocol.** The protocol names Eyes v2 as the input. These phases use the landing view, because every Phase A result with the dense memory used it.

## Phase B pairs: three faults fixed

All three faults were found and fixed on 2026-12-24, before any Phase B pair was saved and before any training.

| Fault | Fix |
| --- | --- |
| Some moves were safe only because they gave check: the opponent had to answer the check and could not capture. No practice set teaches that. In a sample from 118 development games, 53 of 111 ordinary pairs were like this. | A safe twin that is attacked and gives check is refused. The practice captures for idea 1 follow the same rule. |
| King-only pairs could not be built. The finder required the two twins to have different attackers, but a king-only pair changes only whether the moved piece is protected. | The finder also accepts an edit that changes only that protection. |
| The search for ordinary pairs could not finish. An ordinary pair has two or more capturers on the unsafe board and none on the safe one. Changing a single square did that only by giving the safe board more of the mover's pieces or fewer of the opponent's. After one such pair the piece-count limit refused every other. | Ordinary pairs now move one piece to another square. Both boards hold exactly the same pieces. The pin practice pairs may move a piece too, because the same limit slowed their search to about one pair every 80 seconds. |

The third fix also removed a mix-up. Before it, an ordinary pair always had the enemy king next to the moved piece, so it tested protection from the king as well. Now all 30 ordinary test pairs have no attacker on the safe board and two on the unsafe board. Only the king-only pairs test protection.

**Audit.** Stockfish and separate geometry code checked every board of the 60 test pairs and 48 development pairs: 216 moves, no mismatch and no wrong label. Over the 60 test pairs, the safe boards hold 2 fewer opponent pieces in total and the same number of the mover's pieces. A second audit covered the 240 pin practice pairs and the development pairs for ideas 1, 2 and 3: 768 moves, no mismatch and no wrong label. No game serves two sets.

The five finished C1 and C2 test sets hold no twin whose move gives check and use no ordinary quiet pairs, so they stay as built. Four of the 428 Phase A screening twins have the first fault.

**Search time.** The Phase B search was stopped twice, at 12:43 and 13:24, with no pair saved. The first restart made it skip kinds that were already full. In a timing check on development games, its early label matched the certified kind for all 41 pairs. The second restart brought the third fix, and the 60 test pairs then took 104 seconds. A third stop, at 13:32, let the pin practice pairs move a piece.

## Verdict rules

| Verdict | Condition |
| --- | --- |
| Meets the cutoffs | The fly with the main memory meets every pass score of that phase in all three runs, and the replay audit agrees. |
| Does not meet them | At least one pass score fails in all three runs. |
| Inconclusive | Anything else. Add seeds 40 and 41 with practice orders 1 and 2, then judge all five runs by the majority. |

The grader checks five pass scores in each run:

1. **Overall:** at least 44 of 60 pairs.
2. **Groups:** the protocol's minimum for each group of pairs.
3. **Margins:** at least 6 pairs over every other arm, with a lower limit above 0.
4. **Retention:** at least 90% kept.
5. **Inputs:** no test input repeats a practice input, and no pair has two equal inputs.

The margins score can fail against a different arm in each run and still count as the same failed score. The report names the closest arm in every run.

For every arm, the report also gives the fly's lead and its 95% range. The [power calculation](../pass-score-power/README.md) shows why: a true lead of 10 points nearly always fails a 60-pair test, so a failed phase is not proof of no effect. This reporting rule was added before any phase score existed, and it changes no verdict.

For a phase that does not meet its cutoffs, these checks run next. Each separates one cause from the others.

| Check | If it holds | If it does not |
| --- | --- | --- |
| The practised task itself reaches 70% on its development pairs | The idea was learned, so the failure is in transfer or combination | The idea was never learned |
| A reader trained on the same practice moves, with every answer shown, solves the test pairs | The brain activity holds the answer; the memory misses it | The practice does not teach what the test needs, or the activity lacks it |
| Ten times the practice closes the gap | Too little practice | Practice is not the limit |
| A control wiring meets the cutoffs where the fly does not | The fly's own wiring is the limit | The task or the memory is the limit for every wiring |

**Which signals drove the choices.** For each test pair, the activity of one group of Kenyon cells is swapped between the two twins and the pair is scored again. A group drives the choice when swapping it alone reverses more than half of the answers, and more than any of 20 random groups of the same size does. A swap of all cells must reverse every answer that is not a tie.

## Files

- Trainer: [phase_trainer.py](../../../.codebase/scripts/reasoning/phase_trainer.py) and [its tests](../../../.codebase/tests/reasoning/test_phase_trainer.py)
- Pair finder: [find-phase-pairs.mjs](../../../.codebase/scripts/data/find-phase-pairs.mjs), checked in the [teacher audit](../checker-audit/README.md) before the three fixes above, and again on the Phase B pairs after them
- Practice labels: [label-phase-trials.mjs](../../../.codebase/scripts/data/label-phase-trials.mjs)
- Grader and verdicts: [grade_phases.mjs](../../../.codebase/scripts/reasoning/grade_phases.mjs) and [phase_verdict.py](../../../.codebase/scripts/reasoning/phase_verdict.py)
- Replay, signal swap and reader: [phase_checks.py](../../../.codebase/scripts/reasoning/phase_checks.py)
- Score check before C1: [Score check for combining two ideas](../c1-score-check/README.md)
- Outputs on this laptop only: `runs/phase-bc-sets-2026-12-24` and `runs/phases-b-to-c2-2026-12-24`
