Volumes 2 and 3, *The Classroom* and *Reasoning*. Can eye input and verified feedback teach one chess relation, then help the model combine lessons on an unfamiliar problem?

# Restart plan

The researcher approved the restart on 2026-10-30. The reader revision on October 31 put passive recording first. On November 3 the researcher required Eyes version 2 for new tests, matching move scores from unchanged memory, and an attainable eye-test comparison. A memory rule and any training run require separate approval. [Current status](../../current-status.md) · [Original plan and fixed cutoffs](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/design/research-goals/restart-plan-2026-10-30.md) · [November 3 decisions](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/design/research-goals/restart-plan-revision-2026-11-03.md)

## Question and evidence

The researcher defines reasoning as "being able to apply many unrelated concepts to solve an unfamiliar problem". Their example connects neuropsychology with computer science by designing a language model around brain architecture. The first chess relation asks "after this capture, can the opponent legally capture back?" The deciding fact must come from feedback on the model's own choices. The model must use it on unfamiliar positions and outperform a simple learner given the same input and practice. Combining separately taught concepts on a problem that gives no hint about their relevance is a later test. Its evidence is within chess and concerns the computer model.

## Input, scores and teaching

Fix the small piece pictures, brightness, move marks and photoreceptor placement before testing. The model uses 5,543 receptors and the renderer's mean ink estimate over each receptor's viewing cell. Esposito's placement is reused without trained weights. Mark the move's origin and destination on the resulting board. In Eyes version 2, draw the removed piece at brightness 0.25 on its former square, including the pawn square in en passant. The legal-move list and move mark are external aids. The pictures are an engineered input. [Eye designs](../chess-input/eyes.md)

Before sealing each development, training or test set, run `inputCollisions` on every board, proposed move and certified answer. Remove and count identical-input groups with different answers. The sealed set must have zero such groups. Above 5% collisions, stop for input review. Apply the same test to tasks that depend on castling, en passant or history.

Record the unaided ranking of every legal move from one unchanged memory snapshot. Verify complete memory fingerprints before and after each score, and repeat scoring in reverse order. Stop on a mismatch or change in the ranking. The independent audit repeats this test. After the choice, verify the chosen move. Reward a safe capture, punish an unsafe capture or quiet move, and send no pulse on unknown. Deliver the pulse through the modeled dopamine cells with the chosen image active. Keep the order fixed and hashed before training. Do not give answer cues, teach unchosen moves, select practice from errors or change weights directly. Report the complete certificate and the limited pulse separately. [Feedback rules](science-rules.md) · [Score-order repair](../../../research/reports/overnight-peer-review-2026-11-02/README.md)

## Observer and memory prerequisites

Build and check the passive observer before choosing a scoring rule. Pin the exact 14 roots in order MBON05, MBON27, MBON09, MBON07 and MBON06, split 2/2/4/4/2. MBON means mushroom-body output neuron. Record copied final activity of each cell and its type mean. Use the same zero transient activity and complete stored state for each candidate. Reject missing or nonfinite measurements, duplicate roots and changed maps. Keep observation, diagnostic decoding and move scoring separate. [Reader protocol](../neural-learning/neuron-reader.md) · [Reader review, build and graph audit](../../../research/reports/neuron-reader/README.md)

The fixed score uses coefficient −1 for MBON05 and zero for the other four types. Enable it only if the separately approved memory test can move its candidate margin both ways against absent, shuffled and disabled-plasticity controls. Otherwise stop before training. Score every legal move, sort by UCI move string and sample with weights proportional to `exp(score / T)`. Set `T` to 0.1 times the standard deviation of the MBON05 type mean across the second eye test's boards with unchanged memory. Seed `mulberry32` with run seed XOR trial number. Pin the order, coefficient table, tie tolerance and invalid-score behavior. Stop before choice or feedback on a missing score.

The memory rule remains open. First test acquisition, interference, reversal and retention on non-chess cues with matched controls. The existing alpha rule depresses gains to 0.2. The older gamma recovery rule can return gains toward 1. The source register records candidates involving opposing depression traces, compartment-dependent recovery and feedback through existing connections. Pin any proposed trigger and compartment before training. A positive dopamine drive needs a source-backed model trigger. Do not infer readout authority from anatomy. [Memory mechanism source coverage](../../../research/literature/source-solution-register.md) · [Wiring report](../../../research/reports/restart-wiring-2026-10-30/README.md)

## Read-only eye test

The original strength test called for gains from 0.2 to 1.8. The inspected rules cannot reach 1.8. Run a reachable sensitivity test with the second eyes renderer. Use 48 twin pairs from unrelated training-pool games, with the same capture safe in one and unsafe in the other. Fit L2 logistic regression with C = 1 and training-only standardization, holding out whole games. Compare graph activity from all 5,177 Kenyon cells, raw eye inputs and the old shortcut tokens. Compare shuffled wiring with matched counts and signs only if the graph passes. Keep complete stored memory fixed.

| Outcome | Locked rule |
| --- | --- |
| Pipeline fault | Tokens below 44/48. |
| Graph passes | At least 36/48, at least six more pairs than raw eyes, and usable strength passes. |
| Shortcut | Raw eyes at least 36/48. |
| Graph fails | Graph at most 30/48. |
| Unclear | Stop on other outcomes and keep the cutoffs. |

For the strength check, use training-fold decoder signs to assign reachable diagnostic gains 0.2 and 1.0 in opposite directions on the two copies. Leave zero-weight edges at 1.0. For each pair and observed type, subtract the safe-minus-unsafe difference in the minus copy from the same difference in the plus copy. Take the square root of the sum of the five squared differences. Average within games, then across games. Require graph strength at least 10% of the token strength and a positive, finite token strength. Restore the entire stored state after every intervention. The test measures sensitivity under those imposed changes. [Run and results](../../../research/reports/eye-test/README.md) · [Registered eye test commands](approval-proposals-2026-11-03.md)

## Training, transfer and combinations

Compare true feedback, absent feedback, matched shuffled feedback, plasticity off, shuffled wiring with feedback, eyes sent straight to Kenyon cells with the same rule, and a simple raw-input learner. Give matched seeds, puzzles and timing. A fixed chess rule provides a ceiling.

For the single-relation test, choose the checkpoint on separate development data. Keep 60 locked twin pairs from 60 unrelated, disjoint games, with 30 familiar kinds and 30 new kinds. The new kinds cover a revealed defender, blocked or removed defender, en passant as the initial capture, king-only recapture and promotion-only recapture. The six en passant pairs require the real preceding double pawn move. Stop before sealing if fewer are found. The researcher holds the sealed set. Open it once and retire it if a bug appears.

Require all three runs, with distinct puzzle order and choice seed, to score at least 44/60 overall and 22/30 on new kinds. Require six more pairs than every comparator and a positive game-level bootstrap 95% lower limit. Also require more safe choices from all legal moves than each comparator with a positive bound, no retention loss above 10%, and independent replay of certificates, feedback and pins. Never lower these cutoffs after data.

Only after the single-relation test passes, compare initial learning with the same practice on a different task. Require a lead over fresh and prior-shuffled learners. Then teach concepts separately. On a new task that requires their combination, compare against every single-concept arm, fresh and shuffled controls, case recall and a simple learner. Freeze memory during tests and count and exclude exact training repeats. Disclose any engineered store and compare it at matched cost with raw, random or rewired inputs and absent or mismatched memory. The combination test requires a lead over every comparison. [Transfer and combination protocol](transfer-and-combination-protocol-2026-11-03.md)

Before a research release, record the approved protocol and code pins, provide one command per figure, archive raw evidence, test sensitivity to the five uncertain optic-lobe cells and 15 edges, and disclose AI assistance and limits of biological timing. [Science rules](science-rules.md) · [Earlier work](../../../archive/early-development/README.md)

## How often the cutoffs pass at a true 80%

For the original probability calculations, a true 80% success rate reached 36/48 about 85% of the time. The main combination cutoff of 44/60 passed about 92% of the time. The new-kind cutoff of 22/30 passed about 87% of the time. These are design calculations. [Original cutoffs and derivation](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/design/research-goals/restart-plan-2026-10-30.md#L158)
