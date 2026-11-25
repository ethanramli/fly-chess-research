# Existing fly-chess method

CesP99’s chess program uses learned weights to score moves, then searches before choosing one. That design helps distinguish what a chess search can do from what an experiment on learning needs to show. Reviewed 2026-09-28.

## Source and coverage

The pinned implementation is [CesP99 calculation](cesp99-calculation-2026-10-07/README.md). Its code, license and manifest remain beside that review. The public method combines a fly-inspired encoder with a learned policy/value model, then uses search to choose moves. The source does not provide a biological account of the project’s later verified-consequence teaching rule.

## What the implementation supports

The first training stage imitates recorded chess decisions. The second stage uses self-play and search. Those stages can produce a chess-playing policy, but they do not establish that a connectome alone learns reusable concepts, preserves lessons, or reasons on unfamiliar boards.

## Limits that matter here

The implementation leaves the following questions open: how board input maps to verified fly neurons; how credit reaches the responsible action; whether learning survives intervening lessons; and whether success transfers when the board changes. The project therefore treats this source as an engineering baseline and attribution reference, not as a result for FlyChess.

The source also discusses a looming-threat or escape pathway. That is a biological hypothesis to verify against primary anatomy before use, not a license to alter the approved wiring.

## Reuse

Reuse the public code only with its license and attribution. Keep all proposed adaptations in the source-to-solution register, and test them against the approved restart plan. Do not copy the public model’s search or training result into a FlyChess chapter without a linked experiment report.
