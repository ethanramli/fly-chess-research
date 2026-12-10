# Heartbeat

A temporary script on the laptop rewrites this page and pushes it at every even hour (00:00, 02:00, ... 22:00) from 2026-12-10 to 2026-12-16, while the researcher is away. Claude writes the first section; the script writes the rest. Results and verdicts stay in [current status](current-status.md).

## What Claude is doing now

Now (2026-12-10 23:05): batched replay passed its check on both seeds (end mean 0.9855 and 0.9860 against 0.9845 and 0.9861 unbatched; every idea at 0.95 or above), and is 3 times faster. Running overnight: at 100 ideas, the memory alone and the memory with input links tuned without answers (seeds 1 and 4, done about 03:30); the gamma-cell-only input-link probe at 200 ideas; the free reader at 500 ideas with 3 times more boards. Next: cap the replays per rest so that run time grows with the lesson count, not its square; this is needed to test 200, 500 and more ideas.

Goal (set 2026-12-10): find where the memory stops working, and make it 100 times larger without weakening the science.

Rules while you are away: at most 2 CPU cores (a guard pins every Python process to cores 0 and 1; you gave the whole laptop for tonight, so until 2026-12-11 06:00 the guard allows 7 of 8 cores, then returns to 2 by itself); the laptop runs on cable power (battery held, not charging past full, not draining).

Baseline: the memory keeps 50 smell ideas at 0.90 or more each (75: loses 2; 100: loses 7 to 8). 100 times = 5,000 ideas. Chess: 20 lessons of 20 taught boards; 100 times (40,000 boards) cannot be built on this laptop by 2026-12-16.

Findings so far (17:33):
1. The best single linear read of the Kenyon-cell code, trained to the end, keeps 49 of 50 ideas at 0.90 or better (960 boards per idea), but at 100 ideas it cannot even fit its training boards (0.90). The memory itself keeps 92 of 100. So the memory's 31 MBON outputs, each a saturating sum with a fixed approach or avoid sign, already do better than any linear read.
2. A free nonlinear network (not fly wiring) keeps all 50 ideas at 0.965 or better with only 600 boards, so the code holds much more than the memory uses.

3. (17:56) The same 31 MBONs, trained by the best general method to the end, keep 91 of 100 ideas; the memory keeps 92. So the memory already sits at the limit of its own design. It is not forgetting; it runs out of room. No better learning rule can make it 100 times larger. The readout must grow, or the Kenyon cells must change.

Finding 4 (19:12): letting the fly's input links to the Kenyon cells change, on real links only, lifts the 100-idea ceiling: after 15 passes every one of 100 ideas scores at least 0.914 on new boards (mean 0.969), against 16 ideas below 0.90 with fixed links. This is a gradient-trained ceiling, not yet a fly rule. Fly papers support this kind of change on gamma Kenyon cells (Qiao 2022; Boto 2019). The free reader holds 200 ideas on new boards (7 of 200 below 0.90 after 5 passes), so the code has room; the fly's read-out is the bottleneck.

Running now (2 cores): free reader at 500 then 1,000 ideas (at 200 ideas it keeps 199 of 200); gamma-only plastic links at 100 ideas, then the real-memory test above.

Note last edited: 2026-12-10 23:02.

## Automatic status

2026-12-11 00:00, written by the even-hour script.

- Experiment processes running: 8 (bound88.py, bound88.py, bound88.py, bound88.py, ceil_pnkc.py, bound89.py, bound89.py, ceil_stream.py)

Latest output lines:
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/b89-cal-s4.out: seed 4 lesson 49: fast 1.000 after rest 0.999 |w| p50 0.0766 p99 0.5889 max 2.0112
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/b88-ctrl-ni100-s1.out: seed 1 lesson 70: fast 0.998 after rest 0.979 |w| p50 0.0943 p99 0.6623 max 3.1083
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/b88-expo15-ni100-s4.out: seed 4 lesson 52: fast 1.000 after rest 0.986 |w| p50 0.0503 p99 0.7149 max 3.0386
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/b88-expo15-ni100-s1.out: seed 1 lesson 51: fast 0.998 after rest 0.997 |w| p50 0.0506 p99 0.7103 max 2.2670
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/b89-cal-s1.out: seed 1 lesson 46: fast 1.000 after rest 1.000 |w| p50 0.0777 p99 0.5658 max 2.3388
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/b88-ctrl-ni100-s4.out: seed 4 lesson 70: fast 0.998 after rest 0.977 |w| p50 0.0939 p99 0.6570 max 3.2800
- Free memory: 1.4 GB
- Battery: 101%

Recent research commits:
- b854ed3 2026-12-10 20:32 docs(memory): answer-free input-link rule result; real-memory test queued
- de1ee71 2026-12-10 20:12 docs(memory): fix capacity study rules before memory runs
- 5b71d1e 2026-12-10 20:00 chore(status): even-hour status 2026-12-10 20:00
- 47c2515 2026-12-10 19:26 docs(memory): capacity limits study, first ceilings and plastic input links
- 77d0658 2026-12-10 18:00 chore(status): even-hour status 2026-12-10 18:00
