# FlyChess setup and commands

Use this guide to set up the demo or find code and tests. For example, follow the chess input folder from the board renderer to its software checks. [Project map](../README.md#repository-map)

## Set up

Run these from the repository root with Node.js 22 or newer. Install the pinned dependencies, then download the file that describes how the fly's neurons are connected:

```powershell
npm ci
npm run fetch:graph
```

The downloaded file is stored under `.cache/` on your computer.

## Software checks

Run the automated software suite with `npm test`. It checks code behavior and contracts; it does not measure whether the model learns or reasons. `npm run test:flybench` runs the FlyBench subset.

## Demo

Run `npm run play`, then open the address it prints in your browser. The default is `http://127.0.0.1:4173`. The demo uses an untrained model that looks one move ahead. It shows how the interface and move selection work.

The [record-only fixture](../documentation/design/puzzle-learning/record-only-round.md) shows how the program saves a feedback record without changing memory.

## Research runs

Read [current status](../documentation/current-status.md) before choosing an experiment. Its registration names the command, input identities, limits and output location. Run one full graph job at a time. Use the [Python actions guide](../python%20actions/README.md) to inspect a registered job.

The supervised training runner is an engineering baseline, not endogenous biological learning. It uses a historical dataset with the current trainer and does not reproduce the archived run. Its entry point is `npm run train`; see [baseline design and limits](../documentation/design/supervised-baselines/low-memory-training.md) before using it. `npm run evaluate -- --checkpoint DIRECTORY --fen "FEN"` evaluates criterion predictions without move search.

## Code map

<!-- directory-map -->
| Directory | What it contains |
| --- | --- |
| [`src/`](src/README.md) | The implementation. Start in [`runtime/`](src/runtime/README.md) for the circuit and graph, [`chess-input/`](src/chess-input/README.md) for how a board becomes input, or [`neural-learning/`](src/neural-learning/README.md) for memory and how activity becomes move scores. [`browser/`](src/browser/README.md) holds the demo page. |
| [`scripts/`](scripts/README.md) | The entry points that call the implementation. Use the topic guides to find graph downloads, puzzle preparation, experiment runners, benchmarks, and independent audit commands. For registered runs managed through Python, use the [run command guide](../python%20actions/README.md). |
| [`tests/`](tests/README.md) | Automated checks for expected code behavior, such as saving and restoring a checkpoint or verifying a feedback record. Test directories follow the topics in the source tree. For measured learning outcomes, use the [research reports](../research/reports/README.md). |
<!-- /directory-map -->

The [source move record](relocation-map.json) records where files went in the earlier reorganization. The [retired vendored search guide](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/.codebase/src/search-and-feedback/vendor/cesp99/README.md) gives its source and license.

The [pre-move source snapshot](../archive/early-development/research/source-archives/codebase-before-2026-10-07/README.md) preserves original bytes and a SHA-256 manifest. Frozen experiments and checkpoint resumes require their matching archived code in a separate checkout; relocated imports change live source identities. New experiments need separately reviewed source pins.
