# Transfer and combination on development games

Volume 3, chapters 4 and 5. Phases B, C1 and C2. Status 2026-12-24: rules written, test sets being built, no fly trained yet.

## Result

Not run yet.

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

## Phase B pairs: two faults fixed

Both faults were found and fixed on 2026-12-24, before the Phase B pairs were built and before any training.

| Fault | Fix |
| --- | --- |
| Some moves were safe only because they gave check: the opponent had to answer the check and could not capture. No practice set teaches that. In a sample from 118 development games, 53 of 111 ordinary pairs were like this. | A safe twin that is attacked and gives check is refused. The practice captures for idea 1 follow the same rule. |
| King-only pairs could not be built. The finder required the two twins to have different attackers, but a king-only pair changes only whether the moved piece is protected. | The finder also accepts an edit that changes only that protection. |

The five finished C1 and C2 test sets hold no twin whose move gives check, so they stay as built. Four of the 428 Phase A screening twins have the first fault.

**A faster search.** On 2026-12-24 at 12:43 the search for the Phase B pairs was stopped after 40 minutes, before it had written any pair. It had been certifying pairs of kinds that were already full and then dropping them. The new version works out the kind from the board first and skips the full kinds. In a timing check on development games, its early label matched the certified kind for all 41 pairs. The rules for a valid pair did not change.

**A limit that remains.** The protocol's ordinary pairs have two or more capturers on the unsafe board. One edit adds at most one attacker, so the safe board always keeps one, and it can only be the enemy king, which may not take a protected piece. In practice, every safe quiet move lands on a square nobody attacks. Ordinary pairs therefore also test protection from the king, and so do king-only pairs. The report gives the score of each kind separately. A low ordinary score alone does not show that idea 1 failed to transfer.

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
- Pair finder: [find-phase-pairs.mjs](../../../.codebase/scripts/data/find-phase-pairs.mjs), checked in the [teacher audit](../checker-audit/README.md) before the two fixes above
- Practice labels: [label-phase-trials.mjs](../../../.codebase/scripts/data/label-phase-trials.mjs)
- Grader and verdicts: [grade_phases.mjs](../../../.codebase/scripts/reasoning/grade_phases.mjs) and [phase_verdict.py](../../../.codebase/scripts/reasoning/phase_verdict.py)
- Replay, signal swap and reader: [phase_checks.py](../../../.codebase/scripts/reasoning/phase_checks.py)
- Score check before C1: [Score check for combining two ideas](../c1-score-check/README.md)
- Outputs on this laptop only: `runs/phase-bc-sets-2026-12-24` and `runs/phases-b-to-c2-2026-12-24`
