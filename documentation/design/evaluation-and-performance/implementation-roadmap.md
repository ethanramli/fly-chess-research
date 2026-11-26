# Volume 5, Chess: performance and evaluation route

Start with the [puzzle-learning checks](../puzzle-learning/feedback-quality-gate.md), [frozen transfer test](../puzzle-learning/stability-transfer-assessment.md) and independent replay. Keep the chess rating work behind those checks. Then test each speed change against identical work with the earlier software. [Recorded performance](../../../research/reports/performance-checks/README.md)

## Order and stop points

| Stage | Deliverable | Stop condition |
|---|---|---|
| 0 | Verified puzzle-learning evidence | Existing gates, controls, memory causality and independent audit pass |
| 1 | Frozen inference profile and snapshot identity | Reproducible baseline and immutable manifests |
| 2 | Faster equivalent inference | Choice, numerical, learning and matched-latency checks pass |
| 3 | Evaluation cache and resumable search | Identity/history checks and bounded resume are correct |
| 4 | Pondering controller | Hit/miss handover, cancellation and quality are measured |
| 5 | Complete-game runner and snapshot registry | Legal games, frozen learning and recovery audit pass |
| 6 | Reference-pool calibration | Connected measured pool, uncertainty and fit diagnostics pass |
| 7 | Cheaper benchmark predictor | Held-out validation beats the declared baseline |

The one-pass action decoder is a separate research branch: it changes representation and learning, so it needs new anatomical justification, controls and transfer evidence. These increments do not authorize an experiment.

## Build the shared foundation

Use the existing sparse receiver and adapters without changing frozen experiments: `.codebase/src/lowram/trainer.mjs`, `mapped-puzzle-brain.mjs`, `dual-valence-puzzle-brain.mjs`, `monte-carlo-puzzle-search.mjs`, `experimental-puzzle-search.mjs` and `storage.mjs`. Existing puzzle paths do not establish a whole-game search service. Add root `package.json` commands only when their scripts exist.

First profile one brain at a time with `node --max-old-space-size=256`, CPU duty `0.5`, the existing guards, pinned model/source/seed/hardware and positions excluded from final test families. Separate cold load, warmup, initialization, encoding, forward recurrence, readout, ranking, search administration, persistence and intentional rest. Keep raw rows and report median/p95/max latency, CPU/elapsed time and peak RSS; full training duration is not move latency. Compare one optimization at a time and retain the original path as an oracle. Any changed arithmetic order requires frozen tolerances, maximum activity/readout error and all-legal ranking checks, including near ties. Run `npm test` for core changes. Keep an optimization only after measured benefit and resource compliance.

Register immutable snapshots with `formatVersion`, parent/training IDs, exposure count, graph/model/fixed-parameter/memory/encoder/readout/policy/source/training hashes, artifact checksums and creation date. Publish through a new directory, verify every checksum, then atomically append its ID; never acknowledge a partial or overwrite a published snapshot. Evaluation is read-only and checks fixed/memory hashes before and after each game. Test corruption, wrong mappings, reload equivalence, mutation rejection and interrupted publication.

## Cache and resumable search

An evaluation cache stores deterministic model outputs, not search visits. Key it by snapshot identity, complete history (initially starting position plus full move sequence), candidate/task/cue identity and evaluator settings. Use a byte-bounded LRU with entry and total limits, RSS monitoring and immutable returned values. Invalidate on memory, model or configuration change; disable or include a random-state contract for stochastic input. Never cache teaching traces or mutable buffers. Keep logical visits separate from neural-evaluation counts. Test hits, history misses, invalidation, ownership and eviction.

A new `search-session.mjs` must define `create`, `advance({ maxEvaluations, maxNodes, deadline, cancelGeneration })`, `reroot`, `checkpoint/restore` and `close`. Bound node/edge storage and persist identities, history, tree, RNG, counters and budgets. Publish checkpoints only at complete simulation boundaries; otherwise finish the operation or discard it with pre-simulation RNG/counters. Use one side-to-move value convention, explicit unknown leaves and legal replay. Re-root only after validating the actual move/history; discard the tree if identities fail. Test perspective, terminal/unknown handling, every cutoff, capacity and seeded resume.

Pondering uses one serial brain and this session, with bounded time/evaluations/nodes/cache bytes, `node --max-old-space-size=256`, duty `0.5`, RSS `768 MiB` and free memory `256 MiB`. On an opponent event, increment cancellation generation, finish at most the current synchronous operation, reject stale results, validate the move once, then re-root on a hit or start fresh on a miss. Freeze learning during speculation. Measure hit/miss, reused work, cancellation lag, handover latency and quality both at equal compute and realistic clocks; give both players the same permissions.

## Complete games and ratings

Add a bounded engine wrapper only after consulting and registering the pinned engine's official protocol. Pin snapshot, engine binary/network/settings, opening/history manifest, colours, seeds, clock/compute rules, draw/adjudication policy and interruption handling. The initial resource proposal is one engine thread and `32–64 MiB` hash, subject to combined RSS measurement. The board controller owns state; validate every move, preserve repetition/castling/en-passant/promotion history, and distinguish infrastructure failure, ply cap and timeout from chess draws. Stream `moves.jsonl`, PGNs and `games.jsonl`; atomically publish state and idempotent receipts. Use deterministic stubs, then a pinned smoke run, then a frozen pilot. Replay every PGN independently.

Use [FlyBench](flybench.md) for the current runner contract, [calibration](elo-calibration.md) for the measured reference-pool design, and [pondering](pondering.md) for opponent-turn search. Fit a declared draw-aware model on connected reference and Fly games, propagate pair/opening uncertainty and report non-identification rather than forcing a point estimate. For a cheaper predictor, split by training lineage and position family before fitting; keep final families out, compare with an intercept-only baseline, and validate error, bias, interval coverage and supported strength range on untouched groups.

Every increment records exact command, hashes, raw artifacts, failed comparisons and limitations. No new dependency, worker, dense tensor or GPU assumption is accepted without a resource justification. No launch or scientific claim follows from this roadmap alone.

New engine APIs and kernels require the [source register](../../../research/literature/source-solution-register.md) before use.
