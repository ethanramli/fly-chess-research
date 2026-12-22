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

2026-12-22 18:04, written by the even-hour script.

- Experiment processes running: 8 (code_screen.py, code_screen.py, fetch_restart_game_pgns.py, fetch_restart_game_pgns.py, solve.py, solve.py, code_screen.py, code_screen.py)

Latest output lines:
- lesson-swap-2026-12-22/eyes-to-kenyon-screen.out: arm scaled/real lesson 17 score 0.3500
- lesson-swap-2026-12-22/fly-screen.out: fly done selfcheck 0.00e+00
- lesson-swap-2026-12-22/shuffled-wiring.out: replay_max_abs_diff 0.000000 replay_ok True
- lesson-swap-2026-12-22/shuffled-wiring-scaling.out: shuffled-wiring n_floor 10 floor_share median 0.0009 max_abs_z median 6.269 sat_mean 0.0070
- lesson-swap-2026-12-22/eyes-to-kenyon-scaling.out: eyes-to-kenyon n_floor 2 floor_share median 0.0000 max_abs_z median 5.097 sat_mean 0.0101
- lesson-swap-2026-12-22/fly-scaling.out: fly n_floor 2017 floor_share median 0.3443 max_abs_z median 2.991 sat_mean 0.0851
- Free memory: 4.5 GB
- Battery: 59%

Recent research commits:
- b0cc0b6 2026-12-22 17:30 docs(reasoning): lesson swap check 5 rules: code, wiring mask and exact reader
- 7d6b9e2 2026-12-22 17:03 chore(heartbeat): status 2026-12-22 17:03
- 5263804 2026-12-22 16:57 docs(reasoning): lesson swap adds a scaling check, written before its numbers
- 1aa36a1 2026-12-22 16:18 docs(reasoning): lesson-swap rules for Phase A step 1; heartbeat reports current runs
- c636f25 2026-12-22 16:02 chore(status): even-hour status 2026-12-22 16:00

## Last heartbeat

2026-12-22 19:04, written by the heartbeat script.

- Experiment processes running: 4
- run phase-a-fixes-2026-12-22: status running (started 2026-12-22 18:38:23)
  last output: 2026-12-22 19:03:58 score-eyes-to-kenyon-base start pid 9668
- run fresh-dev-a-2026-12-22: status running (started 2026-12-22T18:11:06)
  last output: (empty)
- run lesson-swap-2026-12-22: status done (started 2026-12-22T16:15:11+07:00)
  last output: {"lesson": 3, "centre": true, "rel": 1e-09, "n": 744, "moves": 760, "fit": 1.0, "score": 0.95, "eig_above": 743}
- run equal-count-check-2026-12-21: status done (started 2026-12-21T01:24:45.227308+07:00)
  last output: 2026-12-21 03:49:46 done: fails
- run eyes-v2-arms-2026-12-20: status running (started 2026-12-20 15:05:55)
  last output: 2026-12-21 01:08:11 done: not ahead
- No queue manifests changed in the last 48 hours.

Latest output lines:
- b98-final-stack-ni87-s55.out: seed 55 lesson 8: fast 0.999 after rest 1.000 |w| p50 0.0104 p99 0.0913 max 0.3325
- b98-final-stack-ni87-s53.out: END seed 53: right after mean 0.993 min 0.967 <0.90: 0; end mean 0.962 min 0.914 <0.90: 0; test2 drop mean +0.029 max +0.066 >0.15: 0; untaught mean 0.508
- b98-final-stack-ni87-s54.out: END seed 54: right after mean 0.991 min 0.952 <0.90: 0; end mean 0.959 min 0.888 <0.90: 1; test2 drop mean +0.033 max +0.068 >0.15: 0; untaught mean 0.448
- b98-final-stack-ni81-s54.out: END seed 54: right after mean 0.993 min 0.976 <0.90: 0; end mean 0.966 min 0.925 <0.90: 0; test2 drop mean +0.029 max +0.054 >0.15: 0; untaught mean 0.473
- b98-final-stack-ni81-s52.out: END seed 52: right after mean 0.993 min 0.969 <0.90: 0; end mean 0.965 min 0.924 <0.90: 0; test2 drop mean +0.031 max +0.061 >0.15: 0; untaught mean 0.517
- Free memory: 2.1 GB
- Battery: 59%
- Last research commit: b0cc0b6 docs(reasoning): lesson swap check 5 rules: code, wiring mask and exact reader

Verdicts and results: [current status](current-status.md).
