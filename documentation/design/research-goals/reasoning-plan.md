# How does FlyChess reach a decision?

**2026-12-19 · Volume 3, Reasoning · Chapter 4, Process · Chapter 5, Evidence.** This is the working plan for the next few months. The first task is to specify how to replay one decision. No new experiment, change to the model or use of a locked set has been approved here.

## Goal for the next thread

> Find out whether FlyChess can learn separate ideas from the consequences of its own moves and use them together on a problem it has never seen. Build a recorder that lets us replay a choice. Use it to discover what the model learned, test which signals changed its decision and rule out simpler explanations. Start with one move. Work toward legal recapture, transfer to quiet moves, and finally combinations involving pins and exchange value. When a test fails, find the earliest step that failed and design a check that distinguishes the remaining explanations. Keep the original tests intact.

The researcher defines reasoning as “being able to apply many unrelated concepts to solve an unfamiliar problem.” Three ideas within chess give us a first, limited test of that definition. A successful study would concern this computer model playing chess. It would leave reasoning across domains and cognition in living flies open.

**Start here.** Read [current status](../../current-status.md), the [science rules](science-rules.md) and the [restart plan](restart-plan-2026-10-30.md). Check the latest run, live processes, selected registration and pause flags against the last five commits. Write a one-page proposal for [the first replay](#first-replay). Include what is available on this machine, what is missing and the exact check that would establish a faithful replay. Bring it to the researcher before running it.

## What we know

- [Volume 2 memory](../../../research/reports/sparse-consolidating-memory/README.md) retained answers on taught chess boards under the retest conditions. Opposite outcomes sometimes produced identical memory inputs. The retest excluded affected boards. Carry that limitation forward.
- [Unseen-board probes](../../../research/reports/unseen-board-reading/README.md) used an outside trained reader. The view changed what the reader could recover. Whether the fly learns and uses that information remains open.
- The [passive reader](../../../research/reports/neuron-reader/README.md) copies the final activity of 14 output cells. The December chess retest scored moves from saved Kenyon cell activity and learned weights. Verify the path that actually makes each decision before attributing it to any recorded cell.

## Work over the next few months

These are planning estimates. Advance on evidence. If a prerequisite fails, use the remaining time to diagnose it.

| When | Chapter and question | Deliverable that permits the next decision |
| --- | --- | --- |
| Weeks 1–2 | 4. Can we replay a choice? | A small recorder, independent replay, and a report showing where the recorded computation begins and ends. |
| Weeks 3–4 | 4. Does a relationship survive from the eyes to the score? | A comparison of matched development positions showing where the distinction survives, disappears or was never visible. |
| Month 2 | 4 and 5. Did training make a signal useful? | A frozen prediction on fresh development games and a controlled intervention showing whether the signal changes relevant choices. Prepare Phase A in parallel. |
| Month 3 onward | 5. Does the learning transfer and combine? | Audited results for each approved phase reached, or a measured limit and the next discriminating test. Repeat the mechanism checks for each new claim. |

## First replay

Use a previously taught development position with multiple legal moves. Choose it by a written rule before looking at the result. Start with the December retest as a reference. Preserve the accepted run unchanged.

The local reference is `runs/sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/stageB86.py`. Check its hash against `retest-records-check.md` in that folder and the run manifest. Inspect `build_codes_fit`, `hm`, `board_score` and the training choice in `run`. The local files may be absent on another machine. Record missing artifacts. If the original state cannot be recovered, propose a fresh development fixture and label it separately.

1. **Record the starting state.** Save the board and history, ordered legal moves, input and code identities, model version, memory snapshot, random generator state and scoring settings. Pin large arrays by hash and preserve the files needed to recover them.
2. **Trace every candidate.** Keep the saved cell values, board-wide centering, training-fitted scaling, selected cells, active weights, output values and full-precision scores. Centering uses other legal moves on the board. A replay of the chosen move alone can miss a source of its score.
3. **Separate preference from chance.** Record ties, the highest-scoring moves, selection probabilities and the sampled move. Preserve enough random state to reproduce the draw without consuming an extra draw. Record the certificate, feedback and ensuing state separately. Test trials receive no feedback.
4. **Reconstruct independently.** A second implementation must recover the scores and selection from the saved inputs and state without calling the original scorer or reading its answer. Compare with recording off and on from identical starts. Check memory, random state and a subsequent decision. Repeat with reversed scoring order, restoring canonical move order for sampling.
5. **Try to break the recorder.** Include a tie, a sampled move below the highest score, an unknown outcome and a deliberately corrupted record. The replay must detect corruption. Require identical choices, ties and state for matched runs. Fix any numerical tolerance and its rationale before replay. A discrepancy that could change a decision blocks interpretation.

One replay verifies a computation. Before using the recorder for research, repeat across the declared cases and measure disk, memory and runtime costs. Stream compact records and retain full snapshots for selected replays. Build a simple explorer from those records so a reader can compare two moves and follow the difference back to its source.

Cached activity cannot reveal intermediate simulation steps. To investigate those steps, separately reproduce the forward pass from the pinned inputs and verify its endpoint against the cache. Label simulation steps as such. Do not infer biological brainwaves, elapsed thought time or a sequence of mental operations from a graph of activity.

## From a signal to a cause

Start with one question. **Can the opponent legally capture the piece that just moved?** For example, keep a proposed capture fixed and move a blocker so an enemy rook can reach the landing square. Verify both answers independently. Include similar changes away from the rook's line that leave the answer unchanged.

| Question | Check | What to do with the result |
| --- | --- | --- |
| Could the model see the difference? | Compare the rendered eyes, cell activity, sparse code and frozen scores. Count conflicting inputs at each stage. Check for distant attackers outside a cropped view. | If the eyes lose the necessary fact, reopen the view. If later inputs collapse, investigate that transformation before adding training. |
| Did the model learn it? | Compare before and after training with matched absent, shuffled and disabled learning controls. Vary squares, pieces and irrelevant changes. Compare raw eyes, rewired inputs and similar-board recall. | A signal already present before training may still be useful. Show exactly what training changed before calling it learned. |
| Does the model use it? | On disposable copies, suppress the candidate activity or swap it between matched positions in both directions. Compare unchanged replay, a sham swap and interventions matched for size, activity and connection strength. Restore the original state and replay. | A selective, predicted change supports a causal contribution. Broad impairment suggests damage. A null effect leaves redundancy or an ineffective intervention possible. |
| Do ideas interact? | Test whether changing exchange value changes a choice when a recapture is legal and whether that effect changes when a pin prevents it. Hold the alternative move comparable. Compare with single-idea systems and the fixed sum of their scores. | If an additive shortcut explains the choices, keep the combination claim open. Inspect choices as well as score differences. |

Find candidate signals on discovery games. Freeze the cells or distributed activity pattern, intervention site, donor selection, expected direction and analysis before using separate confirmation games. Keep both pools apart from locked tests. Check whether substituted activity is plausible for the receiving state. A swap that inserts an answer directly into the final score only verifies the scoring machinery.

For each proposed intervention, specify the following before approval.

- **Unit and outcome.** Use an independently sourced game with a certified pair as the unit. Compare the change in preference for the target over a fixed alternative under the intervention and its matched control. Record whether the actual choice changes in the predicted direction under matched randomness. Distinguish a shift in score from a changed choice.
- **Specificity.** Compare effects on relevant and irrelevant pairs. Include a positive control with a known effect and a restoration check. A failed control makes the result inconclusive.
- **Decision rule.** Justify the game count, smallest meaningful effect, uncertainty calculation by game, treatment of repeated seeds and correction for multiple searches. Freeze the horizon and pass, fail and inconclusive branches. Report every eligible pair, exclusion and early stop. An observed abstention fails a required choice. Missing or unverifiable choices remain unknown. If they could change the conclusion, report it as inconclusive.

The recorder and outside readers must never feed predictions, concept labels or checker answers into the move policy. Keep analysis code separate. Preserve the released wiring and the approved feedback pathway. Propose any change to dynamics, memory, scoring or input as a separate version with matched controls and a biological justification or an explicit engineering disclosure.

## What counts as progress toward reasoning

The [restart plan](restart-plan-2026-10-30.md) and [transfer and combination protocol](transfer-and-combination-protocol-2026-11-03.md) govern the behavioral tests. Keep every cutoff, comparison, audit and stopping rule. A successful intervention cannot rescue a failed behavioral test. A behavioral pass alone leaves the internal explanation open.

1. **Phase A · Legal recapture.** Resolve the [board view](phase-a-input-view-proposal.md), scoring rule, generator and checker first. Keep Eyes v2 as the reference. Test any proposed landing-square aid equally across arms and check what its crop hides. Respect the collision and rare-case rules. All three runs need at least 44/60 pairs overall, 22/30 new kinds and a lead of at least six pairs over every required comparator with a positive lower bound. All-legal choices, retention and independent replay must also pass.
2. **Phase B · Transfer.** After A passes, ask whether learning from captures helps on quiet moves. Record performance before new feedback and compare after equal practice with fresh and shuffled learners. Keep the original distinction between descriptive results and pass criteria.
3. **Phase C1 · Two ideas.** After B passes, teach recapture and pins separately. Test unfamiliar combinations. Verify first that the frozen score can express the required answers. A pass supports two-idea combination.
4. **Phase C2 · Three ideas.** After C1 passes, add exchange value. Withhold the combinations during teaching. Require the original comparisons against fewer ideas, fixed addition and simpler learners. Report which mechanisms survived interventions and which remain unexplained. Name the three chess ideas and the limits of their independence.

## How to continue across sessions

- **Before a run**, write its rules, control conditions, resource limits and decision branches. Record the researcher's approval and its scope. The December memory queue was specific to that study. Keep the researcher-held tests sealed until their approved use.
- **During a run**, use the [shared runner](../../../python%20actions/README.md) for recurring work. Preserve pause and recovery controls. Write the manifest before launch and at completion with chapter, command, process, times and pins. Keep raw records and summaries in the run directory.
- **After a result**, update one linked [experiment report](../../../research/reports/README.md), [current status](../../current-status.md) and any changed decision in [history](../../history.md). Record what passed, what failed, the strongest rival explanation, the next check and what is authorized. Review substantive conclusions with Science Review.
- **When blocked**, isolate the first mismatch. Use Problem Solving to compare competing explanations and propose the smallest check that would change the decision. Keep failed versions and spent sets retired. Work on independent authorized tasks while a new experiment awaits approval.

## Versions

| Date | Decision |
| --- | --- |
| 2026-12-19 | Start Volume 3 with one reproducible decision. Pair the existing behavioral tests with evidence about what the model represents and uses. |

[Research goals](README.md) · [Volume 3 chapter plans](../../../research/literature/writings/03-reasoning/README.md)
