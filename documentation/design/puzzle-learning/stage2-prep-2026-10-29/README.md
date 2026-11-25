# Volume 2, To Learn: Can the next input keep the facts the model already received?

## Purpose and pass rule

This preparation page asks whether Stage 2 can preserve earlier learned facts while adding the next task. It changes the input, verifier, and retention checks only after their contracts are explicit. A pass permits an approved implementation review; it does not authorize a learner or graph run.

Ran on 2026-10-29. Result: [input budget and software checks](../../../../research/reports/stage-two-input-budget/README.md).

Start from the researcher's [readiness decision](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/stage2-readiness-2026-10-29.md). The older program could move on only after the registered first-stage decision allowed it. These preparation records do not establish Stage 2 acquisition or transfer.

## Preserve the earlier input

Keep the same stimulated cells and currents for each earlier move. The proposed extra input describes checks and nearby king squares. Give it a separately declared budget. The test used 64 additional cells and 96 total current. The old 128-cell cap covers about 2.5% of 5,177 Kenyon cells. That count is a design comparison and does not select a biological limit.

A zone marked safe here means only that the square is not attacked in the given position. It does not assert that a king may legally escape there. Test any new arrangement of action and zone features before using it.

## Check the consequence

Use node limits so a busy processor cannot change which cases the audit calls unknown. Keep the task, earlier input and later readout distinct. The earlier learner was tied to Stockfish and used a different input from the previous memory experiment.

The proposed test still needs the declared avoid-mate horizon, a clear definition of the misleading move and a justified extra input budget. The current example treats a capture or check that allows a certified mate as misleading. A later experiment requires its own registration and command.

- [Verifier gap audit](verifier-gap-audit.md) identifies missing predicates and the need for a pair verifier.
- [Data chain plan](data-chain-design.md) describes how to preserve the source position and check the changed case.
- [Learner and evaluator gap map](learner-evaluator-gap-map.md) names the unimplemented interfaces.
