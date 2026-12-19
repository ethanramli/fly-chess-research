# Heartbeat

A temporary script on the laptop rewrites this page and pushes it at every even hour (00:00, 02:00, ... 22:00) while the researcher is away (2026-12-10 to 12-16, then from 2026-12-19). Claude writes the first section; the script writes the rest. Results and verdicts stay in [current status](current-status.md).

## What Claude is doing now

Goal (set 2026-12-10): find where the memory stops working, and make it 100 times larger without weakening the science.

Status 2026-12-16 19:20: the capacity study has its answer.
- The memory holds 50 ideas today. The best fly-supported version holds 81: all five final runs on fresh seeds lose 0 (lowest end score 0.913 to 0.933), by a rule written before any 81-idea run. 75 ideas also passed 5 of 5. 87 fails (seed 52 loses 1).
- Gain: at most 1.6 times. The memory alone was not run at 81; it loses 2 at 75, so its own limit is 50 to 74.
- 100 times is out of reach on the fly's real wiring: gradient-trained upper bounds put any fly-supported change at 100 to 150 ideas, and at 500 ideas the best bound still leaves 367 below 0.90. The wall is the 31 fixed-valence MBON types that must separate every idea at once.
- Still running: 87-idea finals on seeds 53 and 54 (lesson 82 of 87, end about 21:00). They cannot change the verdict; they complete the record.

Rules kept: cable power, battery held near 56%; 2 cores outside 22:00 to 04:00; Wi-Fi watch on; even-hour pushes.
Full write-up: research/reports/sparse-consolidating-memory/README.md

<!-- queue -->
2026-12-16 20:10 capacity queue, stage: best stack: finals ni87
alone: s4 lost 9, s1 lost 10
tuning: s4 lost 7, s1 lost 4
label: s4 lost 6, s1 lost 9
combo: s4 lost 2, s1 lost 3
k512: s4 lost 6, s1 lost 5
k512tune: s4 lost 2, s1 lost 4
gate: s4 not finished, s1 lost 4
lobe: s4 lost 7, s1 lost 13
stack: s4 lost 1, s1 lost 4
jobs running: b98-final-stack-ni87-s55
<!-- /queue -->

Note last edited: 2026-12-16 20:10.

## Automatic status

2026-12-20 00:00, written by the even-hour script.

- Experiment processes running: 1 (run.py)

Latest output lines:
- control-wiring-transfer-2026-12-19/shuffled-train-1.out: shard 1: rows 2000 elapsed 267s
- control-wiring-transfer-2026-12-19/shuffled-train-0.out: shard 0: rows 2000 elapsed 260s
- control-wiring-transfer-2026-12-19/eyes-to-kenyon-twins-2.out: shard 2: rows 9000 elapsed 1192s
- control-wiring-transfer-2026-12-19/eyes-to-kenyon-twins-1.out: shard 1 done: 9699 rows
- control-wiring-transfer-2026-12-19/eyes-to-kenyon-twins-0.out: shard 0 done: 9700 rows
- control-wiring-transfer-2026-12-19/eyes-to-kenyon-train-2.out: shard 2 done: 9254 rows
- Free memory: 3.6 GB
- Battery: 59%

Recent research commits:
- fda4162 2026-12-19 23:18 docs(reasoning): control wirings read the twin difference far better at the 256-cell code
- 78ae30c 2026-12-19 23:10 feat(reasoning): control-wiring transfer rules and control cache builder
- 21d5daf 2026-12-19 23:07 docs(reasoning): transfer check finds the memory blocks transfer
- df9af9a 2026-12-19 22:58 docs(reasoning): Phase A pilot lands on No learning; transfer check rules
- 4d045da 2026-12-19 22:49 feat(reasoning): control-wiring readout rules; stage trace takes a control wiring

## Last heartbeat

2026-12-20 00:18, written by the heartbeat script.

- Experiment processes running: 0
- No queue manifests changed in the last 48 hours.

Latest output lines:
- b98-final-stack-ni87-s55.out: seed 55 lesson 8: fast 0.999 after rest 1.000 |w| p50 0.0104 p99 0.0913 max 0.3325
- b98-final-stack-ni87-s53.out: END seed 53: right after mean 0.993 min 0.967 <0.90: 0; end mean 0.962 min 0.914 <0.90: 0; test2 drop mean +0.029 max +0.066 >0.15: 0; untaught mean 0.508
- b98-final-stack-ni87-s54.out: END seed 54: right after mean 0.991 min 0.952 <0.90: 0; end mean 0.959 min 0.888 <0.90: 1; test2 drop mean +0.033 max +0.068 >0.15: 0; untaught mean 0.448
- b98-final-stack-ni81-s54.out: END seed 54: right after mean 0.993 min 0.976 <0.90: 0; end mean 0.966 min 0.925 <0.90: 0; test2 drop mean +0.029 max +0.054 >0.15: 0; untaught mean 0.473
- b98-final-stack-ni81-s52.out: END seed 52: right after mean 0.993 min 0.969 <0.90: 0; end mean 0.965 min 0.924 <0.90: 0; test2 drop mean +0.031 max +0.061 >0.15: 0; untaught mean 0.517
- Free memory: 3.6 GB
- Battery: 59%
- Last research commit: fda4162 docs(reasoning): control wirings read the twin difference far better at the 256-cell code

Verdicts and results: [current status](current-status.md).
