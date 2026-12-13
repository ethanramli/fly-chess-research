# Heartbeat

A temporary script on the laptop rewrites this page and pushes it at every even hour (00:00, 02:00, ... 22:00) from 2026-12-10 to 2026-12-16, while the researcher is away. Claude writes the first section; the script writes the rest. Results and verdicts stay in [current status](current-status.md).

## What Claude is doing now

Now (2026-12-13 07:15): capacity (ideas held) reaches about 3 times on the fly's real wiring, so 100 times is out of reach on that axis. Best real memory at 100 ideas: link tuning plus end-of-lesson labels, 2 and 3 lost. The gated rule was no better (4 lost on seed 1), so it is out. New axis: boards needed per lesson. Today 4,800; runs at 480 and 48 (100 times fewer) started at 07:07, 50 ideas, seed 1. A fly learns an odour in about 12 pairings, so 48 is still a fair target. The queue script runs the capacity tests (state below).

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
2026-12-13 07:56 capacity queue, stage: waiting for gate and lobe
alone: s4 lost 9, s1 lost 10
tuning: s4 lost 7, s1 lost 4
label: s4 lost 6, s1 lost 9
combo: s4 lost 2, s1 lost 3
k512: s4 lost 6, s1 lost 5
k512tune: s4 lost 2, s1 not finished
gate: s4 not finished, s1 lost 4
lobe: s4 lost 7, s1 not finished
stack: s4 not finished, s1 not finished
jobs running: b95-k512online-ni100-s1, b96-lobe-ni100-s1
<!-- /queue -->

Note last edited: 2026-12-13 07:56.

## Automatic status

2026-12-13 08:00, written by the even-hour script.

- Experiment processes running: 8 (ceil_pnkc_k512.py, bound94.py, bound96.py, capacity_queue.py, bound96.py, bound96.py, ceil_pnkc_k512.py, ceil_pnkc_k512.py)

Latest output lines:
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/b99-ntr48-ni50-s1.out: seed 1 lesson 25: fast 0.875 after rest 0.944 |w| p50 0.0389 p99 0.1862 max 0.3314
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/b96-lobe-ni100-s1.out: seed 1 lesson 94: fast 1.000 after rest 0.980 |w| p50 0.0775 p99 0.5338 max 3.0746
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/b99-ntr480-ni50-s1.out: seed 1 lesson 41: fast 0.947 after rest 0.929 |w| p50 0.1033 p99 0.5854 max 1.9160
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/b101-realdown-ni100-s1.out: realdown matched 31 columns: [np.str_('MBON01'), np.str_('MBON02'), np.str_('MBON03'), np.str_('MBON04'), np.str_('MBON05'), np.str_('MBON06'), np.str_('MBON07'
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/b100-down64-ni100-s1.out: timing epoch 1: gen 1.485s/batch train 2.400s/batch (188 batches)
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/b95-k512online-ni100-s1.out: ONLINE seed 1 lesson 100: gain mean 1.206 sd 1.370
- Free memory: 5.9 GB
- Battery: 59%

Recent research commits:
- e2285aa 2026-12-13 07:11 docs(memory): gated rule no better at 100 ideas; boards-per-lesson limit starts
- 3351065 2026-12-13 06:00 chore(status): even-hour status 2026-12-13 06:00
- 1df16b3 2026-12-13 04:00 chore(status): even-hour status 2026-12-13 04:00
- ca5e873 2026-12-13 02:00 chore(status): even-hour status 2026-12-13 02:00
- b34c02a 2026-12-13 00:01 chore(status): even-hour status 2026-12-13 00:00
