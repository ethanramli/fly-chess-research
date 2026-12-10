# Heartbeat

A temporary script on the laptop rewrites this page and pushes it at every even hour (00:00, 02:00, ... 22:00) from 2026-12-10 to 2026-12-16, while the researcher is away. Claude writes the first section; the script writes the rest. Results and verdicts stay in [current status](current-status.md).

## What Claude is doing now

Now (2026-12-11 04:50): the memory alone holds between 50 and 100 ideas (at 200 ideas it loses 156 and 140). Running: the honest version of the answer-free input-link rule at 100 ideas, two seeds, done about 07:00 to 08:00; it passed test 1 (largest drop 0.002). A free reader of the Kenyon cells keeps 480 of 500 ideas, so the code holds more than the 31 output cells read. Next: if the honest rule beats the memory alone, run it at 200 ideas.

Goal (set 2026-12-10): find where the memory stops working, and make it 100 times larger without weakening the science.

Rules while you are away: at most 2 CPU cores (a guard pins every Python process to cores 0 and 1; you gave the whole laptop for tonight, so until 2026-12-11 06:00 the guard allows 7 of 8 cores, then returns to 2 by itself); the laptop runs on cable power (battery held, not charging past full, not draining).

Baseline: the memory keeps 50 smell ideas at 0.90 or more each (75: loses 2; 100: loses 7 to 8). 100 times = 5,000 ideas. Chess: 20 lessons of 20 taught boards; 100 times (40,000 boards) cannot be built on this laptop by 2026-12-16.

Findings so far (17:33):
1. The best single linear read of the Kenyon-cell code, trained to the end, keeps 49 of 50 ideas at 0.90 or better (960 boards per idea), but at 100 ideas it cannot even fit its training boards (0.90). The memory itself keeps 92 of 100. So the memory's 31 MBON outputs, each a saturating sum with a fixed approach or avoid sign, already do better than any linear read.
2. A free nonlinear network (not fly wiring) keeps all 50 ideas at 0.965 or better with only 600 boards, so the code holds much more than the memory uses.

3. (17:56) The same 31 MBONs, trained by the best general method to the end, keep 91 of 100 ideas; the memory keeps 92. So the memory already sits at the limit of its own design. It is not forgetting; it runs out of room. No better learning rule can make it 100 times larger. The readout must grow, or the Kenyon cells must change.

Finding 4 (19:12): letting the fly's input links to the Kenyon cells change, on real links only, lifts the 100-idea ceiling: after 15 passes every one of 100 ideas scores at least 0.914 on new boards (mean 0.969), against 16 ideas below 0.90 with fixed links. This is a gradient-trained ceiling, not yet a fly rule. Fly papers support this kind of change on gamma Kenyon cells (Qiao 2022; Boto 2019). The free reader holds 200 ideas on new boards (7 of 200 below 0.90 after 5 passes), so the code has room; the fly's read-out is the bottleneck.

Running now (2 cores): free reader at 500 then 1,000 ideas (at 200 ideas it keeps 199 of 200); gamma-only plastic links at 100 ideas, then the real-memory test above.

Note last edited: 2026-12-11 04:48.

## Automatic status

2026-12-11 06:00, written by the even-hour script.

- Experiment processes running: 3 (bound90.py, bound90.py, ceil_pnkc.py)

Latest output lines:
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/b90-online-ni100-s4.out: seed 4 lesson 61: fast 0.999 after rest 0.987 |w| p50 0.0688 p99 0.6850 max 3.8412
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/b90-online-ni100-s1.out: seed 1 lesson 61: fast 0.998 after rest 0.980 |w| p50 0.0669 p99 0.6761 max 2.1815
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/pnkc5-all200-e40.out: seed 1 pnkc gfix 0 gamma 0 rule grad ideas 200 bpi 1920 k 256 gmax 4.0 epoch 25: train 0.971 test mean 0.948 min 0.867 <0.90 10 <0.80 0 gain mean 0.882 sd 0.321
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/free2-chain.out: FREE2 DONE
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/b89-200.out: B89-200 DONE
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/b89-ctrl-ni200-s1.out: END seed 1: right after mean 0.996 min 0.982 <0.90: 0; end mean 0.852 min 0.653 <0.90: 156; test2 drop mean +0.126 max +0.249 >0.15: 6; untaught mean 0.484
- Free memory: 6.0 GB
- Battery: 101%

Recent research commits:
- c1d45ba 2026-12-11 04:41 docs(memory): memory alone holds 50 to 100 ideas; input-link tuning cuts losses
- 324546a 2026-12-11 04:00 chore(status): even-hour status 2026-12-11 04:00
- b2f5cc2 2026-12-11 02:00 chore(status): even-hour status 2026-12-11 02:00
- a43b67d 2026-12-11 00:00 chore(status): even-hour status 2026-12-11 00:00
- 3f17578 2026-12-10 22:00 chore(status): even-hour status 2026-12-10 22:00
