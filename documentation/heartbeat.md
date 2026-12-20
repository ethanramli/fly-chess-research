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

2026-12-20 18:00, written by the even-hour script.

- Experiment processes running: 2 (run.py, stage_b87_dense.py)

Latest output lines:
- eyes-v2-arms-2026-12-20/arm-shuffle.out: DELAY seed 37 : 400000 steps, first 10 drop from right after mean +0.000 max +0.000
- eyes-v2-arms-2026-12-20/build-e2k-train.out: shard 0: rows 19000 elapsed 2515s
- eyes-v2-arms-2026-12-20/arm-shuffled-wiring.out: SAVEW C:\Users\ethan\Documents\fly-chess-research\runs\eyes-v2-arms-2026-12-20\arms\shuffled-wiring\savew-s37.npz
- eyes-v2-arms-2026-12-20/arm-nofb.out: SAVEW C:\Users\ethan\Documents\fly-chess-research\runs\eyes-v2-arms-2026-12-20\arms\nofb\savew-s37.npz
- rival-checks-2026-12-20/learn-s37-v2-shuffled-g1-1e-3.out: }
- rival-checks-2026-12-20/learn-s37-v2-shuffled-g1-1e-2.out: }
- Free memory: 3.4 GB
- Battery: 59%

Recent research commits:
- 5edd0ac 2026-12-20 15:15 docs(reasoning): Eyes v2 arms rules v2 adds a piece-count split before scoring
- 31c8577 2026-12-20 15:08 docs(reasoning): rival checks leave only the view; every Phase A arm now runs on Eyes v2
- a1540ff 2026-12-20 14:24 chore(heartbeat): status 2026-12-20 14:24
- 24e2a60 2026-12-20 14:00 chore(status): even-hour status 2026-12-20 14:00
- 4562732 2026-12-20 12:55 feat(reasoning): ridge cross-check of the learner, rules written before it runs

## Last heartbeat

2026-12-20 18:25, written by the heartbeat script.

- Experiment processes running: 0
- No queue manifests changed in the last 48 hours.

Latest output lines:
- b98-final-stack-ni87-s55.out: seed 55 lesson 8: fast 0.999 after rest 1.000 |w| p50 0.0104 p99 0.0913 max 0.3325
- b98-final-stack-ni87-s53.out: END seed 53: right after mean 0.993 min 0.967 <0.90: 0; end mean 0.962 min 0.914 <0.90: 0; test2 drop mean +0.029 max +0.066 >0.15: 0; untaught mean 0.508
- b98-final-stack-ni87-s54.out: END seed 54: right after mean 0.991 min 0.952 <0.90: 0; end mean 0.959 min 0.888 <0.90: 1; test2 drop mean +0.033 max +0.068 >0.15: 0; untaught mean 0.448
- b98-final-stack-ni81-s54.out: END seed 54: right after mean 0.993 min 0.976 <0.90: 0; end mean 0.966 min 0.925 <0.90: 0; test2 drop mean +0.029 max +0.054 >0.15: 0; untaught mean 0.473
- b98-final-stack-ni81-s52.out: END seed 52: right after mean 0.993 min 0.969 <0.90: 0; end mean 0.965 min 0.924 <0.90: 0; test2 drop mean +0.031 max +0.061 >0.15: 0; untaught mean 0.517
- Free memory: 3.3 GB
- Battery: 59%
- Last research commit: 5edd0ac docs(reasoning): Eyes v2 arms rules v2 adds a piece-count split before scoring

Verdicts and results: [current status](current-status.md).
