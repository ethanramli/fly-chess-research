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

2026-12-24 20:00, written by the even-hour script.

- Experiment processes running: 9 (guard.py, fairshare.py, run.py, run.py, guard.py, run.py, stage_b88_batch.py, phase_checks.py, join27.py)

Latest output lines:
- phase-a-fixes-v3-2026-12-24/batch.out: fly-whiten1-s41: learn 19.5 score 4.8 CPU seconds
- phase-checks-2026-12-24/checks.out: B fly whiten0.01 37 {'wrong_feedback': 0, 'answers_changed': 0, 'largest_weight_gap': 1.0080999621742137e-06, 'off_wiring_change': 0.0, 'test_rows_in_practice':
- phase-a-fixes-v3-2026-12-24/data.out: centre-shuffled-twins: 856 boards, 29098 rows
- reader-ceiling-2026-12-24/read-shuffled-3-v2.out: {'linear 1': 0.941, 'nonlinear 1': 0.96}
- reader-ceiling-2026-12-24/read-shuffled-2-v2.out: {'linear 1': 0.946, 'nonlinear 1': 0.92}
- reader-ceiling-2026-12-24/read-shuffled-1-v2.out: {'linear 1': 0.94, 'nonlinear 1': 0.956}
- Free memory: 7.1 GB
- Battery: 59%

Recent research commits:
- 905a446 2026-12-24 19:53 docs: correct status timestamps
- 4e28022 2026-12-24 19:52 docs(phase-a): reader ceiling finds no lead is possible
- 8706d76 2026-12-24 19:51 chore(heartbeat): status 2026-12-24 19:51
- 99c101e 2026-12-24 19:48 docs(phases): exploratory B, C1, C2 do not meet cutoffs; speed up phase checks
- 7da7b34 2026-12-24 18:00 chore(status): even-hour status 2026-12-24 18:00

## Last heartbeat

2026-12-24 21:52, written by the heartbeat script.

- Experiment processes running: 5
- run phase-checks-2026-12-24: status running (started 2026-12-24 19:44:05)
  last output: 2026-12-24 21:49:16 times10-C2-shuffled-whiten0.01-s37 start
- run phase-a-fixes-v3-2026-12-24: status running (started 2026-12-24 11:48:01)
  last output: 2026-12-24 21:51:40 engineered start
- run reader-ceiling-2026-12-24: status complete (started 2026-12-24 09:31:25)
  last output: 2026-12-24 19:43:33 verdict: No lead is possible
- run phases-b-to-c2-2026-12-24: status done (started 2026-12-24 17:40:55)
  last output: 2026-12-24 18:37:09 gate exit 0
- run c1-score-check-2026-12-24: status done (started 2026-12-24 13:47:26)
  last output: can express partly reachable {0.1: 0.5166666666666667, 0.3: 0.1, 1.0: 0.0} {0.1: [-2.0, 0.0, 6.0, 12.0, 14.0], 0.3: [-10.0, -6.05, 1.0, 6.0, 7.0], 1.0: [-7.0, -
- run phase-bc-sets-2026-12-24: status done (started 2026-12-24 13:31:43)
  last output: idea-3 good 395, bad 1128, boards 760, boards with both 198
- Free memory: 7.7 GB
- Battery: 59%
- Last research commit: 0d845ab docs(status): phase checks finished, times10 and v3 running

Verdicts and results: [current status](current-status.md).
