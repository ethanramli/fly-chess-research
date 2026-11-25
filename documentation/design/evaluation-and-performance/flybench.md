# Volume 5, Chess: how FlyBench compares frozen players

Ran on 2026-10-10. Result: [performance and evaluation report](../../../research/reports/performance-checks/README.md).

FlyBench pairs fixed versions of chess players across the same openings and records each completed game. Use it to compare those versions under the same clock and rules. The [calibration plan](elo-calibration.md) defines what those games can say about strength.

Start with the untrained benchmark below. Use the paired openings and fixed opponents. Accept the record only if the audit reproduces legal moves and outcomes under the pinned game rules. The calibration plan supplies the separate strength comparison.

## Run and frozen defaults

From the repository root, check authoritative active processes, then use a new output directory:

```powershell
npm run flybench -- --stockfish .codebase/vendor/stockfish/sf-19/extracted/stockfish/stockfish-windows-x86-64-universal.exe --out runs/flybench-untrained-v1
```

Defaults: 50 games; initial rating 1000/RD 350; seed 47; Stockfish 100ms/move; one thread; 32 MiB hash; pondering off; duty 0.5; 400 played plies after each opening. The default is the existing untrained all-legal one-ply fly with learning disabled. Generate and pin 25 seeded legal six-ply openings with colours swapped, or supply `--openings PATH_TO_JSON` (an array of UCI move arrays). Do not select from frozen final research families or tune on scored games.

The source review recorded Stockfish's calibration against the CCRL 40/4 rating list at 120 seconds plus one second per move. This pilot uses a different time limit. [Calibration plan](elo-calibration.md)

After each colour-swapped pair, apply Glicko-1 to both games as one period; a pending half-pair does not enter the rating. The default ladder is supported Stockfish settings 1320–3190, but the result is nominal Stockfish-setting strength, not [Chess.com](https://support.chess.com/en/articles/8566476-how-do-ratings-work-on-chess-com), Lichess, FIDE or measured local Elo. Fifty games are a pilot; all-win/all-loss results are unbracketed and prior-dependent. `result.json` records decimal estimate, unrounded RD, approximate `rating ± 1.96 RD`, counts and completion. Use `--references PATH_TO_JSON` only for a declared measured pool; v1 does not fit or validate calibration.

## Player contract and chess rules

An adapter supplied with `--adapter PATH_TO_MODULE` exports:

```javascript
export async function createPlayer({ seed, pace, guard }) {
  return { name, files, identity, reset, choose };
}
```

`identity()` must hash actual graph, model, memory, encoder, readout, policy and configuration state. `reset()` clears transient state while preserving declared memory. `choose(game)` receives a separate board with complete history, does not learn or consult Stockfish, and preserves sparse serial execution and guard/duty settings. The runner checks identity before/after moves and reset, validates legal actions, and records `protocol.json` with source, snapshot, engine, openings, seed and settings. No learned snapshot is substituted silently.

Chess.js 1.4.0 handles legal actions and full history. Threefold repetition and fifty-move draws are claimed automatically; checkmate, stalemate and insufficient material are scored. Engine scores do not adjudicate. Resource guards, ply caps, illegal actions and UCI timeouts interrupt without a score; a synchronous Fly evaluation cannot be preempted by a soft deadline. This protocol has no Fly chess-clock forfeits.

## Records, audit and recovery

Write `protocol.json`, atomic `state.json`/`result.json`, streamed `uci.jsonl`/`moves.jsonl`, and complete `game-NNN.pgn` files. Checkpoint moves; publish scores and pair ratings atomically. Record CPU/wall time, Node peak RSS and sampled combined runner/engine RSS. The `768 MiB` combined and `256 MiB` free-memory guards act at observation points; child RSS samples at least two seconds apart are not a hard peak guarantee.

Resume with unchanged options into a new directory:

```powershell
npm run flybench -- --stockfish .codebase/vendor/stockfish/sf-19/extracted/stockfish/stockfish-windows-x86-64-universal.exe --out runs/flybench-untrained-v1-resumed --resume runs/flybench-untrained-v1/state.json
node .codebase/scripts/evaluation-and-performance/audit-flybench.mjs --state runs/flybench-untrained-v1-resumed/state.json --out runs/flybench-untrained-v1-resumed/audit.json
```

Resume rejects changed protocols/sources/snapshots, replays scored games and recomputes ratings. `resume-input.json` preserves original state and `interrupted-game.json` preserves the unfinished attempt. That attempt restarts after clearing engine hash and Fly transient state; Stockfish randomness is not serialized, so this is game-boundary—not identical mid-game—recovery. Completed games cannot receive duplicate scores. `.cache/flybench.lock` serializes FlyBench instances but does not detect other graph experiments; verify its PID before removing a stale lock.

The read-only auditor checks pins, legal replay, histories, colours/opponents, terminal results, frozen identity receipts and reconstructed ratings. `npm run test:flybench` checks Glicko arithmetic, uncertainty, draw/repetition/perspective and UCI failures; the pinned Windows binary additionally exercises synthetic games, recovery, PGNs, replay and tamper rejection. Other platforms skip that binary-specific check. Primary sources are [Glickman's specification](https://www.glicko.net/glicko/glicko.pdf), [Stockfish UCI options](https://official-stockfish.github.io/docs/stockfish-wiki/UCI-Protocol-and-Stockfish-Commands.html), [Stockfish rating context](https://official-stockfish.github.io/docs/stockfish-wiki/Stockfish-FAQ.html#the-elo-rating-of-stockfish), and the [implementation record](../../../archive/early-development/research/reports/flybench-software-2026-10-10/README.md); claims and pinned sources are tracked in the [source register](../../../research/literature/source-solution-register.md).

## Optional Nova condition

`--nova ONNX_PATH` is a separate v2 opponent and never shares a scale automatically. Fetching pins Hugging Face revision `018627575b71c9c17e9e5cc207c1b87db057dfbc` and both ONNX hashes. The [Nova model card](https://huggingface.co/novachess/novachess-engine), [official repository](https://github.com/novachessai/novachess-engine) and [research license](https://huggingface.co/novachess/novachess-engine/blob/main/LICENSE) define the external artifact. The raw-policy conditioning number is not a rating; the runner rejects Nova without a declared measured `--references` pool. WASM `onnxruntime-web` is used because the Windows native binding failed to load. The model files total about 399 MB; preflight requires 420 MiB process-RSS headroom and 256 MiB free memory under the existing 768 MiB/256 MiB guards. Static review only: no Nova inference or Fly game has run, so compatibility, memory use and legal indexing remain unverified.
