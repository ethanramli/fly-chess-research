# Stage 1 curriculum development

## Result

The final pre-restart audit failed. Three training-order repeats chose the safe move on 24/24 training boards and 15/16 validation boards. They got 61/64, 64/64 and 63/64 unfamiliar boards right, and correctly ordered 29/32, 32/32 and 31/32 paired counterfactuals. They beat each matched control by 21–64 boards. Yet the score was positive on 1,412/1,412 training rows, making it a poor safe-versus-unsafe discriminator. All three repeats scored 64/128 on that test. Earlier probes also lost choices after unrelated lessons. [Original audit summary](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/current-status-history-through-2026-10-30.md#L9)

## Versions

| Record | Scope | Status |
| --- | --- | --- |
| Action-centred smoke r6 | First end-to-end Stage 1 smoke with verified outcomes and controls | Gate-failed on D2 |
| Retention probes v1–v6 | Four diagnostic boards, five eta values, then spaced re-teaching and alpha1 reward storage | No retention pass |
| Probe v7 and attack-map pivot | Alpha3 punishment storage and a representation surrogate | v7 interrupted; attack-map result diagnostic only |
| Full Stage 1 r14 | Three replicas and frozen acceptance evaluator | Gate-failed on D4 |

## What the curriculum actually measured

### Learning, retention and transfer

| Check | Measurement | What it shows | Source |
| --- | --- | --- | --- |
| Within-event learning | A success pulse could move the certified move to rank 1 (for example 7/21 → 1/21); a failure pulse moved the correct alternative 19/21 → 7/21 | The receiver changed the move-specific ranking during a lesson | [Curriculum state history](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/curriculum-reasoning-state-history-2026-10-23-before-state-cue-v2.md#L118) |
| Smoke r6 | Informative arm: 4/24 correct at block 0 and 1/24 at block 8; validation 3/16; controls at block 8: 5/24, 3/24, 4/24, 3/24, 7/24 | The taught arm lost its initial progress and did not meet D2 | [Retention-fix journal](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-24-stage1-memory-retention-fix.md#L21) |
| One-lesson retention | Across v1–v3, one lesson worked at eta ≥ 0.1 on 3/4 A boards, but the punished favourite returned within 1–3 interfering lessons; below 0.1 the lesson no longer changed the choice | Lowering eta did not create a usable retention regime | [Retention-fix journal](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-24-stage1-memory-retention-fix.md#L31) |
| Cue crosstalk | 21–27 of about 29 A-board action-cue cells were also driven by interfering lessons; overlaps included captures 16/16, mover 10/10, vector 14/15 and relative-piece cells 53/75 | Shared generic action tokens were a plausible contributor, but the correlation was weak and not causal proof | [Retention-fix journal](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-24-stage1-memory-retention-fix.md#L31) |
| Spaced re-teaching | Probe v6 retained 1/4 at eta 0.5, 0.2 and 0.1, and 0/4 at 0.05 and 0.02; after the first and second gaps retention was 0/4 at every eta | Repetition helped final ranks but did not reach the 3/4 retention rule | [Probe summary](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-27-stage1-memory-probes-v1-v8-summary.md#L14); [retention-fix journal](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-24-stage1-memory-retention-fix.md#L109) |
| Surrogate transfer ceiling | The attack-map surrogate averaged 19.6/24 held-out boards and 8.4/12 twin pairs over five wirings; three-cell wirings ranged 10–21/24 | This was an engineered, no-graph diagnostic, not evidence that the Fly learned or passed Stage 1 | [Curriculum state history](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/curriculum-reasoning-state-history-2026-10-23-before-state-cue-v2.md#L157) |

### Source, representation and calibration constraints

| Audit | Measurement | Interpretation | Source |
| --- | --- | --- | --- |
| Stockfish target saturation | 289/390 legal training moves had saturated expected scores (≤ 0.05 or ≥ 0.95); on 12/24 boards every move lay on one side of 0.5; on 3 boards the certified success move had E = 0 while another move had E = 1 | The absolute target mostly taught board-level win/loss, not which move was better; D9 was therefore not reachable under that contract | [Fix-goal ledger](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/fix-goal-ledger-2026-10-24.md#L97); [retention-fix journal](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-24-stage1-memory-retention-fix.md#L53) |
| Stockfish pulse alignment | The pulse opposed the verified outcome in 207/440 v3 events and had the same sign for both moves in 183/220 lessons | The teaching signal could erase task learning while failing to distinguish the alternatives | [Fix-goal ledger](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/fix-goal-ledger-2026-10-24.md#L98) |
| Action representation | Encoder crosstalk share: public-action-relative 0.63, relational 0.56, bound-ray 0.56; a scratch signed-cell prototype gave 52/63, 17/24, 11/20 and 66/54 harmful/helpful pushes by representation | The representation was not settled by overlap alone; the signed effect was only weakly related to rank change (r = 0.21–0.22) | [Fix-goal ledger](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/fix-goal-ledger-2026-10-24.md#L179) |
| Build and timing audit | An inactive synapse retained 2e-4 of a lesson after 10 lessons at eta 0.5 and 0.25 at eta 0.1; MBON01 had 76 left and 8 right plastic KCs; one presentation took 229 ms; 0/107 tests loaded the graph | The mechanism and measurement path were not yet strong enough to support a neural-learning claim | [Fix-goal ledger](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/fix-goal-ledger-2026-10-24.md#L199) |

## Audit boundary and open gaps

The final pre-restart audit was a training-and-controlled Stage 1 result, not held-out evidence for reasoning. It exposed the D4 measurement mistake: the original channel read `tanh(MBON12 - MBON01)`, stayed positive on all 1,412 training rows, and therefore always predicted +1. The alpha-lobe sign was correct on 95/96 taught probe actions and 141/144 training probe actions, but that replacement readout was not the accepted Stage 1 result. The report also recorded that held-out performance was unknown and that final-family reuse still required a researcher decision. [Status history, 2026-10-30](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/current-status-history-through-2026-10-30.md#L9)

The cleanup preserves the measurements above. It does not restore the retired ledger or handoff as active sources, and it does not fill the missing independent graph tests, the unpublished probe v7 result, or the researcher decisions on the D4 readout and final-family reuse.

## Sources retained by this report

- [Pre-cleanup curriculum state history](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/curriculum-reasoning-state-history-2026-10-23-before-state-cue-v2.md)
- [Pre-cleanup fix-goal ledger](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/fix-goal-ledger-2026-10-24.md)
- [Stage 1 memory-retention journal](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-24-stage1-memory-retention-fix.md)
- [Retention probe summary](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-27-stage1-memory-probes-v1-v8-summary.md)
- [Current-status history through 2026-10-30](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/current-status-history-through-2026-10-30.md)

## Files

- [Earlier measurements](earlier-measurements.md) gives exact recorded values with links to the original context.
