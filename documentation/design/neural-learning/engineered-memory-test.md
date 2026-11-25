# Volume 2, chapters 3 and 5: engineered memory and unfamiliar chess choices

This plan gives the circuit a disclosed external memory and tests whether stored associations help on new legal positions. It matters because assisted recall must be separated from reasoning by the fly. The report's fixed gates decide whether this line continues; a pass does not establish brain-only learning or reasoning.

This is the single plan for the disclosed external-memory line. Results belong in the [engineered-memory report](../../../research/reports/engineered-memory-test/README.md). No run is authorized without the researcher's approval. The current design is exploratory, not evidence of reasoning or a brain-only result.

## Versions

| Version | Status and unique decision |
|---|---|
| v2 | Twin pairs; 96 experience and 38 new pairs; 5,177 Kenyon-cell features; capacity 256; k=3, inverse-distance weighting; seeds 5101–5103; gate 77/96 seen and 25/38 new, plus a 10,000-resample game bootstrap. Built synthetically; no brain run. |
| v3 | Real positions and every legal move; 388 practice and 184 new positions; capacity 512; seeds 6101–6103; gate 96/184 and a 9-position comparator margin. |
| v4 | Audited cache, certificates, schedules and numeric `pairGate`; 21,054 rows and 2,048 capacity. Exploratory because the 9-position margin exceeds the power calculation's 26.9–52.7-position MDE. |
| v5–v7 | Practice/test partitions, frozen key selection, retention probes and capture-choice variants. The [report](../../../research/reports/engineered-memory-test/README.md) owns their results and exact versions. |
| v8 (latest) | Every known-certificate capture from 750 practice positions, 2,509 slots (991 safe, 1,518 unsafe; 21 unknown king captures excluded), K3 centred over legal moves, k=3, capacity 4,096, seeds 6101–6103. The candidate set is externally filtered captures; piece-value, all-legal, raw-pc and random-pc results are descriptive. |

## Current conditions and cutoff

The fly receives Eyes v2 input and an 8-step read-only pass. The external `NearestEpisodeMemory` stores the delivered feature vector and checked outcome, never teacher certificates or unchosen moves. It uses Euclidean distance, three nearest entries, `1/distance`, exact-match replacement, and capacity 4,096. Graph, raw-eye, random-feature, shuffled-label and no-memory arms share the fixed experience tape. A rewired graph does not exist and is not claimed.

For v8, exclude any test board whose piece-field key repeats a practice, v4, v5, v6 or v7 test board. Hash retained `freshTest` IDs before any brain pass. Run only after partition, certificates, ledger and permutation audits. `judgeV8` is fixed before reading the result. The piece-value rule is P=1, N=3, B=3, R=5, Q=9. Confirmatory work needs fresh, disjoint games and a new registration.

Historical gates remain fixed: v2 requires at least 77/96 seen and 25/38 new in every seed, with graph beating each comparator by 4 pairs and a positive 95% game-bootstrap lower bound; v3 requires at least 96/184 and a 9-position margin. Do not replace those results with later redesigns.

## Files and command

- v2: `.codebase/src/neural-learning/kc-episodic-memory-v2.mjs`, `engineered-memory-task-v2.mjs`, `run-engineered-memory-test-v2.mjs`, and paused `python actions/engineered-memory-test-v2-step.json`.
- v3: `engineered-memory-task-v3.mjs`, `run-engineered-memory-test-v3.mjs`, and paused `python actions/engineered-memory-test-v3-step.json`.
- v8: `engineered-memory-task-v8.mjs`, `run-engineered-memory-test-v8.mjs`, and `audit-engineered-memory-test-v8.mjs`; its worker reuses v7.

After approval only: set the selected registration's `"paused"` to `false`, then run `fly.cmd --config "python actions/<registration>.json" plan <name>` and `start <name>`. Never infer approval from a passing synthetic test.

## Limits

The store can do the choosing. A pass would show only that this disclosed retrieval rule helps on its registered unfamiliar-board task. It would not show learning inside the fly, wiring-specific causation, biological realism, transfer across unrelated concepts, or reasoning. Keep raw outputs and numeric results in the owning report.
