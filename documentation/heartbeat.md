# Heartbeat

A temporary script on the laptop rewrites this page and pushes it at every even hour (00:00, 02:00, ... 22:00) from 2026-12-10 to 2026-12-16, while the researcher is away. Claude writes the first section; the script writes the rest. Results and verdicts stay in [current status](current-status.md).

## What Claude is doing now

Now (2026-12-14 07:15): The best memory (512 active cells, in-lesson tuning, replay label fix) loses 5 of 100 ideas over two seeds and 0 of 75 on both seeds (memory alone loses 2 at 75). Final runs on fresh seeds 51 to 55 at 75 ideas are running, 2 at a time, ending about 22:00. Capacity answer so far: 100 times is out of reach on the real wiring; the fly evidence allows about 1.5 to 3 times.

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
2026-12-14 13:56 capacity queue, stage: best stack: finals ni75
alone: s4 lost 9, s1 lost 10
tuning: s4 lost 7, s1 lost 4
label: s4 lost 6, s1 lost 9
combo: s4 lost 2, s1 lost 3
k512: s4 lost 6, s1 lost 5
k512tune: s4 lost 2, s1 lost 4
gate: s4 not finished, s1 lost 4
lobe: s4 lost 7, s1 lost 13
stack: s4 lost 1, s1 lost 4
jobs running: b98-final-stack-ni75-s53, b98-final-stack-ni75-s54
<!-- /queue -->

Note last edited: 2026-12-14 13:56.

## Automatic status

2026-12-14 14:00, written by the even-hour script.

- Experiment processes running: 4 (capacity_queue.py, ceil_pnkc.py, bound96.py, bound96.py)

Latest output lines:
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/b98-final-stack-ni75-s54.out: seed 54 lesson 25: fast 0.999 after rest 0.999 |w| p50 0.0259 p99 0.3179 max 0.6701
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/b98-final-stack-ni75-s53.out: seed 53 lesson 25: fast 1.000 after rest 1.000 |w| p50 0.0255 p99 0.2801 max 0.9450
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/probe-dahebb-ni150-s4.out: seed 4 pnkc gfix 0 gamma 0 rule dahebb ideas 150 bpi 1920 k 256 gmax 4.0 epoch 10: train 0.922 test mean 0.911 min 0.801 <0.90 52 <0.80 0 gain mean 1.414 sd 1.2
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/b98-final-stack-ni75-s52.out: END seed 52: right after mean 0.994 min 0.954 <0.90: 0; end mean 0.968 min 0.906 <0.90: 0; test2 drop mean +0.025 max +0.050 >0.15: 0; untaught mean 0.532
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/probe-dahebb-ndis11-ni150-s1.out: ten lowest test [0.922, 0.926, 0.926, 0.938, 0.941, 0.941, 0.949, 0.953, 0.953, 0.953]
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/b98-final-stack-ni75-s51.out: END seed 51: right after mean 0.995 min 0.980 <0.90: 0; end mean 0.974 min 0.939 <0.90: 0; test2 drop mean +0.021 max +0.038 >0.15: 0; untaught mean 0.502
- Free memory: 4.8 GB
- Battery: 58%

Recent research commits:
- 29f4e44 2026-12-14 13:12 docs(memory): two 75-idea finals pass; board noise sets much of the limit
- 574e327 2026-12-14 12:01 chore(status): even-hour status 2026-12-14 12:00
- 73b2a81 2026-12-14 11:48 feat(memory): queue runs 87 ideas after five clean 75-idea finals
- 601c79c 2026-12-14 10:00 chore(status): even-hour status 2026-12-14 10:00
- aed7ccf 2026-12-14 08:00 chore(status): even-hour status 2026-12-14 08:00
