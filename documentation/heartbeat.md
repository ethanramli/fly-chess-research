# Heartbeat

A temporary script on the laptop rewrites this page and pushes it at every even hour (00:00, 02:00, ... 22:00) from 2026-12-10 to 2026-12-16, while the researcher is away. Claude writes the first section; the script writes the rest. Results and verdicts stay in [current status](current-status.md).

## What Claude is doing now

Now (2026-12-15 14:10): the best memory holds 87 ideas on seeds 4 and 1 (0 lost, lowest 0.928 and 0.914), and 75 ideas on all five final seeds. Five final runs at 87 ideas on fresh seeds 51 to 55 started 13:55, two at a time on 2 cores; all five end around 2026-12-16 16:00. Laptop on cable, battery held near 60%.

Goal (set 2026-12-10): find where the memory stops working, and make it 100 times larger without weakening the science.

Rules while you are away: at most 2 CPU cores (a guard pins every Python process to cores 0 and 1). The laptop runs on cable power and holds the battery at 60%. If the cable power drops, the guard pauses the research runs until it returns (added after the power cut at 17:52 on 2026-12-11).

Baseline: the memory keeps 50 smell ideas at 0.90 or more each (75: loses 2; 100: loses 7 to 8). 100 times = 5,000 ideas. Chess: 20 lessons of 20 taught boards; 100 times (40,000 boards) cannot be built on this laptop by 2026-12-16.

Findings so far (17:33):
1. The best single linear read of the Kenyon-cell code, trained to the end, keeps 49 of 50 ideas at 0.90 or better (960 boards per idea), but at 100 ideas it cannot even fit its training boards (0.90). The memory itself keeps 92 of 100. So the memory's 31 MBON outputs, each a saturating sum with a fixed approach or avoid sign, already do better than any linear read.
2. A free nonlinear network (not fly wiring) keeps all 50 ideas at 0.965 or better with only 600 boards, so the code holds much more than the memory uses.

3. (17:56) The same 31 MBONs, trained by the best general method to the end, keep 91 of 100 ideas; the memory keeps 92. So the memory already sits at the limit of its own design. It is not forgetting; it runs out of room. No better learning rule can make it 100 times larger. The readout must grow, or the Kenyon cells must change.

Finding 4 (19:12): letting the fly's input links to the Kenyon cells change, on real links only, lifts the 100-idea ceiling: after 15 passes every one of 100 ideas scores at least 0.914 on new boards (mean 0.969), against 16 ideas below 0.90 with fixed links. This is a gradient-trained ceiling, not yet a fly rule. Fly papers support this kind of change on gamma Kenyon cells (Qiao 2022; Boto 2019). The free reader holds 200 ideas on new boards (7 of 200 below 0.90 after 5 passes), so the code has room; the fly's read-out is the bottleneck.

Running now (2 cores): free reader at 500 then 1,000 ideas (at 200 ideas it keeps 199 of 200); gamma-only plastic links at 100 ideas, then the real-memory test above.


01:30 addition: the 512-cell ceiling test at 200 ideas stopped at pass 15 (training fit flat at 0.899, 133 of 200 below 0.90), so 512 cells with fixed links reach less than 200. The 150-idea version is running. Queued after the 512-cell memory runs: the most generous fly-supported ceiling test at 500 ideas (all input links plastic, 512 active cells). If even that cannot fit its own training boards, 100 times (5,000 ideas) is out of reach on the real wiring.

03:50 update: memory with 512 active cells (top of the fly's measured range) lost 6 and 5 of 100 ideas on seeds 4 and 1, against 9 and 10 with 256 cells. Fewest losses so far, but it still does not hold 100. Now running: 512 cells plus in-lesson link tuning (100 ideas, seeds 4 and 1), the combined label-and-tuning fix, and the 500-idea upper-bound test that decides whether 10 times is reachable on the real wiring. Stopped: the 512-cell fixed-link test at 150 ideas (39 of 150 still below 0.90 at pass 25), so with 512 cells and fixed links the reach is between 100 and 150.

2026-12-12 13:00: new idea queued. Real mushroom-body compartments differ in speed: some keep old memories, some keep only the latest (Aso & Rubin 2016). The new version gives each output cell's slow-store a fixed rest rate by lobe (alpha/beta 0.25, alpha'/beta' 0.5, gamma 1). Rules are written before the run; it starts when the 512-cell runs end (about 17:00).

<!-- queue -->
2026-12-16 01:54 capacity queue, stage: best stack: finals ni87
alone: s4 lost 9, s1 lost 10
tuning: s4 lost 7, s1 lost 4
label: s4 lost 6, s1 lost 9
combo: s4 lost 2, s1 lost 3
k512: s4 lost 6, s1 lost 5
k512tune: s4 lost 2, s1 lost 4
gate: s4 not finished, s1 lost 4
lobe: s4 lost 7, s1 lost 13
stack: s4 lost 1, s1 lost 4
jobs running: b98-final-stack-ni87-s53, b98-final-stack-ni87-s54
<!-- /queue -->

Note last edited: 2026-12-16 01:54.

## Automatic status

2026-12-16 02:00, written by the even-hour script.

- Experiment processes running: 10 (capacity_queue.py, wifi_watch.py, bound96.py, bound96.py, cpu_window.py, bound96.py, bound96.py, bound96.py, bound96.py, bound96.py)

Latest output lines:
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/b98-final-stack-ni81-s54.out: seed 54 lesson 33: fast 1.000 after rest 0.996 |w| p50 0.0328 p99 0.4052 max 1.0951
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/b98-final-stack-ni87-s54.out: seed 54 lesson 37: fast 1.000 after rest 0.999 |w| p50 0.0358 p99 0.4365 max 1.0161
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/b98-final-stack-ni81-s53.out: seed 53 lesson 38: fast 0.999 after rest 0.995 |w| p50 0.0343 p99 0.4266 max 1.9168
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/b98-final-stack-ni81-s55.out: seed 55 lesson 32: fast 1.000 after rest 0.998 |w| p50 0.0297 p99 0.3561 max 0.9850
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/b98-final-stack-ni81-s51.out: seed 51 lesson 34: fast 1.000 after rest 0.995 |w| p50 0.0308 p99 0.3764 max 1.2840
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/b98-final-stack-ni87-s53.out: seed 53 lesson 36: fast 0.999 after rest 0.996 |w| p50 0.0337 p99 0.3975 max 1.0312
- Free memory: 2.2 GB
- Battery: 56%

Recent research commits:
- dc4e976 2026-12-16 00:37 docs(memory): the 75-idea gain is at most 1.5 times
- 1a4423c 2026-12-16 00:01 chore(status): even-hour status 2026-12-16 00:00
- 0346ed4 2026-12-15 22:25 fix(heartbeat): a stalled git pull no longer skips the push
- 7dc1f80 2026-12-15 22:18 chore(status): even-hour status 2026-12-15 22:12
- 303f532 2026-12-15 21:49 docs(memory): 81-idea finals started 21:26 on seeds 51 to 55
