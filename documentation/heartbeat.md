# Heartbeat

A temporary script on the laptop rewrites this page and pushes it at every even hour (00:00, 02:00, ... 22:00) from 2026-12-10 to 2026-12-16, while the researcher is away. Claude writes the first section; the script writes the rest. Results and verdicts stay in [current status](current-status.md).

## What Claude is doing now

Now (2026-12-10 20:50): the input links from smell cells to Kenyon cells are the lever: trained without answers, they cut ideas below 0.90 at 100 ideas from 16 to 5 in a probe. Runs were too slow (one 100-idea run took 12 hours), so a batched replay that keeps the same random draws now runs about 3 times faster. It must first match the old memory at 50 ideas on seeds 1 and 4 (mean within 0.01, every idea at 0.90 or above). Then, at 100 ideas: the memory alone, and the memory with the answer-free link tuning before lesson 1. Fly evidence ties these links to learning, not passive smelling (Baltruschat et al. 2021), so this pair measures the most the lever could give.

Goal (set 2026-12-10): find where the memory stops working, and make it 100 times larger without weakening the science.

Rules while you are away: at most 2 CPU cores (a guard pins every Python process to cores 0 and 1; you gave the whole laptop for tonight, so until 2026-12-11 06:00 the guard allows 7 of 8 cores, then returns to 2 by itself); the laptop runs on cable power (battery held, not charging past full, not draining).

Baseline: the memory keeps 50 smell ideas at 0.90 or more each (75: loses 2; 100: loses 7 to 8). 100 times = 5,000 ideas. Chess: 20 lessons of 20 taught boards; 100 times (40,000 boards) cannot be built on this laptop by 2026-12-16.

Findings so far (17:33):
1. The best single linear read of the Kenyon-cell code, trained to the end, keeps 49 of 50 ideas at 0.90 or better (960 boards per idea), but at 100 ideas it cannot even fit its training boards (0.90). The memory itself keeps 92 of 100. So the memory's 31 MBON outputs, each a saturating sum with a fixed approach or avoid sign, already do better than any linear read.
2. A free nonlinear network (not fly wiring) keeps all 50 ideas at 0.965 or better with only 600 boards, so the code holds much more than the memory uses.

3. (17:56) The same 31 MBONs, trained by the best general method to the end, keep 91 of 100 ideas; the memory keeps 92. So the memory already sits at the limit of its own design. It is not forgetting; it runs out of room. No better learning rule can make it 100 times larger. The readout must grow, or the Kenyon cells must change.

Finding 4 (19:12): letting the fly's input links to the Kenyon cells change, on real links only, lifts the 100-idea ceiling: after 15 passes every one of 100 ideas scores at least 0.914 on new boards (mean 0.969), against 16 ideas below 0.90 with fixed links. This is a gradient-trained ceiling, not yet a fly rule. Fly papers support this kind of change on gamma Kenyon cells (Qiao 2022; Boto 2019). The free reader holds 200 ideas on new boards (7 of 200 below 0.90 after 5 passes), so the code has room; the fly's read-out is the bottleneck.

Running now (2 cores): free reader at 500 then 1,000 ideas (at 200 ideas it keeps 199 of 200); gamma-only plastic links at 100 ideas, then the real-memory test above.

Note last edited: 2026-12-10 21:58.

## Automatic status

2026-12-10 22:00, written by the even-hour script.

- Experiment processes running: 7 (ceil_stream.py, bound88.py, bound88.py, bound88.py, bound88.py, bound88.py, bound88.py)

Latest output lines:
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/b88-cal-s4.out: seed 4 lesson 1: fast 1.000 after rest 1.000 |w| p50 0.0057 p99 0.0829 max 0.1417
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/b88-cal-s1.out: seed 1 lesson 29: fast 1.000 after rest 0.998 |w| p50 0.0564 p99 0.4643 max 1.8013
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/b88-expo15-ni100-s4.out: (empty)
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/b88-ctrl-ni100-s4.out: (empty)
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/b88-expo15-ni100-s1.out: (empty)
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/b88-ctrl-ni100-s1.out: (empty)
- Free memory: 5.2 GB
- Battery: 101%

Recent research commits:
- b854ed3 2026-12-10 20:32 docs(memory): answer-free input-link rule result; real-memory test queued
- de1ee71 2026-12-10 20:12 docs(memory): fix capacity study rules before memory runs
- 5b71d1e 2026-12-10 20:00 chore(status): even-hour status 2026-12-10 20:00
- 47c2515 2026-12-10 19:26 docs(memory): capacity limits study, first ceilings and plastic input links
- 77d0658 2026-12-10 18:00 chore(status): even-hour status 2026-12-10 18:00
