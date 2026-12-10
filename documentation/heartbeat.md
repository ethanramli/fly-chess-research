# Heartbeat

A temporary script on the laptop rewrites this page and pushes it at every even hour (00:00, 02:00, ... 22:00) from 2026-12-10 to 2026-12-16, while the researcher is away. Claude writes the first section; the script writes the rest. Results and verdicts stay in [current status](current-status.md).

## What Claude is doing now

Goal (set 2026-12-10): find where the memory stops working, and make it 100 times larger without weakening the science.

Rules while you are away: at most 2 CPU cores (a guard pins every Python process to cores 0 and 1); the laptop runs on cable power (battery held, not charging past full, not draining).

Baseline: the memory keeps 50 smell ideas at 0.90 or more each (75: loses 2; 100: loses 7 to 8). 100 times = 5,000 ideas. Chess: 20 lessons of 20 taught boards; 100 times (40,000 boards) cannot be built on this laptop by 2026-12-16.

Findings so far (17:33):
1. The best single linear read of the Kenyon-cell code, trained to the end, keeps 49 of 50 ideas at 0.90 or better (960 boards per idea), but at 100 ideas it cannot even fit its training boards (0.90). The memory itself keeps 92 of 100. So the memory's 31 MBON outputs, each a saturating sum with a fixed approach or avoid sign, already do better than any linear read.
2. A free nonlinear network (not fly wiring) keeps all 50 ideas at 0.965 or better with only 600 boards, so the code holds much more than the memory uses.

3. (17:56) The same 31 MBONs, trained by the best general method to the end, keep 91 of 100 ideas; the memory keeps 92. So the memory already sits at the limit of its own design. It is not forgetting; it runs out of room. No better learning rule can make it 100 times larger. The readout must grow, or the Kenyon cells must change.

Finding 4 (19:12): letting the fly's input links to the Kenyon cells change, on real links only, lifts the 100-idea ceiling: after 15 passes every one of 100 ideas scores at least 0.914 on new boards (mean 0.969), against 16 ideas below 0.90 with fixed links. This is a gradient-trained ceiling, not yet a fly rule. Fly papers support this kind of change on gamma Kenyon cells (Qiao 2022; Boto 2019). The free reader holds 200 ideas on new boards (7 of 200 below 0.90 after 5 passes), so the code has room; the fly's read-out is the bottleneck.

Running now (2 cores): free reader at 200, 500, 1,000 ideas. a local, answer-free rule for the input links (100 ideas); queued: plastic links on gamma cells only (100 ideas), then plastic vs fixed at 200 ideas.

Note last edited: 2026-12-10 19:11.

## Automatic status

2026-12-10 20:00, written by the even-hour script.

- Experiment processes running: 2 (ceil_pnkc.py, ceil_stream.py)

Latest output lines:
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/free-chain.out: ten lowest test [0.887, 0.906, 0.91, 0.914, 0.914, 0.914, 0.914, 0.918, 0.918, 0.922]
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/pnkc2-chain.out: seed 1 pnkc gfix 0 gamma 0 rule hebb ideas 100 bpi 1920 k 256 gmax 4.0 epoch 10: train 0.956 test mean 0.946 min 0.844 <0.90 13 <0.80 0 gain mean 1.385 sd 1.168
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/pnkc-chain.out: PNKC DONE
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/mbon200-chain.out: (empty)
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/mbon-chain.out: MBON DONE
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/ceil_lin-s1.out: LIN STOPPED 17:38 (K512/graded linear comparisons dropped: linear read already fails training at 100 ideas)
- Free memory: 4.8 GB
- Battery: 101%

Recent research commits:
- 47c2515 2026-12-10 19:26 docs(memory): capacity limits study, first ceilings and plastic input links
- 77d0658 2026-12-10 18:00 chore(status): even-hour status 2026-12-10 18:00
- 004d2a1 2026-12-10 16:40 chore(status): even-hour status 2026-12-10 16:40
- 900ed93 2026-12-10 16:28 docs(memory): memory meets its requirements with limits; unseen boards move to reasoning
- 3dac48a 2026-12-10 15:42 docs(memory): the retest pass does not meet the memory requirements
