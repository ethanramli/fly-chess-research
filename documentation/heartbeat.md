# Heartbeat

A temporary script on the laptop rewrites this page and pushes it at every even hour (00:00, 02:00, ... 22:00) from 2026-12-10 to 2026-12-16, while the researcher is away. Claude writes the first section; the script writes the rest. Results and verdicts stay in [current status](current-status.md).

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
2026-12-16 19:59 capacity queue, stage: best stack: finals ni87
alone: s4 lost 9, s1 lost 10
tuning: s4 lost 7, s1 lost 4
label: s4 lost 6, s1 lost 9
combo: s4 lost 2, s1 lost 3
k512: s4 lost 6, s1 lost 5
k512tune: s4 lost 2, s1 lost 4
gate: s4 not finished, s1 lost 4
lobe: s4 lost 7, s1 lost 13
stack: s4 lost 1, s1 lost 4
jobs running: b98-final-stack-ni87-s53, b98-final-stack-ni87-s55
<!-- /queue -->

Note last edited: 2026-12-16 19:59.

## Automatic status

2026-12-16 20:00, written by the even-hour script.

- Experiment processes running: 5 (capacity_queue.py, wifi_watch.py, bound96.py, cpu_window.py, bound96.py)

Latest output lines:
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/b98-final-stack-ni87-s53.out: seed 53 lesson 87: fast 0.999 after rest 0.967 |w| p50 0.0581 p99 0.4910 max 2.4033
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/b98-final-stack-ni87-s55.out: seed 55 lesson 3: fast 1.000 after rest 1.000 |w| p50 0.0066 p99 0.0737 max 0.1313
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/b98-final-stack-ni87-s54.out: END seed 54: right after mean 0.991 min 0.952 <0.90: 0; end mean 0.959 min 0.888 <0.90: 1; test2 drop mean +0.033 max +0.068 >0.15: 0; untaught mean 0.448
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/b98-final-stack-ni81-s54.out: END seed 54: right after mean 0.993 min 0.976 <0.90: 0; end mean 0.966 min 0.925 <0.90: 0; test2 drop mean +0.029 max +0.054 >0.15: 0; untaught mean 0.473
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/b98-final-stack-ni81-s52.out: END seed 52: right after mean 0.993 min 0.969 <0.90: 0; end mean 0.965 min 0.924 <0.90: 0; test2 drop mean +0.031 max +0.061 >0.15: 0; untaught mean 0.517
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/b98-final-stack-ni81-s55.out: END seed 55: right after mean 0.994 min 0.969 <0.90: 0; end mean 0.970 min 0.933 <0.90: 0; test2 drop mean +0.029 max +0.058 >0.15: 0; untaught mean 0.453
- Free memory: 3.9 GB
- Battery: 56%

Recent research commits:
- 96018b0 2026-12-16 19:13 docs(memory): best memory holds 81 ideas, five of five finals
- 923cfc5 2026-12-16 18:52 docs(memory): four of five 81-idea finals lose 0
- a47c1ed 2026-12-16 18:31 docs(memory): second 81-idea final loses 0 (seed 51)
- 063ed82 2026-12-16 18:02 chore(status): even-hour status 2026-12-16 18:00
- 963c2a8 2026-12-16 17:52 docs(memory): first 81-idea final loses 0 (seed 53)
