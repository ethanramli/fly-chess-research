# Experiment reports

Start with [Fly Connections Memory](fly-connections-memory-v1-2026-11-07/README.md) for the capacity result behind the current pause. Use [Replay Diary](replay-diary-design-review-2026-11-17/README.md) for the review of the proposed next design. Each report gives the outcomes, conditions and saved evidence. Source records for merged reports are listed below. [Current status](../../documentation/current-status.md)

<!-- directory-map -->
## Feedback and memory

- [First replay](first-replay/README.md) checks that one chess choice can be recorded and rebuilt exactly by separate code.
- [Relationship trace](relationship-trace/README.md) asks where the recapture difference survives between the eye and the sparse code.
- [Kenyon shrink](kenyon-shrink/README.md) asks which part of the simulation shrinks a one-square edit between the eye and the Kenyon cells.
- [Control-wiring readout](control-wiring-readout/README.md) asks whether Phase A's control wirings carry the recapture difference better than the fly's real wiring.
- [Phase A pilot](phase-a-pilot/README.md) asks whether the trained memory scores a capture higher on the safe twin than on the unsafe one, on development games.
- [Transfer check](transfer-check/README.md) asks whether simple learners taught by the fly's own feedback prefer the safe twin, from the eye or from the Kenyon cells.
- [Control-wiring transfer](control-wiring-transfer/README.md) asks whether the same learner, taught by the fly's feedback, transfers better from the fly's Kenyon cells than from Phase A's control wirings.
- [Dense memory](dense-memory/README.md) builds a memory that reads every Kenyon cell and runs it, with every Phase A comparator, on development twin pairs.
- [Threshold check](threshold-check/README.md) asks whether a firing threshold lets the fly's wiring carry a one-square edit better than the control wirings.
- [Rival checks](rival-checks/README.md) asks whether the fly's missing edge over the shuffled wiring is a quirk of one graph seed, one memory seed or one view.
- [Visual Kenyon cells](visual-kenyon-cells/README.md) asks whether reading only the fly's 423 visual Kenyon cells gives the fly an edge over the control wirings.
- [Eyes v2 arms](eyes-v2-arms/README.md) asks whether, on the whole-board view, the dense memory beats every Phase A comparator.
- [Phase A stop report](phase-a-stop/README.md) records that no tried fix gives the fly's wiring a Phase A lead over control wirings.
- [Equal-count check](equal-count-check/README.md) asks whether the fly keeps its equal-count lead on fresh development games.
- [Lesson swap](lesson-swap/README.md) asks why the fly's dense memory fails to learn its taught boards when control wirings learn them.
- [Code collapse](code-collapse/README.md) shows where the fly loses the difference between a safe and an unsafe board on the way from its eyes to its memory.
- [Phase A fixes](phase-a-fixes/README.md) tested 25 changes to the code and the memory. None let the fly learn its taught boards.
- [Reader ceiling](reader-ceiling/README.md) asks how much any reader can get from the fly's Kenyon cells, compared with control wirings.
- [Other visual routes](visual-routes/README.md) asks whether a learning site outside the mushroom body gives the fly a lead over shuffled wiring.
- [Score check for combining two ideas](c1-score-check/README.md) asks whether the move score can express a recapture and a pin together, and whether it can beat a fixed sum.
- [Transfer and combination on development games](phases-b-to-c2/README.md) asks whether a taught memory solves new quiet-move, pin, recapture and trade boards. It is exploratory only.
- [How good must the fly be to pass?](pass-score-power/README.md) simulates the pass scores. It shows how large a lead a 60-pair test can detect.
- [Verdict for Volume 3, chapters 4 and 5](volume-3-verdict/README.md) gives the final answer for Phases A, B, C1 and C2.
- [Checker audit](checker-audit/README.md) tests whether the chess teacher and the board generators give correct answers and possible boards.
- [Recapture cell swap](recapture-cell-swap/README.md) asks whether the trained memory uses the Kenyon cells that tell safe and unsafe twins apart.
- [Unseen board reading](unseen-board-reading/README.md) tests whether a reader picks safe captures on boards from new games, and how the view of the board changes that.
- [Sparse consolidating memory](sparse-consolidating-memory/README.md) tests a memory in the fly's own connections that keeps old lessons while it learns new ones.
- [Fly Connections Memory](fly-connections-memory-v1-2026-11-07/README.md) records the own-connections capacity test, feedback probes and scale check.
- [Engineered memory test](engineered-memory-test/README.md) compares eight versions of storing feedback outside the fly's own connections.
- [Memory retention continuation](memory-retention-continuation/README.md) compares retention and recovery across successive tests.
- [Engineered episodic memory](engineered-episodic-memory-2026-11-01/README.md) tests an external lookup store.
- [Long-term memory](long-term-memory/README.md) collects the proposal and live comparison.
- [Memory interference diagnosis](memory-interference-diagnosis-2026-11-01/README.md) uses replay to trace why one lesson changed another.
- [Exact interference limits](interference-limits-2026-11-02/README.md) gives the arithmetic bounds for specific saved responses.
- [Overnight memory plasticity](overnight-memory-plasticity-2026-10-31/README.md) reports candidate rules and the readout conflict.
- [MBON05 sign checks](mbon05-sign/README.md) trace how signs were assigned and describe the proposed pilot.
- [APL locality feasibility](apl-locality-feasibility-2026-11-01/README.md) checks what source anatomy can support.
- [Puzzle memory diagnostics](puzzle-memory-diagnostics/README.md) records earlier probes for interference and retention.

## Eyes, wiring and task software

- [Eye test](eye-test/README.md) compares two attempts to read a piece from simulated activity.
- [First eyes renderer](eyes-v1-2026-10-31/README.md) checks piece inputs and rendering.
- [Retina identity](eyes-retina-identity-2026-11-01/README.md) checks selected cells against sources.
- [Overnight eyes and reader repair](overnight-eyes-reader-repair-2026-11-01/README.md) records conditioning, audits and a blocked eye test.
- [Neuron reader](neuron-reader/README.md) covers design review, software tests and a wiring audit.
- [Restart wiring count](restart-wiring-2026-10-30/README.md) records graph size.
- [Restart decoder check](restart-decoder-check-2026-10-30/README.md) gives a decoder test with synthetic boards.
- [Chess input comparisons](chess-input-comparisons/README.md) compares encodings and their software checks.
- [Second-stage input budget](stage-two-input-budget/README.md) records which input representations met the comparison rules.
- [Earlier curriculum development](curriculum-development/README.md) records the first-stage learning and retention checks before the restart.
- [Search and feedback checks](search-and-feedback-checks/README.md) records bounded search and certificate tests.
- [Performance checks](performance-checks/README.md) records benchmark results and resource measurements.
- [Supervised baseline](supervised-baseline/README.md) collects the learned comparisons from labeled data.

## Reviews

- [Replay diary design review](replay-diary-design-review-2026-11-17/README.md) records the independent reviews and design revisions.
- [eLife scope](elife-scope/README.md) records proposed publication claims and the evidence each would need.
- [Research weakness review](research-weakness-review-2026-10-30/README.md) ranks issues that prompted the restart.
- [Mistake diagnosis](mistake-diagnosis-2026-11-04/README.md) traces mistakes after the restart and reviews the fourth memory test.
- [Overnight peer review](overnight-peer-review-2026-11-02/README.md) records review priorities and software repairs.

## Retained source records

- [Later memory continuation records](memory-retention-continuation-2026-11-01/) preserve the recovery and continuation specifications.
<!-- /directory-map -->

[Research records](../README.md) · [Pre-restart reports](../../archive/early-development/research/reports/README.md)
