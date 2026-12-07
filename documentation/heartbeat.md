# Heartbeat

A script on the laptop rewrites this page and pushes it every 2 hours, and within 5 minutes of any change to [`heyclaude.md`](../heyclaude.md). It reports the runs in progress, their last lines and any failures. The researcher asked for it on 2026-12-06 (`heyclaude.md`, commit 2fdfd4e). Results and verdicts stay in [current status](current-status.md).

## Researcher instructions seen

- 2026-12-07 18:34: commit cfff765f changed `heyclaude.md`. Received automatically; Claude reads it at its next check and answers here.
- 2026-12-07 04:20: commit 2fdfd4e (remote monitoring). Acknowledged. Building the heartbeat script and the `heyclaude.md` watcher now; active experiments keep running.
- 2026-12-06 16:16: commit 1e5b5a7 (memory solution approved). Acted on: dopamine-gain revision recorded in the plan (07bf6d2), fresh smell and chess tests launched.

## Last heartbeat

2026-12-07 18:34, written by the heartbeat script.

- Experiment processes running: 2
- queue final-test: status finished, 25 runs launched, 21 finished (END line), 0 with error output
- queue final86: status finished, 30 runs launched, 30 finished (END line), 0 with error output
- queue stageB84: status running, 13 runs launched, 9 finished (END line), 0 with error output
- queue stageB86: status finished, 15 runs launched, 15 finished (END line), 0 with error output

Latest output lines:
- cap86-ni100-s1.out: seed 1 lesson 95: fast 0.994 after rest 0.937 |w| p50 0.0869 p99 0.6070 max 4.3637
- cap86-ni100-s4.out: seed 4 lesson 95: fast 0.998 after rest 0.971 |w| p50 0.0872 p99 0.6211 max 3.6302
- cap86-ni75-s1.out: END seed 1: right after mean 0.991 min 0.934 <0.90: 0; end mean 0.962 min 0.825 <0.90: 2; test2 drop mean +0.030 max +0.064 >0.15: 0; untaught mean 0.484
- diag86-chess-lostd-s34.out: END seed 34: right after mean 0.850 min 0.650 <0.60: 0; end mean 0.800 min 0.650; test2 drop mean +0.055 max +0.150 >0.15: 1; wall 5816s
- diag86-chess-lostd-s36.out: END seed 36: right after mean 0.850 min 0.750 <0.60: 0; end mean 0.805 min 0.700; test2 drop mean +0.065 max +0.150 >0.15: 1; wall 5806s
- Free memory: 8.2 GB
- Battery: 68%
- Last research commit: 9434cc8 docs(memory): colliding chess moves are near-identical before coding

Verdicts and results: [current status](current-status.md).
