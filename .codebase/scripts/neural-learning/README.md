# Plasticity and memory runners

Use these commands to build input packets, run registered memory tests or audit their saved output. Begin with the [neural-learning plans](../../../documentation/design/neural-learning/README.md). Get the researcher's approval before using a graph runner.

| Tool | Use |
| --- | --- |
| [Conditioning runner](condition-fly.mjs) and [learning validator](validate-learning.mjs) | Exercise the declared learning loop and check its outcomes. |
| [Curriculum association runner](run-curriculum-g0.mjs) and [audit](audit-curriculum-g0.mjs) | Run and independently check the association prerequisite. |
| [Reversal-history runner](run-g0-history-with-pause.mjs) and [audit](audit-g0-reversal-history-diagnostic.mjs) | Check how earlier learning affects a later reversal. |
| [Eye memory runner](run-eye-graph-memory-cubic.mjs) and [audit](audit-eye-memory.mjs) | Test and audit memory on eye-derived inputs under a pinned plan. |
| [Recorded memory assay](run-memory-assay-recorded.mjs) | Save the synthetic fixture's trial and activity records for replay. |
| [Three-board probe](probe-wide-learning-v3.mjs) and [decision rules](apply-three-board-rules-v1.mjs) | Apply the [approved test design](../../../documentation/design/neural-learning/three-board-feedback-test-2026-11-14.md) after launch approval. |
| [Packet builder](prepare-fly-connections-packet-v1.mjs) and [condition worker](fly-connections-memory-v1-worker.mjs) | Prepare and evaluate the own-connections comparison under its pinned configuration. |
| [Brain viewer](brain_viewer.py) | Turn one saved memory snapshot into a single HTML page showing the cells, scores and lesson history behind each move. |
| [Gaze cache builder](build-gaze-cache.mjs) | Rebuild a board folder's Kenyon-cell cache with the landing-square view, in shards, and report its input collisions. |
| [Twin board builder](build-twin-boards.mjs) | Turn a twin-pair file into a certified board folder with a Kenyon-cell cache (v2 or gaze view), in shards. |

Follow a report's recorded command and Git tag to reproduce retired versions. [Scripts](../README.md) · [Python actions](../../../python%20actions/README.md)
