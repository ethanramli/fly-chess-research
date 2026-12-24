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

2026-12-24 10:00, written by the even-hour script.

- Experiment processes running: 5 (guard.py, fairshare.py, run.py, stage_b88_batch.py, run.py)

Latest output lines:
- phase-a-fixes-v2-2026-12-24/batch.out: fly-centre+both-s38: learn 16.7 score 9.6 CPU seconds
- fresh-dev-a-2026-12-22/step1.out: done games 300 pairs 558 {"enpassant":0,"promotion-only":26,"king-only":1,"revealed":248,"blocked":283}
- phase-a-fixes-v2-2026-12-24/data.out: centre-shuffled-twins: 856 boards, 29098 rows
- phase-a-fixes-2026-12-22/eyes-to-kenyon-proj8.out: LOST1 ['mpb6xwXp:16', 'mpb6xwXp:28', 'sLCN4ZSe:14', 'sLCN4ZSe:24', 'xttM4oSy:11', 'xttM4oSy:30', 'C9CHfXGI:30', 'CIvbkgZP:38', 'qo8syJ8i:12', 'qo8syJ8i:22', '5M
- phase-a-fixes-2026-12-22/score-fly-proj8.out: }
- phase-a-fixes-2026-12-22/fly-proj8.out: SAVEW C:\Users\ethan\Documents\fly-chess-research\runs\phase-a-fixes-2026-12-22\arms\fly-proj8\savew-s37.npz
- Free memory: 4.1 GB
- Battery: 59%

Recent research commits:
- 315a29c 2026-12-22 21:32 docs(reasoning): lesson swap result: the fly's Kenyon codes block learning
- d64610f 2026-12-22 21:05 chore(heartbeat): status 2026-12-22 21:05
- f12c043 2026-12-22 19:05 feat(reasoning): Phase A fix screen code, engineered memory and rules
- 4a3c284 2026-12-22 19:04 chore(heartbeat): status 2026-12-22 19:04
- fafbcd8 2026-12-22 18:06 chore(status): even-hour status 2026-12-22 18:04

## Last heartbeat

2026-12-24 11:46, written by the heartbeat script.

- Experiment processes running: 8
- run phase-a-fixes-v3-2026-12-24: status waiting (started 2026-12-24 11:44:17)
- run phase-checks-2026-12-24: status waiting (started 2026-12-24 11:28:21)
- run phase-bc-sets-2026-12-24: status running (started 2026-12-24 11:08:03)
  last output: (empty)
- run phase-a-fixes-v2-2026-12-24: status done (started 2026-12-24 10:49:45)
  last output: 2026-12-24 11:22:19 engineered exit 0
- run phases-b-to-c2-2026-12-24: status waiting (started 2026-12-24 11:13:08)
- run reader-ceiling-2026-12-24: status running (started 2026-12-24 09:31:25)
  last output: shard 0: rows 2000 elapsed 227s
- Free memory: 4.1 GB
- Battery: 59%
- Last research commit: 717a540 docs(reasoning): rules for repeating every Phase A memory fix on the Eyes v2 input

Verdicts and results: [current status](current-status.md).
