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

2026-12-25 00:00, written by the even-hour script.

- Experiment processes running: 5 (guard.py, fairshare.py, run.py, guard.py, read_visual_routes.py)

Latest output lines:
- visual-routes-2026-12-24/read.out: 2026-12-24 23:58:54 shuffled-1-v2-visual-projection
- phase-a-fixes-v3-2026-12-24/engineered.out: }
- phase-checks-2026-12-24/checks.out: C2 shuffled whiten0.01 39 {'full': 31, 'fresh': 35, 'shuffled': 38, 'plasticity-off': 21, 'only-idea-1': 37, 'only-idea-2': 23, 'only-idea-3': 25, 'without-idea
- phase-a-fixes-v3-2026-12-24/batch.out: 375 arms in 5321 s
- phase-a-fixes-v3-2026-12-24/data.out: centre-shuffled-twins: 856 boards, 29098 rows
- reader-ceiling-2026-12-24/read-shuffled-3-v2.out: {'linear 1': 0.941, 'nonlinear 1': 0.96}
- Free memory: 8.3 GB
- Battery: 59%

Recent research commits:
- 700d8e4 2026-12-24 23:41 docs(phase-a): Eyes v2 version 3 misses 0.70; phases ten-times practice done
- 78eb52a 2026-12-24 22:00 chore(status): even-hour status 2026-12-24 22:00
- 029dd7b 2026-12-24 21:52 chore(heartbeat): status 2026-12-24 21:52
- 0d845ab 2026-12-24 21:42 docs(status): phase checks finished, times10 and v3 running
- 9433770 2026-12-24 21:40 docs(phases): replay, signal-swap and reader diagnostics

## Last heartbeat

2026-12-25 01:53, written by the heartbeat script.

- Experiment processes running: 0
- run visual-routes-2026-12-24: status complete (started 2026-12-24 22:00:05)
  last output: 2026-12-25 00:43:52 shuffled-3-v2-visual-projection-noise
- run phase-a-fixes-v3-2026-12-24: status done (started 2026-12-24 11:48:01)
  last output: 2026-12-24 22:01:00 engineered exit 0
- run phase-checks-2026-12-24: status done (started 2026-12-24 19:44:05)
  last output: 2026-12-24 21:59:53 times10-C2-shuffled-whiten0.01-s39 exit 0
- run reader-ceiling-2026-12-24: status complete (started 2026-12-24 09:31:25)
  last output: 2026-12-24 19:43:33 verdict: No lead is possible
- run phases-b-to-c2-2026-12-24: status done (started 2026-12-24 17:40:55)
  last output: 2026-12-24 18:37:09 gate exit 0
- run c1-score-check-2026-12-24: status done (started 2026-12-24 13:47:26)
  last output: can express partly reachable {0.1: 0.5166666666666667, 0.3: 0.1, 1.0: 0.0} {0.1: [-2.0, 0.0, 6.0, 12.0, 14.0], 0.3: [-10.0, -6.05, 1.0, 6.0, 7.0], 1.0: [-7.0, -
- Free memory: 9.0 GB
- Battery: 59%
- Last research commit: 831c185 docs(volume-3): final verdict report; visual routes closed

Verdicts and results: [current status](current-status.md).
