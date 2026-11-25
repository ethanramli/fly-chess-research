# Move search and feedback checks

These tools audit saved traces and inspect cue controls. Use the [search and feedback plans](../../../documentation/design/search-and-feedback/README.md) for the scope of each result.

| Tool | Use |
| --- | --- |
| [Pipeline trace audit](audit-pipeline-traces.mjs) | Replay candidate and consequence records against the declared search limits. |
| [Capture family audit](audit-capture-retention-dataset.mjs) | Check the capture task and split described in its data contract. |
| [Nearest-cue audit](audit-capture-retention-nearest-cue.mjs) | Check whether cue similarity supplies a shortcut. |
| [Role ablation audit](audit-capture-retention-role-ablation.mjs) | Check sensitivity to the roles supplied in the input. |

[Scripts](../README.md) · [Search and feedback results](../../../research/reports/search-and-feedback-checks/README.md)
