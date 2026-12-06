# Heartbeat

A script on the laptop rewrites this page and pushes it every 2 hours, and within 5 minutes of any change to [`heyclaude.md`](../heyclaude.md). It reports the runs in progress, their last lines and any failures. The researcher asked for it on 2026-12-06 (`heyclaude.md`, commit 2fdfd4e). Results and verdicts stay in [current status](current-status.md).

## Researcher instructions seen

- 2026-12-07 04:20: commit 2fdfd4e (remote monitoring). Acknowledged. Building the heartbeat script and the `heyclaude.md` watcher now; active experiments keep running.
- 2026-12-06 16:16: commit 1e5b5a7 (memory solution approved). Acted on: dopamine-gain revision recorded in the plan (07bf6d2), fresh smell and chess tests launched.

## Last heartbeat

2026-12-07 06:37, written by the heartbeat script.

- Experiment processes running: 9
- queue final-test: status finished, 25 runs launched, 21 finished (END line), 0 with error output
- queue final86: status finished, 30 runs launched, 30 finished (END line), 0 with error output
- queue stageB84: status running, 13 runs launched, 9 finished (END line), 0 with error output
- queue stageB86: status finished, 15 runs launched, 15 finished (END line), 0 with error output

Latest output lines:
- diag86-shuffle-s45-rf92.out: seed 45 lesson 35: fast 0.486 after rest 0.525 |w| p50 0.1179 p99 0.5126 max 0.9492
- diag86-shuffle-s44-rf91.out: seed 44 lesson 35: fast 0.617 after rest 0.693 |w| p50 0.1166 p99 0.5173 max 0.8676
- diag86-shuffle-s45-rf91.out: seed 45 lesson 35: fast 0.393 after rest 0.358 |w| p50 0.1197 p99 0.5099 max 0.8907
- diag86-chess-init0-s35.out: seed 35 lesson 4: fast 0.800 after rest 0.800 |w| p50 0.0035 p99 0.0889 max 0.4321
- diag86-chess-init0-s34.out: seed 34 lesson 4: fast 0.800 after rest 0.800 |w| p50 0.0037 p99 0.0884 max 0.3254
- Free memory: 6.8 GB
- Battery: 70%
- Last research commit: a9827a1 docs(memory): smell test with the gate fails shuffled-feedback control on two seeds

Verdicts and results: [current status](current-status.md).
