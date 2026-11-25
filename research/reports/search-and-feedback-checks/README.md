# What the search and feedback checks established

## Result

The teacher checked which moves forced mate within a fixed number of turns. On one puzzle, search found the mate after the model initially preferred a move that missed it. Replay reproduced the record with memory unchanged. On a second board, scoring 16 of 32 moves took 12.47 seconds instead of 22.08 seconds. The shortlist kept the only verified success, and both lists still ranked a losing choice first. These Volume 1 tests cover search and evidence recording.

## Versions

| Check | Date | What changed |
| --- | --- | --- |
| Post-commitment review | 2026-10-05 | Reviewed the committed move and a bounded set of alternatives. |
| Proof replay | 2026-10-05 | Checked separate proof records before making teaching records. |
| Trace review, line explanation and teaching clips | 2026-10-06 | Saved search traces, explained checked lines and checked each clip separately. |
| Shortlist and licensed search | 2026-10-07 | Compared move coverage, choices and compute with different search options. |

## What was tested

### Feedback after making a move

[Raw full-graph result](../../../archive/early-development/research/reports/consequence-review-v2-2026-10-05/round-000001/result.json): initial highest-prior `Qa2` fails mate in one, whereas searched `Qh7#` succeeds. Four of 26 legal moves are reviewed. The diagnostic reports `search-rescued-initial-preference`; it does not claim the fly learned to correct that preference. All graph and parameter hashes remain identical; receipt still reports no neural learning. Measured peak RSS 102.105469 MiB, elapsed 2.235323 seconds through report preparation and CPU 1.813 seconds, using the command below. This workload is not a speedup comparison.

The replay preserved the final round state and the review. All 36/36 software checks passed for their scoped implementation.

The [fresh report and audit](../../../archive/early-development/research/reports/certified-consequence-2026-10-05/README.md) preserve all raw certificates. Six claims replay correctly: task, committed consequence and four reviewed alternatives. Initial `Qa2` fails the one-ply objective; searched `Qh7#` succeeds. Checkpoint and scientific feedback replay match exactly, excluding measured elapsed time. Forty tests pass, including both colours, repetition history, tampering and exhausted budgets. Deeper combinations, best-defense performance across a corpus, neural delivery and transfer remain unvalidated. A verified certificate cannot establish why the brain preferred a move or which internal state deserves credit.

### Shorter move lists

The current module tests cover changed-square extraction, check/capture priority, direct/discovered/double-attack tags, quiet reservation and explicit omission counts. A warmed software microcheck on one 32-legal-move position produced 16 candidates in a 9.80 ms median over 50 calls. A paired, repeated full-graph **standalone assessment** then compared 32 legal candidates against 16 shortlist candidates, with four quiet slots and no position-delta predecessor. The all-legal policy and shortlist both selected `c4b4`, independently verified as failing the task. The shortlist retained `c4g8`, the fixture's sole independently audited successful move. Its score was 0.013221 versus 0.020617 for `c4b4`, leaving a 0.007396 ranking gap. Mean assessment time fell from 22.08 s to 12.47 s (43.5%) on this one position. This profile is distinct from actual PUCT tree search below.

The generator is now an opt-in `candidateMode: 'forcing'` in `monte-carlo-puzzle-search.mjs`; default `all-legal` behavior remains unchanged. At each expanded position, checks, captures, newly created attacks and a quiet reserve determine which actions receive neural evaluations. The search reports bounded per-depth candidate/omission counts and root tags. Across two separate runs per mode under the same two-evaluation budget, forcing mode generated 32 candidate cues per search versus 48 for all-legal, retained root `c4g8`, and reduced median CPU time from 17.44 s to 13.70 s. Median elapsed time was 25.54 s versus 32.11 s. All four runs chose `c4b4`, independently verified as failing the three-ply mate objective. This preliminary one-position efficiency result changed neither decision quality nor learning and is sensitive to host timing variation. See the [comparison report](../../../archive/early-development/research/reports/forcing-monte-carlo-v3-2026-10-07/README.md) and [individual forcing report](../../../archive/early-development/research/reports/forcing-monte-carlo-v1-2026-10-07/README.md).

The held-out construction probe [`evaluate-delta-heldout.mjs`](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/.codebase/scripts/evaluation-and-performance/evaluate-delta-heldout.mjs) uses the `coverage-pilot-v2` test families without fitting or selecting on them. It reconstructs a one-move parent-to-child transition where the FEN permits exact matching, then measures the shortlist only. On 55 source rows (110 child states), 91 transitions resolved and 19 were explicitly unresolved because the recorded parent/child FEN was not a direct one-move match. Resolved states averaged 31.99 legal moves and 15.46 selected candidates, omitting 1,504 legal candidates in total. This is a construction/latency diagnostic with no best-move labels, neural inference, feedback or transfer claim; unresolved transitions must not be silently treated as failures.

[`paired-candidate-assessment.mjs`](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/.codebase/src/search-and-feedback/paired-candidate-assessment.mjs) evaluates all legal moves and the delta shortlist under the same read-only memory fingerprint, returning choice agreement and omitted move identities. Its fixture test confirms two assessments, unchanged state and explicit omissions. The current full suite has passed 98/98 after opt-in PUCT integration. No neural decision improvement is claimed for the revised generator.

The first bounded full-graph probe used two resolved held-out states with the original encoder and no learning. Mean legal count was 29.5 and shortlist count 14. Choices agreed on one state. On the other, the all-legal choice `g7g6` was omitted and the shortlist chose `a7a5`; this is a measured candidate-omission failure, not evidence that either move is correct. The probe took 10.42 s and 15.80 s for the two states. Raw report: `archive/early-development/research/reports/paired-delta-full-graph-v1-2026-10-06/report.json`.

A controlled widening probe used the same two states and frozen model, with 24 candidates and eight quiet slots. Choices agreed 2/2, including the previously omitted `g7g6`; mean selected count rose to 24 from 29.5 legal moves and total omission fell to 11. This is a candidate-coverage improvement, not correctness or transfer: the held-out rows have no independently verified best-move labels. Raw report: `archive/early-development/research/reports/paired-delta-full-graph-wide-v1-2026-10-06/report.json`. Both full-graph probes predate the new attack tags and priority ordering above; they do not validate this updated generator.

The first correctness probe used the two declared puzzle fixtures with the same 24/8 shortlist and independently verified the focused choice. KRK selected `a1b1`, verified successful; KQK selected `f7f5`, verified failure. All-legal and focused choices agreed on both positions, so the KQK failure is a neural ranking failure after candidate generation, not an omission. Raw report: `archive/early-development/research/reports/paired-delta-fixture-correctness-v1-2026-10-06/report.json`. This is the useful baseline for teaching: the correct legal move is available, but feedback must change its ranking.

### Monte Carlo trace and replay

2026-10-07: one correctly paced development-position profile of the real neural-backed search completed two board evaluations in 22.68 seconds, generating 48 separate all-legal neural candidate presentations. The two-evaluation limit allowed one completed PUCT simulation. This identifies per-action full-graph inference as a major search cost; it is a single-position latency measurement, not a learning result or scale estimate. The first profile double-paced evaluations and is preserved as invalid timing. See the [corrected profile](../../../archive/early-development/research/reports/monte-carlo-neural-profile-v2-2026-10-07/README.md) and [harness-error note](../../../archive/early-development/research/reports/monte-carlo-neural-profile-2026-10-07/README.md).

`npm test`: **64/64 passed**. New tests cover seed reproducibility and changed-seed exploration, both actor perspectives, unknown depth cutoffs, resource bounds, task history, evaluator failure, verified unsampled defenses, corrupted/incomplete traces and proof exhaustion.

[Raw report](../../../archive/early-development/research/reports/monte-carlo-review-software-2026-10-06/report.json) pins its sources and trace files. The [independent audit](../../../archive/early-development/research/reports/monte-carlo-review-software-2026-10-06/audit.json) passes replay of 79 trajectories, 12 certificates and four defense diagnostics. An initial audit-only JSON signed-zero mismatch is preserved and corrected without changing raw evidence. Uniform synthetic policy, three fixtures: 32 simulations each for white/black mate-one and 15 for a three-ply opening objective, stopped by the evaluation budget. The opening review found two sampled and two unsampled independently verified defensive replies. Observed peak process RSS **51.59765625 MiB**, elapsed **0.8319413 s**, CPU **1.001 s**. No connectome graph was loaded; these figures cannot be used as fly-search performance or compared as a resource improvement over full-graph experiments.

### Explaining a checked line

[Raw report](../../../archive/early-development/research/reports/verified-line-explanation-2026-10-06/report.json) pins sources and preserves complete certificates and explanations. Both examples are engineering fixtures used in implementation checks, **not held-out transfer data**. No fly inference, teaching pulse or neural learning ran in this probe.

- `4r2k/6pr/6K1/7Q/8/8/8/5R2 w - - 0 1`: candidate `Rf8+` has a checked five-node success certificate. The line is `Rf8+ Rxf8 Qxh7#`. The sole legal defensive reply captures the white rook, reducing the attacker's declared material balance by five units; the subsequent mating capture recovers material. This establishes a delayed consequence despite an immediate concession. Another immediate mating option exists, so this fixture does not establish the necessity of the rook move.
- `4r2k/6pr/8/7Q/6K1/8/8/5R2 w - - 0 1`: moving the white king to g4 changes support. `Rf8+` has a checked 22-node failure certificate at the same remaining two-ply horizon. It does not force mate within that budget; full-game outcome remains unknown.

All **75 tests pass**, including the success/counterfactual contrast, unknown handling and forged-proof rejection. The initial handwritten examples used pawns that attacked the white king, making the proposed move illegal. The legality checks caught this; those examples were corrected before generating evidence. No experiment thresholds, neural equations or completed results were changed.

### Preparing teaching clips

[Raw probe](../../../archive/early-development/research/reports/consequence-clips-software-2026-10-06/report.json) and its source archive preserve four independently rechecked clip certificates across the existing success/changed-support compositions. Success clips: Rf8+ and Qxh7#; changed-support failure clips: Rf8+ and Kg3 under their respective contexts. No graph inference, neural teaching or persistent adaptation ran in this probe. All 79 project tests pass, including context/history binding, replay bounds, unknown handling and forged cross-position certificate rejection.

### Reusing a licensed search

Validation: all 110 tests pass, including mate perspective, quiet alternatives, evaluation/depth interruption and memory mutation rejection. A separate test dynamically loads the archived unmodified upstream module (only its softmax dependency path is redirected) and compares move, full root visits/priors/values and simulation count exactly with the adapter under nonbinding bounds. This establishes software parity on one fixture, not a graph speed or strength comparison.

On 2026-10-07, the graph comparison completed: both searches make identical choices and use equal candidate presentations across four paired cases. Independent certificate/trace/replay audit passes. Familiar repair survives; counterfactual fails. No speedup, learned value or reasoning improvement. [Evidence](../../../archive/early-development/research/reports/licensed-search-comparison-v1-2026-10-07/README.md).

### Capture retention limits

The [previous capture-retention assay](../../../archive/early-development/research/reports/capture-retention-assay-v3-2026-10-07/README.md) failed its transfer gates. The apparent 5/8 accuracy was an unchanged action preference tied with controls, and its nominal seeds were not behaviorally independent. Preserve this evidence. Before any replacement study, review the unresolved relation-to-memory-to-choice contract with new development evidence, fresh untouched final families and genuinely distinct declared replications; do not repeat the frozen assay unchanged or tune on its final cases. Existing verified feedback/local physiology remain the learning boundary.

## What went wrong

- The first full graph search timing counted pacing twice. The corrected timing kept the same scope and measured one development position.
- A narrower move list omitted the all-legal choice on one held-out board. Widening the list restored choice agreement. The board had no checked best-move label.
- The first explanation fixtures contained illegal moves because pawns attacked the king. The legality check caught them before generating the measured evidence.
- The first replay audit found a signed zero formatting mismatch. The correction affected the comparison while preserving the original records.

## Files

- [Earlier measurements](earlier-measurements.md) gives exact recorded values with links to the original context.

- [Search and feedback plans](../../../documentation/design/search-and-feedback/README.md)
- [Search and teacher code](../../../.codebase/src/search-and-feedback/README.md)
- Each result links to its saved archive evidence.
