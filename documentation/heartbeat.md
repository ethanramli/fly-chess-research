# Heartbeat

A temporary script on the laptop rewrites this page and pushes it at every even hour (00:00, 02:00, ... 22:00) from 2026-12-10 to 2026-12-16, while the researcher is away. Claude writes the first section; the script writes the rest. Results and verdicts stay in [current status](current-status.md).

## What Claude is doing now

Now (2026-12-11 02:40): tuning the input links without answers, before any lesson, cut losses at 100 ideas from 10 and 9 ideas (memory alone) to 2 and 4, end mean 0.942 to 0.959. That test saw all 100 ideas' boards in advance, so it only shows the mechanism works. Building the honest version next: the same rule runs during each lesson, on that lesson's boards and replayed older boards. Memory alone at 200 ideas is at lesson ~120 of 200.

Goal (set 2026-12-10): find where the memory stops working, and make it 100 times larger without weakening the science.

Rules while you are away: at most 2 CPU cores (a guard pins every Python process to cores 0 and 1; you gave the whole laptop for tonight, so until 2026-12-11 06:00 the guard allows 7 of 8 cores, then returns to 2 by itself); the laptop runs on cable power (battery held, not charging past full, not draining).

Baseline: the memory keeps 50 smell ideas at 0.90 or more each (75: loses 2; 100: loses 7 to 8). 100 times = 5,000 ideas. Chess: 20 lessons of 20 taught boards; 100 times (40,000 boards) cannot be built on this laptop by 2026-12-16.

Findings so far (17:33):
1. The best single linear read of the Kenyon-cell code, trained to the end, keeps 49 of 50 ideas at 0.90 or better (960 boards per idea), but at 100 ideas it cannot even fit its training boards (0.90). The memory itself keeps 92 of 100. So the memory's 31 MBON outputs, each a saturating sum with a fixed approach or avoid sign, already do better than any linear read.
2. A free nonlinear network (not fly wiring) keeps all 50 ideas at 0.965 or better with only 600 boards, so the code holds much more than the memory uses.

3. (17:56) The same 31 MBONs, trained by the best general method to the end, keep 91 of 100 ideas; the memory keeps 92. So the memory already sits at the limit of its own design. It is not forgetting; it runs out of room. No better learning rule can make it 100 times larger. The readout must grow, or the Kenyon cells must change.

Finding 4 (19:12): letting the fly's input links to the Kenyon cells change, on real links only, lifts the 100-idea ceiling: after 15 passes every one of 100 ideas scores at least 0.914 on new boards (mean 0.969), against 16 ideas below 0.90 with fixed links. This is a gradient-trained ceiling, not yet a fly rule. Fly papers support this kind of change on gamma Kenyon cells (Qiao 2022; Boto 2019). The free reader holds 200 ideas on new boards (7 of 200 below 0.90 after 5 passes), so the code has room; the fly's read-out is the bottleneck.

Running now (2 cores): free reader at 500 then 1,000 ideas (at 200 ideas it keeps 199 of 200); gamma-only plastic links at 100 ideas, then the real-memory test above.

Note last edited: 2026-12-11 02:35.

## Automatic status

2026-12-11 04:00, written by the even-hour script.

- Experiment processes running: 4 (ceil_stream.py, bound90.py, bound90.py, ceil_pnkc.py)

Latest output lines:
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/b90-online-ni100-s4.out: seed 4 lesson 32: fast 1.000 after rest 1.000 |w| p50 0.0388 p99 0.5058 max 2.1284
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/b90-online-ni100-s1.out: seed 1 lesson 32: fast 0.999 after rest 0.998 |w| p50 0.0401 p99 0.5262 max 1.1702
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/pnkc5-all200-e40.out: timing epoch 1: gen 0.598s/batch train 0.352s/batch (375 batches)
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/b89-200.out: B89-200 DONE
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/b89-ctrl-ni200-s1.out: END seed 1: right after mean 0.996 min 0.982 <0.90: 0; end mean 0.852 min 0.653 <0.90: 156; test2 drop mean +0.126 max +0.249 >0.15: 6; untaught mean 0.484
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/b89-ctrl-ni200-s4.out: END seed 4: right after mean 0.996 min 0.979 <0.90: 0; end mean 0.865 min 0.711 <0.90: 140; test2 drop mean +0.115 max +0.220 >0.15: 5; untaught mean 0.495
- Free memory: 5.8 GB
- Battery: 101%

Recent research commits:
- b854ed3 2026-12-10 20:32 docs(memory): answer-free input-link rule result; real-memory test queued
- de1ee71 2026-12-10 20:12 docs(memory): fix capacity study rules before memory runs
- 5b71d1e 2026-12-10 20:00 chore(status): even-hour status 2026-12-10 20:00
- 47c2515 2026-12-10 19:26 docs(memory): capacity limits study, first ceilings and plastic input links
- 77d0658 2026-12-10 18:00 chore(status): even-hour status 2026-12-10 18:00
