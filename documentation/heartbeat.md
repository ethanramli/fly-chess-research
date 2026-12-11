# Heartbeat

A temporary script on the laptop rewrites this page and pushes it at every even hour (00:00, 02:00, ... 22:00) from 2026-12-10 to 2026-12-16, while the researcher is away. Claude writes the first section; the script writes the rest. Results and verdicts stay in [current status](current-status.md).

## What Claude is doing now

Now (2026-12-11 13:55): two runs (1 core each) test a label fix at 100 ideas: the memory's replay answers come from its state at the end of each lesson, before the rest. Seed 4 is at lesson 75; seed 1 started at 13:51. Result: input links tuned with the answers (an upper bound, not the memory) hold 150 ideas on the real wiring, with none below 0.90; at 200 they lose 4. So on the real fly wiring the most any input-link rule can reach is about 3 to 4 times the current 50 ideas, not 100 times.

Goal (set 2026-12-10): find where the memory stops working, and make it 100 times larger without weakening the science.

Rules while you are away: at most 2 CPU cores (a guard pins every Python process to cores 0 and 1; you gave the whole laptop for tonight, so until 2026-12-11 06:00 the guard allows 7 of 8 cores, then returns to 2 by itself); the laptop runs on cable power (battery held, not charging past full, not draining).

Baseline: the memory keeps 50 smell ideas at 0.90 or more each (75: loses 2; 100: loses 7 to 8). 100 times = 5,000 ideas. Chess: 20 lessons of 20 taught boards; 100 times (40,000 boards) cannot be built on this laptop by 2026-12-16.

Findings so far (17:33):
1. The best single linear read of the Kenyon-cell code, trained to the end, keeps 49 of 50 ideas at 0.90 or better (960 boards per idea), but at 100 ideas it cannot even fit its training boards (0.90). The memory itself keeps 92 of 100. So the memory's 31 MBON outputs, each a saturating sum with a fixed approach or avoid sign, already do better than any linear read.
2. A free nonlinear network (not fly wiring) keeps all 50 ideas at 0.965 or better with only 600 boards, so the code holds much more than the memory uses.

3. (17:56) The same 31 MBONs, trained by the best general method to the end, keep 91 of 100 ideas; the memory keeps 92. So the memory already sits at the limit of its own design. It is not forgetting; it runs out of room. No better learning rule can make it 100 times larger. The readout must grow, or the Kenyon cells must change.

Finding 4 (19:12): letting the fly's input links to the Kenyon cells change, on real links only, lifts the 100-idea ceiling: after 15 passes every one of 100 ideas scores at least 0.914 on new boards (mean 0.969), against 16 ideas below 0.90 with fixed links. This is a gradient-trained ceiling, not yet a fly rule. Fly papers support this kind of change on gamma Kenyon cells (Qiao 2022; Boto 2019). The free reader holds 200 ideas on new boards (7 of 200 below 0.90 after 5 passes), so the code has room; the fly's read-out is the bottleneck.

Running now (2 cores): free reader at 500 then 1,000 ideas (at 200 ideas it keeps 199 of 200); gamma-only plastic links at 100 ideas, then the real-memory test above.

Note last edited: 2026-12-11 13:51.

## Automatic status

2026-12-11 14:00, written by the even-hour script.

- Experiment processes running: 2 (bound91.py, bound91.py)

Latest output lines:
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/b91-labfast-ni100-s1.out: seed 1 lesson 25: fast 1.000 after rest 1.000 |w| p50 0.0475 p99 0.4130 max 1.5445
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/b91-labfast-ni100-s4.out: seed 4 lesson 93: fast 0.999 after rest 0.907 |w| p50 0.0862 p99 0.6082 max 3.6239
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/pnkc7-chain.out: PNKC7 DONE
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/pnkc7-all150-e40.out: ten lowest test [0.918, 0.922, 0.922, 0.922, 0.93, 0.934, 0.938, 0.938, 0.938, 0.941]
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/b90-100.out: B90-100 DONE
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/b90-online-ni100-s1.out: END seed 1: right after mean 0.989 min 0.954 <0.90: 0; end mean 0.948 min 0.851 <0.90: 4; test2 drop mean +0.037 max +0.087 >0.15: 0; untaught mean 0.501
- Free memory: 6.5 GB
- Battery: 100%

Recent research commits:
- b6aa4a2 2026-12-11 12:11 docs(memory): wiring reaches 2 to 4 times; answer-free link tuning cuts losses at 100 ideas
- ec7ac2b 2026-12-11 12:01 chore(status): even-hour status 2026-12-11 12:00
- 3bb08d0 2026-12-11 10:00 chore(status): even-hour status 2026-12-11 10:00
- 85deec6 2026-12-11 08:00 chore(status): even-hour status 2026-12-11 08:00
- d758796 2026-12-11 06:00 chore(status): even-hour status 2026-12-11 06:00
