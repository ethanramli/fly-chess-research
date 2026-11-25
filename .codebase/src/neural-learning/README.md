# Neural feedback and memory

This code handles what feedback can change, what memory a test saves, and how activity reaches a move score. Start with the [neural-learning plans](../../../documentation/design/neural-learning/README.md) for the experiment and its controls.

| Code | What it does |
| --- | --- |
| [Mushroom-body mapping](mushroom-body.mjs) and [reversal memory](reversal-memory.mjs) | Map the cells and apply the registered connection-change rule. |
| [Recorded assay](memory-assay-recorded.mjs), [receipt checker](memory-assay-checker-v2.mjs) and [separate replay](memory-assay-record-audit.mjs) | Save a synthetic trial and check the exact activity and changes it recorded. [Assay plan](../../../documentation/design/diagnostics/synthetic-memory-assay.md) |
| [Neuron reader](neuron-reader.mjs) and [cell list](neuron-reader-cells.json) | Copy the final activity of named cells. [Reader design](../../../documentation/design/neural-learning/neuron-reader.md) |
| [Move chooser](move-chooser-v1.mjs) and [score contract](move-score-contract-v1.json) | Rank legal moves from unchanged memory. The contract is disabled pending the required memory test. |
| [Transfer evaluator](transfer-evaluation-v1.mjs) | Detect exact repeats and scoring changes. Compare against recalling similar boards. |
| [Episodic memory](episodic-consequence-memory.mjs) | Store a verified consequence for an exact input. It changes an external table. [Comparison report](../../../research/reports/long-term-memory/README.md) |

[Source guide](../README.md) · [Software checks](../../tests/neural-learning/README.md)
