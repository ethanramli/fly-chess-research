# Heartbeat

A temporary script on the laptop rewrites this page and pushes it at every even hour (00:00, 02:00, ... 22:00) from 2026-12-10 to 2026-12-16, while the researcher is away. Claude writes the first section; the script writes the rest. Results and verdicts stay in [current status](current-status.md).

## What Claude is doing now

Now (2026-12-12 00:30): four runs share 2 cores. (1) Both fixes together (answer-free link tuning plus end-of-lesson labels), 100 ideas, seeds 4 and 1: lessons 45 to 60 of 100, test 1 passed. (2) Memory with 512 active Kenyon cells instead of 256 (fly range 5 to 10 percent; 512 is the top), 100 ideas, seeds 4 and 1: lessons 55 to 70, test 1 passed. (3) Upper-bound probe: 512 cells, fixed links, 200 ideas: 128 of 200 below 0.90 at pass 10 of 40, still learning. (4) Queued: dopamine-gated link tuning in the memory. Its upper-bound probe lost 0 of 100 ideas (plain answer-free rule: 5), so it may close the gap at 100 ideas. Results from about 04:00.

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
2026-12-12 17:57 capacity queue, stage: waiting for gate and lobe
alone: s4 lost 9, s1 lost 10
tuning: s4 lost 7, s1 lost 4
label: s4 lost 6, s1 lost 9
combo: s4 lost 2, s1 lost 3
k512: s4 lost 6, s1 lost 5
k512tune: s4 lost 2, s1 not finished
gate: s4 not finished, s1 not finished
lobe: s4 not finished, s1 not finished
stack: s4 not finished, s1 not finished
jobs running: b94-gate-ni100-s1, b94-gate-ni100-s4, b95-k512online-ni100-s1, b96-lobe-ni100-s4
<!-- /queue -->

Note last edited: 2026-12-12 17:57.

## Automatic status

2026-12-12 18:00, written by the even-hour script.

- Experiment processes running: 6 (ceil_pnkc_k512.py, bound94.py, bound96.py, bound94.py, bound94.py, capacity_queue.py)

Latest output lines:
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/b94-gate-ni100-s4.out: seed 4 lesson 11: fast 1.000 after rest 1.000 |w| p50 0.0134 p99 0.1749 max 0.4786
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/b94-gate-ni100-s1.out: TEST1 seed 1 : drop mean +0.000 max +0.002 >0.10: 0
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/b96-lobe-ni100-s4.out: seed 4 lesson 55: fast 1.000 after rest 0.995 |w| p50 0.0733 p99 0.5987 max 3.2659
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/b95-k512online-ni100-s1.out: seed 1 lesson 77: fast 1.000 after rest 0.982 |w| p50 0.0559 p99 0.5209 max 2.8252
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/b92-combo.out: B92 DONE
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/b92-combo-ni100-s4.out: END seed 4: right after mean 0.989 min 0.937 <0.90: 0; end mean 0.950 min 0.861 <0.90: 2; test2 drop mean +0.039 max +0.081 >0.15: 0; untaught mean 0.487
- Free memory: 5.3 GB
- Battery: 59%

Recent research commits:
- 61340ad 2026-12-12 17:34 docs(memory): link tuning plus end-of-lesson labels lose 2 and 3 of 100 ideas
- 4a71b3f 2026-12-12 16:00 chore(status): even-hour status 2026-12-12 16:00
- ce88123 2026-12-12 14:00 chore(status): even-hour status 2026-12-12 14:00
- 19f9c40 2026-12-12 12:01 chore(status): even-hour status 2026-12-12 12:00
- 9ad005f 2026-12-12 10:01 chore(status): even-hour status 2026-12-12 10:00
