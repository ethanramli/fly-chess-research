# Heartbeat

A temporary script on the laptop rewrites this page and pushes it at every even hour (00:00, 02:00, ... 22:00) from 2026-12-10 to 2026-12-16, while the researcher is away. Claude writes the first section; the script writes the rest. Results and verdicts stay in [current status](current-status.md).

## What Claude is doing now

Now (2026-12-15 12:55): all five 75-idea final runs lose 0, so the best memory holds 75 ideas (1.5 times the 50-idea memory). 87 ideas on seeds 4 and 1 end about 14:00. At 11 distractors both the best memory and the memory alone hold 100, so that size cannot show a gain. Pushes failed 00:00 to 12:00 because Git was deleted from the laptop at 22:15 on 2026-12-14; a portable Git now does the pushes (12:39 push worked).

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
2026-12-15 13:55 capacity queue, stage: best stack: finals ni87
alone: s4 lost 9, s1 lost 10
tuning: s4 lost 7, s1 lost 4
label: s4 lost 6, s1 lost 9
combo: s4 lost 2, s1 lost 3
k512: s4 lost 6, s1 lost 5
k512tune: s4 lost 2, s1 lost 4
gate: s4 not finished, s1 lost 4
lobe: s4 lost 7, s1 lost 13
stack: s4 lost 1, s1 lost 4
jobs running: b98-final-stack-ni87-s51, b98-final-stack-ni87-s52
<!-- /queue -->

Note last edited: 2026-12-15 13:55.

## Automatic status

2026-12-15 14:00, written by the even-hour script.

- Experiment processes running: 3 (capacity_queue.py, bound96.py, bound96.py)

Latest output lines:
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/b98-final-stack-ni87-s52.out: seed 52 lesson 3: fast 1.000 after rest 1.000 |w| p50 0.0059 p99 0.0716 max 0.1486
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/b98-final-stack-ni87-s51.out: seed 51 lesson 3: fast 1.000 after rest 1.000 |w| p50 0.0054 p99 0.0622 max 0.1194
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/b98-stack-ni87-s4.out: END seed 4: right after mean 0.993 min 0.972 <0.90: 0; end mean 0.965 min 0.928 <0.90: 0; test2 drop mean +0.031 max +0.059 >0.15: 0; untaught mean 0.504
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/b98-stack-ni87-s1.out: END seed 1: right after mean 0.993 min 0.964 <0.90: 0; end mean 0.964 min 0.914 <0.90: 0; test2 drop mean +0.031 max +0.068 >0.15: 0; untaught mean 0.480
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/b102-ndis11-ni100-s1.out: END seed 1: right after mean 1.000 min 0.996 <0.90: 0; end mean 0.999 min 0.994 <0.90: 0; test2 drop mean +0.001 max +0.002 >0.15: 0; untaught mean 0.447
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/b98-final-stack-ni75-s55.out: END seed 55: right after mean 0.995 min 0.981 <0.90: 0; end mean 0.975 min 0.943 <0.90: 0; test2 drop mean +0.022 max +0.040 >0.15: 0; untaught mean 0.473
- Free memory: 2.6 GB
- Battery: 57%

Recent research commits:
- 9563d18 2026-12-15 13:58 docs(memory): best memory holds 87 ideas on two seeds; finals at 87 start
- 8c517e2 2026-12-15 12:46 docs(memory): keep each 75-idea final's lowest score
- 26c8719 2026-12-15 12:42 docs(memory): all five 75-idea finals hold; pushes use portable git
- 2b3bced 2026-12-15 12:39 chore(status): even-hour status 2026-12-15 12:38
- bcde7b9 2026-12-14 20:00 chore(status): even-hour status 2026-12-14 20:00
