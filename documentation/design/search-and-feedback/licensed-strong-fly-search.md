# Volume 1, Experimental Process: Does a licensed search change the choices with the same neural scores?

Ran on 2026-10-07. Result: [search and feedback report](../../../research/reports/search-and-feedback-checks/README.md).

Engineering comparison, separate from endogenous learning. Reuses Carlo Esposito's MIT-licensed browser PUCT at commit 3c83567dfb6fa71cecc1556c75f17c8bb38fd5cf. See [source review](../../../research/literature/cesp99-calculation-2026-10-07/README.md) and [vendor attribution](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/.codebase/src/search-and-feedback/vendor/cesp99/README.md).

The adapter retains all legal candidates, upstream selection/value perspective/backup/visit selection, and the current neural preferences. It injects no biological mapping, neural delta or pretrained weights. Current leaf evaluation remains explicitly neutral 0; single-pass board policy and learned position value are missing. Reproducing search mechanics does not reproduce cesp99's trained model strength or speed.

Bounds cover simulations, graph evaluations, nodes, traversal depth and a soft deadline. An unfinished traversal is discarded without backup; the scratch board is discarded on interruption. Real position/history and persistent neural memory must remain frozen. Completed traces record move sequence, leaf position, estimated value and task; they are not verified feedback. Unknown verification supplies no teaching event. Full trace replay and independent consequence certificates remain required before integration into teaching.

For the paired graph comparison, freeze sources, graph/annotations, memory checkpoint, encoder/readout, task, candidate set, evaluation/simulation/depth/node budgets and pacing. Compare baseline versus learned memory with learning disabled; preserve complete raw traces, certificates and resource metrics. All-legal versus forcing-shortlist searches are different workloads and must not be labeled pure implementation speedups. Keep graph experiments serial, heap 256 MiB/duty 0.5 and 768 MiB RSS/256 MiB free guards.
