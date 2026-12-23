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

2026-12-23 16:00, written by the even-hour script.

- Experiment processes running: 20 (run.py, run.py, guard.py, stage_b88_fixes.py, stage_b88_fixes.py, fairshare.py, pose.py, pose.py, stage_b88_batch.py, stage_b88_batch.py, cut.py, cut.py, stab.py, stab.py, soft.py, soft.py, gmask2.py, gmask2.py, scan.py, scan.py)

Latest output lines:
- phase-a-fixes-2026-12-22/fly-proj8.out: seed 37 lesson 1: fast 0.400 after rest 0.400 |w| p50 0.0050 p99 0.0533 max 0.3869
- phase-a-fixes-2026-12-22/score-shuffled-wiring-proj2.out: }
- power-guard-2026-12-22/guard.out: (empty)
- phase-a-fixes-2026-12-22/shuffled-wiring-proj2.out: SAVEW C:\Users\ethan\Documents\fly-chess-research\runs\phase-a-fixes-2026-12-22\arms\shuffled-wiring-proj2\savew-s37.npz
- phase-a-fixes-2026-12-22/score-eyes-to-kenyon-proj2.out: }
- phase-a-fixes-2026-12-22/eyes-to-kenyon-proj2.out: SAVEW C:\Users\ethan\Documents\fly-chess-research\runs\phase-a-fixes-2026-12-22\arms\eyes-to-kenyon-proj2\savew-s37.npz
- Free memory: 1.9 GB
- Battery: 59%

Recent research commits:
- 315a29c 2026-12-22 21:32 docs(reasoning): lesson swap result: the fly's Kenyon codes block learning
- d64610f 2026-12-22 21:05 chore(heartbeat): status 2026-12-22 21:05
- f12c043 2026-12-22 19:05 feat(reasoning): Phase A fix screen code, engineered memory and rules
- 4a3c284 2026-12-22 19:04 chore(heartbeat): status 2026-12-22 19:04
- fafbcd8 2026-12-22 18:06 chore(status): even-hour status 2026-12-22 18:04
