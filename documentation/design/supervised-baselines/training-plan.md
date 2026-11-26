# Volume 1, Experimental Process: Can a score sheet teach chess evaluation?

Historical draft from September 2026, superseded by the [approved restart plan](../research-goals/restart-plan-2026-10-30.md). Its question was whether a score sheet could teach a chess evaluator from scratch. The research question changed on 2026-10-10. Use the [current research goals](../research-goals/README.md) for the approved direction.

## What to compare

1. Train one model to predict moves and measure its unaided choices.
2. Use that model in sequential search with a fixed budget.
3. Train a second evaluator from scratch to predict a score for each aspect of a board. Run it with the same search budget.

If the comparison includes Stockfish targets, give that condition its own label. Use the same game families, compute and parameter budgets wherever possible. Record the input, output, simulator, code version, hardware and every source of help the model gets.

## What would count

Define the score sheet's criteria, perspective, scale, labels and reliability before choosing data. Keep game families separate for training, validation and final testing. Before opening the final games, agree on the cutoffs and choose the checkpoints on validation data. The draft did not set the cutoffs or a launch command.

On unfamiliar boards, check each criterion, move quality, legal move rate and tactical errors. Include combinations of familiar patterns in the final families. Test with search off and at a fixed budget. Track latency, memory, compute and uncertainty across seeds. If full games are included, record the opponent settings, openings and colors.

## Inputs and permissions

Use licensed game and connectome records. Check privacy, approval and consent before collecting any human games. Website play, live rating, online learning, explanations and pondering need separate tests.

The [sparse training plan](low-memory-training.md) and [dataset contract](dataset-format.md) document the available software comparison. Neither sets the missing cutoff for this draft.
