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

2026-12-24 18:00, written by the even-hour script.

- Experiment processes running: 13 (guard.py, fairshare.py, run.py, run.py, run.py, run.py, guard.py, join27.py, reader_ceiling.py, run.py, phase_trainer.py, layer_front.py, layer_front.py)

Latest output lines:
- phases-b-to-c2-2026-12-24/train.out: B eyes whiten0.01 38 {'full': 41, 'fresh': 45, 'shuffled': 37, 'plasticity-off': 38, 'simple-learner': 42, 'similar-board': 0, 'exact-recall': 0}
- phases-b-to-c2-2026-12-24/arms-shuffled.out: 0 arms in 1 s
- reader-ceiling-2026-12-24/read-shuffled-2-v2.out: (empty)
- reader-ceiling-2026-12-24/read-shuffled-1-v2.out: {'linear 1/8': 0.831, 'nonlinear 1/8': 0.804, 'linear 1/4': 0.916, 'nonlinear 1/4': 0.901, 'linear 1/2': 0.948, 'nonlinear 1/2': 0.946, 'linear 1': 0.956, 'nonl
- reader-ceiling-2026-12-24/read-eyes-straight-v2.out: {'linear 1/8': 0.801, 'nonlinear 1/8': 0.812, 'linear 1/4': 0.871, 'nonlinear 1/4': 0.891, 'linear 1/2': 0.945, 'nonlinear 1/2': 0.924, 'linear 1': 0.961, 'nonl
- reader-ceiling-2026-12-24/read-fly-v2.out: {'linear 1/8': 0.743, 'nonlinear 1/8': 0.7, 'linear 1/4': 0.802, 'nonlinear 1/4': 0.765, 'linear 1/2': 0.816, 'nonlinear 1/2': 0.805, 'linear 1': 0.849, 'nonlin
- Free memory: 3.8 GB
- Battery: 59%

Recent research commits:
- a3f55a3 2026-12-24 16:51 docs(phase-a): five-seed engineered memory misses 0.70 on every-seed rule
- b0ca833 2026-12-24 16:02 chore(status): even-hour status 2026-12-24 16:00
- 2e0d632 2026-12-24 15:49 chore(heartbeat): status 2026-12-24 15:48
- 24a5ae9 2026-12-24 15:09 docs(c1): score check can express both ideas; lead over fixed sum partly reachable
- db83e61 2026-12-24 14:00 chore(status): even-hour status 2026-12-24 14:00
