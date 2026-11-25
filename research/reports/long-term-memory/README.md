# Long-term memory proposal and live comparison

## Result

All three systems that received true feedback ranked the taught answer first for 4/4 items in the final check. One system used a lookup table that recalled an answer only when given the same key. A second used the model's activity, and a third used both. The lookup and combined systems each chose the taught answer on 23/24 practice trials after one answer changed. Those practice scores mixed two memory states. For Volume 2, *The Classroom*, this pilot shows how the parts work together on four assigned answers and leaves transfer to unfamiliar chess positions untested.

## Versions

| Version | Date | What changed | Result |
| --- | --- | --- | --- |
| Proposal | 2026-11-01 | Defined learning, retention, interference and reversal questions. | Proposal only; no direction was approved by these pages. |
| Live comparison | 2026-11-01 | Compared memory-only, Fly-only and combined readouts with controls. | All informative systems finished 4/4; no neural-score benefit or unfamiliar-cue transfer followed. |

## What was tested

The live comparison used one development seed, four arbitrary associations, a shortened delay and a shared graph-derived sparse relay. It compared memory-only, Fly-only, combined and control readouts under the recorded fixture. Exact lookup has no cross-key inference, so the result cannot establish transfer or calibrated chess strength.

In practice before the answer changed, the combined, lookup and activity-only systems got 95/96, 93/96 and 95/96 choices right, respectively. After the change, the activity-only system got 12/24 right during practice. The later audit checked all six conditions, 720 trial records, 4,280 local update frames and 144 item checks. Its run took 35.25 seconds and used 110.84 MiB peak sampled memory. The software suite passed 761/767 checks, with six known archive path failures.

The scoping review asked how the model could remember one answer while it learned another and still change the first when the consequence changed. It identified three possible ways to help. Local control of updates could limit which visual connections change. Inhibition through APL could make different inputs easier to distinguish. A slower memory state, such as the proposed Orb2 lead, could protect a stored change. The review did not select a mechanism. It called for source evidence on the exact cells, receptors and compartments before writing a test.

## What went wrong

- The pilot scored the first move, updated memory, then scored the second move during practice. This affects the 96 acquisition choices and 24 reversal choices per condition. The checks between phases kept memory fixed. The later rule requires every move in a choice to use the same memory state.
- The same session wrote the pilot and the audit. The audit reconstructed the calculations separately and counted 144 answers after the team fixed it to reject missing answers.
- The scoping review found that the first blueprint could let final confirmation data influence checkpoint selection. The corrected blueprint requires choosing the checkpoint on development and validation data before opening the final families. Any later revision needs new final families.

## Files

- [Live comparison plan](../../../documentation/design/neural-learning/long-term-memory.md)
- [Raw measurements](results-v1/metrics.json) and [replay arithmetic](audit-v1.json)
- Source findings: [proposal at the baseline tag](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/reports/long-term-memory-proposal-2026-11-01/README.md) and [live comparison at the baseline tag](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/reports/long-term-memory-v1-live-comparison-2026-11-01/README.md).
