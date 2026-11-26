Volume 3, *Reasoning*. Does the fly's wiring help the model choose moves on unfamiliar chess boards?

# Proposed study for eLife

Can a record of past lessons help the model find a safe capture, one the opponent cannot legally take back? Give each learner the same number of lessons and the same way to use them. One finds similar past moves using signals from the fly's wiring. The other learners use board pictures or other signals. A lead for the first learner on games saved for testing would support a benefit from the wiring on this task.

The researcher allowed a separate software memory for Volume 3 on November 1. The November 2 study proposal still needs approval of the task, controls and cutoffs. Registration and permission to run follow that decision. [November 1 authorization](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/project/decision_log.md#L1715) · [Scope report](../../../research/reports/elife-scope/README.md) · [Original proposal](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/design/research-goals/elife-prospective-protocol-2026-11-02.md)

## Candidate and controls

Show the board after each candidate move, using grayscale pieces and marks on the starting and ending squares. Supply the legal move list. Keep the picture rules, neural computation and internal memory fixed. The verifier keeps the full game history and legal rights. Before sealing the test, reject any two positions that look identical to the model but require different answers. [Eye renderer](../chess-input/eyes.md) · [Restart input rules](restart-plan-2026-10-30.md)

Compare with the fly model alone and with a store that can recall only exact matches. Then compare the same closest-lesson rule using different ways to represent moves. Keep practice and resources equal for all comparisons.

<details>
<summary>How to store lessons and match the comparisons</summary>

The proposed learner averages the verified outcomes of the closest past moves. Exact recall gives no answer for a new input unless it shares a stored key. Test any hand-written combination rule separately, including what it can do alone.

For closest-lesson recall, use the final activity of 5,177 Kenyon cells. Record five mushroom-body output means as the secondary representation. Copy at most 128 lessons using four-byte floats. Normalize each feature by its training root mean square, with a fixed positive floor. Use straight-line distance to find the three closest lessons with verified outcomes. Average their outcomes, using all available lessons if fewer than three. Return unknown on an empty store.

Keep the latest verified duplicate. When full, evict the least recently updated entry. Reading never changes the store. Record collisions, exact hits and distance from training inputs separately. In development only, compare 1, 3 and 5 neighbors, capacities 32 and 128, and full features against a fixed 64-dimensional random projection. Freeze the settings before opening the sealed test.

Match board order, opportunities to choose, feedback timing, computation and memory capacity. Compare correct feedback, no feedback, matched shuffled feedback and disabled writes. Use the same recall rule on raw eyes, random features, direct Kenyon-cell input and shuffled wiring that matches edge counts, signs and weight distributions. Check that at least three development rewires carry a signal. Keep the restart comparators for the restart test. Replaying the same lessons can isolate the effect of the representation. To credit one pathway, also measure what happens when it is interrupted and restored.

</details>

## Sequence and cutoffs

1. Choose the eye check or the test with separate software memory before collecting data. Check the software on small examples first.
2. Teach the learner to choose a safe capture. Save all legal move scores before it chooses, verify the chosen move and deliver feedback afterward. Use different games to choose the setup and to confirm the result.
3. Compare prior learning, fresh initialization and prior shuffled feedback on a new task after equal practice. Use the existing Phase B gates when following the transfer design. An engineered version needs its own approved comparison.
4. Teach two concepts separately before testing untaught combinations. The researcher's goal is “many unrelated concepts”. Two concepts give a first test. Equalize practice with neutral exposures. Compare every single-concept arm, fresh and shuffled learners, exact lookup and the same controller on alternative representations. Independently verify that each concept is needed in each included problem.

<details>
<summary>Software checks and cutoffs from the existing protocols</summary>

Check that identical inputs cannot imply different answers, verified outcomes belong to the recorded moves, score order stays fixed, missing inputs stop the run, and saved state restores exactly. The existing protocols keep their cutoffs. The proposed test with separate software memory needs its own approved cutoffs.

A twin pair is two boards where the same move has opposite correct answers. Count a pair as correct when the learner scores the move higher on the safe board. To check retention, score the earlier task again after new lessons and compare with its previous score.

| Existing protocol | Cutoff where that protocol applies |
| --- | --- |
| Restart, single relation | In all three runs, require at least 44/60 pairs overall and 22/30 on new kinds, at least six more correct pairs than every comparator, and more all-legal safe choices than each comparator. Require positive 95% lower bounds from resampling whole games, at most 10% retention loss and a passed independent audit. [Restart gates](restart-plan-2026-10-30.md#training-transfer-and-combinations) |
| Transfer design, Phase B | In all three runs, require at least 44/60 overall, 22/30 on new kinds and six more correct pairs than each comparison with a positive bootstrap lower bound. Require at most 10% retention loss and a passed audit. [Transfer protocol](transfer-and-combination-protocol-2026-11-03.md) |

Resampling whole games keeps positions from the same game together when estimating how certain the lead is.

</details>

## Proposed analysis and run limits

<details>
<summary>Analysis, runtime, recovery and storage settings</summary>

The proposal calls for 10,000 resamples grouped by game, 95% intervals, three development seeds and three fresh confirmation seeds. Report each seed and keep the chance of any false positive across the comparisons at .05, while retaining the original individual gates. Use development data to choose precision and budget. Stop if that budget cannot distinguish the proposed effect. Record ties, unknown outcomes, choices, what the learner does when a similar board has the opposite outcome, how much earlier learning it keeps, and the audit separately.

Each proposed serial job has a 5,400-second ceiling, 256 MiB Node heap, 2,048 MiB RSS, 256 MiB free memory and 0.5 CPU duty. Use sparse arrays and streamed receipts. Write both memory states, the cursor, random state and pending receipt before acknowledgment. On mismatch, unexpected writes or exceeded resource limits, stop and save the incomplete record. Exact commands and pins belong in the future approved registration. No registration exists for this study.

Choose the neighbor count (1/3/5) and capacity (32/128) once on validation data. Count every tried configuration. A store of 128 rows with 5,177 four-byte values per row would use about 2.53 MiB. The 128 × 5,543 raw-eye alternative would use about 2.71 MiB. Both estimates cover the values alone. [Original proposal](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/design/research-goals/elife-prospective-protocol-2026-11-02.md#L94)

</details>
