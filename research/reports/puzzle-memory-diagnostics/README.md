# Why early puzzle memory changed scores without fixing choices

## Result

Five early diagnostics checked whether changing saved memory could fix the model's moves. Resetting shared memory or applying a stronger gain on one side left the same choices. After one teaching event, the score rose by about the same amount for all 26 candidates, so their order barely moved. Blocking gain recovery in one saved event prevented 1/5 repeated mistakes and produced no correct choice. These tests inform Volume 1, *Failed Attempts*, and show why a change in stored state alone did not establish useful learning.

## Versions

| Date | Probe | What changed |
| --- | --- | --- |
| 2026-10-05 | Giant fiber replay | Scored saved responses with and without cutting off values outside the normal range. |
| 2026-10-05 | Shared memory reset | Restored only selected categories of memory after training. |
| 2026-10-05 | Gain floor | Made stronger changes to the gains for one candidate while keeping the others fixed. |
| 2026-10-06 | First positive event | Isolated the updates from two teaching cell groups and compared all legal moves. |
| 2026-10-06 | Single event recovery | Removed gain recovery from one saved teaching event at a time. |

## What was tested

The probes replayed fixed inputs and measured how stored gains affected the scores. A gain multiplies the signal sent over an existing connection. They reused earlier development examples and compared changes against the exact baseline and the fixed score rule.

### Gain floor

[Completed raw evidence and audit](../../../archive/early-development/research/reports/chess-memory-envelope-v1-2026-10-05/README.md): 42 profiles/84 presentations; no clipped or signed GF choice changes. Thirty-two of the 36 floor profiles select at least one edge; four MBON01 profiles have empty masks and are effectively additional naive controls. Some nonempty profiles coincide. There are small rate changes, but all profiles remain 3/6 correct against the experimental contingency. Masks, numerical readouts and a one-profile prefix replay audit correctly; 46 tests pass.
### Giant fiber replay

Completed [raw report and independent consistency audit](../../../archive/early-development/research/reports/gf-memory-probe-v1-2026-10-05/README.md): all 24 jobs reproduce original MBON values and exact GF reset/restoration, with fixed nonplastic/wiring identity. Informative diagnostic acquisition/reversal choices are correct in 6/6; absent and disabled controls are 3/6 in each phase, shuffled is 1/6 acquisition and 5/6 reversal. Reversal margins in all informative seeds exceed those controls, but these are descriptive reused-seed measurements, not a new acceptance gate. Crucially, **all measured baseline/acquisition/reversal GF cue responses are below rest**. The previously proposed clipped application decoder loses all differences and makes only 3/6 correct choices in each phase. This interface prediction fails even though a small causal signal exists. Do not silently substitute the diagnostic decoder or fit an outcome-dependent offset.
### Shared memory reset

Completed [raw result and independent mask audit](../../../archive/early-development/research/reports/chess-memory-ablation-v1-2026-10-05/README.md): 60 interventions, 120 read-only cue presentations. **No intervention changes a decoded choice in either phase for any seed.** Every subset and naive control remains 3/6 correct per phase. All/naive responses match exactly; every gain-reset mask and readout computation audits correctly. One resumed intervention reproduces its original record exactly. All 46 existing tests pass.
### First positive event

The local diagnostic recorded one active, changed connection of 84 associated with PAM02 during the first verified Qh7# event, alongside changes associated with PPL103. Four events had occurred by the final score. The replay isolated the first event. [Local diagnostic](../../../archive/early-development/research/reports/positive-puzzle-ranking-local-diagnostic-2026-10-06/README.md)

Read-only full-graph probe is terminal; independent auditor passes six saved-memory interventions and 156 legal-candidate records, exact baseline/final/restored reproduction. Isolated one-edge PAM02 change raises Qh7 score by 0.0004179924726 but improves its margin over Qf5 by only 0.0000000107102; all 26 candidate offsets are nearly common (0.0004178909585 to 0.0004180357791), so choice stays Qf5. Complete first-event/PPL-only states worsen the target margin. Final memory exposes failed Qb3. This supports investigating action-specific eligibility/representation without ruling out coverage; no unique biological cause or validated repair is established. Report SHA-256 496e80a914ba49db835ed1c5033a73caf9f0614419b6423b8f30411de755ff74. Resources: 101.0859375 MiB RSS, 109.4277453 s elapsed, 49.719 s CPU, 156 presentations. [Raw evidence](../../../archive/early-development/research/reports/positive-puzzle-memory-probe-2026-10-06/README.md). Original useful chess learning and unfamiliar reasoning remain unproved.
### Single event recovery

[Raw evidence and commands](../../../archive/early-development/research/reports/recovery-causal-v1-2026-10-06/README.md): both interventions replace attempt 4's Kh6 with Qf6, another previously rejected non-mating action. Four later revivals survive both interventions. All 15 recorded/intervened choices fail independent mate verification. All recorded responses reproduce exactly, 15 memory masks/proofs audit, a resumed one-job prefix matches and 52 tests pass. Main 390 presentations: 108.84 MiB peak RSS, 164.424 elapsed seconds, 79.750 CPU seconds; heap 256/duty 0.5.

## What went wrong

- The puzzle receiver recorded a verified consequence but sent no signal to the model. It reported `appliedToNeurons: false` and `learningApplied: false`.
- The board-action association changed saved gains on 870 eligible connections but ended with 3/6 correct choices in acquisition and reversal. A separate output-cell contrast reached 6/6 and 5/6, respectively. A later, predeclared output-cell condition with new seeds reached 6/6 and passed its computational checks. It did not test the missing puzzle feedback or transfer. [Output-cell choice plan](../../../documentation/design/neural-learning/mbon-choice.md)
- The probes kept the old code and tests intact. They did not identify a unique cause for the chess choices, and the single-event replay did not test gain recovery accumulated across multiple events.

### Separating punishment effects

Splitting the same update into decreases and increases did not restore the correct choice. The saved score margin was 0.00009788 before teaching, −0.00078544 with decreases alone, −0.00235052 with increases alone, and −0.00350395 with the full update. A static check found 5/14 shared stimulated cells. The audit checked four panels and 128 certificates. [Component measurements](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-07-punishment-component-probe.md#L4)

### Practice in more than one context

True feedback kept both familiar choices correct. The absent and disabled-learning controls kept one correct, and shuffled feedback kept neither. The two informative margins were +0.000572631601244209 and +0.001022144220769402. The audit checked 102 certificates, 64 all-legal panels and 12 update replays. The run used 3,040 presentations, 2390.124 seconds elapsed, 1113.938 CPU seconds and 138.738 MiB peak memory. Before teaching, a single live reading showed 106.10 MiB and 34.046875 CPU seconds. The four unfamiliar comparisons stayed below zero even with better margins than disabled learning. Their overlap with taught winners ranged from 6 to 12/14 stimulated cells and 12 to 21/23 input tokens. [Practice and transfer observations](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-07-multi-context-stability-preparation.md#L34)

At doses of 8 and 32, total absolute gain changes were 9.67995 and 10.28859 for true feedback, 0.87913 and 3.29071 for absent feedback, and 0/0 with learning disabled. True feedback lost the first choice and kept the second at both doses. The run used 128 events, 2,240 presentations, 648.579 seconds elapsed, 356.938 CPU seconds and 138.715 MiB peak memory. The 32-panel unfamiliar comparison checked 1,000 certificates and got 0/4 at each of eight snapshots. That comparison used 2478.589 seconds elapsed, 136.673 CPU seconds and 119.832 MiB peak memory. [Dose and unfamiliar comparisons](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-07-multi-context-stability-preparation.md#L73)

### Retargeting feedback after an error

The first repair lowered the Qe6 score by 0.00103888 relative to the other-move median. It did not raise the correct mate above alternatives. In the later five-condition test all conditions missed the mate. True feedback with retargeting chose Qd7 at margin −0.000144153833389. Shuffled feedback chose Qe6 at −0.000512911006808. Teaching against a fixed first target chose Kh6 at −0.000337170436978, measured to full precision as −0.00033717043697834015. Those margins reduced their initial deficits by 87.58%, 55.81% and 70.95%. The audited no-channel condition ended at −0.0011660540476441383, worsening by 0.0000054878182709217 or 0.47%. Disabled learning alone preserved its score exactly. [Ranking and audit correction](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-08-adaptive-error-targeting-protocol.md#L39)

Training used 388 presentations per condition, 1,940 in total. It ran for 1,316.6324228 seconds (1,316.632 rounded), with 634.890 user and 3.141 system CPU seconds and 124.828125 MiB peak memory. The audit replayed all 40 receipts and ten rankings in 11,241.379 seconds, with 677.062 user and 1.985 system CPU seconds and 117.480 MiB peak memory. The observed elapsed ratio was 8.54 under different workloads and machine scheduling. Static analysis of the compared moves showed 0.818 overlap by the intersection-to-union ratio on the chosen frame and 0.692 at the endpoint, with 9/11 cells shared there. The per-cell cap yielded input 16.5 at the endpoint. The static analysis measured stimulated cell identities. [Resources and input check](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-08-adaptive-error-targeting-protocol.md#L33)

### Scoring the same saved memory

On ten read-only presentations, true feedback raised the difference between taught contexts by 43.56%, from 0.001231727190 to 0.001768284943. The disabled condition stayed at the initial value, no-channel reached 0.001224403735, and shuffled reached 0.000868222676. The run took 5.5999 seconds and 101.008 MiB. The measured change concerned scores for taught contexts. Useful choice and unfamiliar transfer were still open. [Same-memory scoring](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-08-delayed-common-memory-diagnostic.md#L11)

## Files

- [Earlier measurements](earlier-measurements.md) gives exact recorded values with links to the original context.

- [Diagnostic plans](../../../documentation/design/diagnostics/README.md)
- [Original model source](../../../archive/early-development/research/source-archives/codebase-before-2026-10-07/.codebase/src/lowram/)
- Raw output is linked next to each result.
