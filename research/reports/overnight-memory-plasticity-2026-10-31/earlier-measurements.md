# More measurements from the synthetic memory assay

One synthetic setting passed 28/28 checks of initial learning. Later checks asked whether the learned answer survived conflicting practice and whether the model could change one answer while keeping the other. The saved numbers below show where those checks failed.
[Main report](README.md)

## Acceptance plan

- Gate 1 passes 28/28. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/reports/overnight-memory-plasticity-2026-10-31/acceptance-plan.md#L236)
- 3. `rho = 0.5`: Gate 1 about 0.41, marginal. `R` at that cell about 0.63: small gain. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/reports/overnight-memory-plasticity-2026-10-31/acceptance-plan.md#L256)
- Loop 4 condition: Gate 3's count is unchanged at 22, but `R` improved in every conflicting gated cell (0.87 to 0.87, 0.64 to 0.69, 0.61 to 0.64, 0.19 to 0.31), so `rho = 0.5` runs as declared. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/reports/overnight-memory-plasticity-2026-10-31/acceptance-plan.md#L262)
- Gate 1 0, Gate 2 2, Gate 3 22, Gate 4 0. `mNorm_A(T1)` 0.34 (predicted about 0.36). `R` at `q=0.25` conflicting, `w=0`: 0.64 (predicted about 0.70), against 0.61 for family 1. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/reports/overnight-memory-plasticity-2026-10-31/acceptance-plan.md#L262)

## Assay correction proposal

- Do not retroactively award READY or turn 11/28 into a successful 11/26. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/reports/overnight-memory-plasticity-2026-10-31/assay-correction-proposal.md#L13)

## Assay spec

- `--mode grid` runs all 108 cells for one rule. `--seeds h2` uses `nKC=400, s=40`. Others 200/20. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/reports/overnight-memory-plasticity-2026-10-31/assay-spec.md#L183)

## Pre data corrections

- `local-gated-v1` &#124; 0.99998 &#124; 0 [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/reports/overnight-memory-plasticity-2026-10-31/pre-data-corrections.md#L67)

## Additional saved measurements

### Software checks for the capacity fixture

- Required npm suite:618/624 pass,6fail at old historical paths now archived. Complete stdout/exit receipt preserved, no unrelated repair. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-31-memory-fixture-capacity-and-audit.md#L19)
