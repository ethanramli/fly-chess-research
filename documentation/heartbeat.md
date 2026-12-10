# Heartbeat

A temporary script on the laptop rewrites this page and pushes it at every even hour (00:00, 02:00, ... 22:00) from 2026-12-10 to 2026-12-16, while the researcher is away. Claude writes the first section; the script writes the rest. Results and verdicts stay in [current status](current-status.md).

## What Claude is doing now

Goal (set 2026-12-10): find where the memory stops working, and make it 100 times larger without weakening the science.

Rules while you are away: at most 2 CPU cores (a guard pins every Python process to cores 0 and 1); the laptop runs on cable power (battery held, not charging past full, not draining).

Now (2026-12-10 17:05, updated 17:02): measuring the hard ceiling on how many smell ideas the fly's Kenyon-cell code can hold.
- Baseline: the memory keeps 50 ideas at 0.90 or more each; at 75 it loses 2, at 100 it loses 7 to 8. 100 times = 5,000 ideas.
- First probe (a pooled linear reader) was not a valid ceiling: at 100 ideas it scored below the memory itself (57 ideas under 0.90 against the memory's 7). Stopped and recorded.
- Running: trained readers on the same boards: 31 real MBON types, 589 real MBON dendrite branches, and a free hidden layer (information limit of the code). With only 600 boards per idea the 31-MBON reader holds 47 of 50 ideas (train 0.995, test 0.944): it runs out of boards before it runs out of room.
- Building: a fast board generator so the readers can train on 4,800 boards per idea (the memory's own budget) at 1,000 to 5,000 ideas.

Decision rule: if even the free reader cannot hold 5,000 ideas at 0.90, no learning rule on this code can, and the work moves to what the memory reads (more reader units inside the real wiring).

Findings so far (17:33):
1. The best single linear read of the Kenyon-cell code, trained to the end, keeps 49 of 50 ideas at 0.90 or better (960 boards per idea), but at 100 ideas it cannot even fit its training boards (0.90). The memory itself keeps 92 of 100. So the memory's 31 MBON outputs, each a saturating sum with a fixed approach or avoid sign, already do better than any linear read.
2. A free nonlinear network (not fly wiring) keeps all 50 ideas at 0.965 or better with only 600 boards, so the code holds much more than the memory uses.

3. (17:56) The same 31 MBONs, trained by the best general method to the end, keep 91 of 100 ideas; the memory keeps 92. So the memory already sits at the limit of its own design. It is not forgetting; it runs out of room. No better learning rule can make it 100 times larger. The readout must grow, or the Kenyon cells must change.

Running now (2 cores): (a) whether letting the existing smell-input-to-Kenyon-cell links change strength adds room (compared against the same links fixed); (b) the 75 real MBON cells instead of 31 types; then (c) whether any reader at all, even a free network that is not fly wiring, can hold 200, 500 and 1,000 ideas from this code.

Note last edited: 2026-12-10 17:56.

## Automatic status

2026-12-10 18:00, written by the even-hour script.

- Experiment processes running: 0

Latest output lines:
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/mbon-chain.out: ten lowest test [0.824, 0.867, 0.875, 0.883, 0.887, 0.891, 0.891, 0.891, 0.898, 0.902]
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/free-chain.out: (empty)
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/pnkc-chain.out: seed 1 pnkc gfix 1 ideas 100 bpi 1920 k 256 gmax 4.0 epoch 5: train 0.908 test mean 0.908 min 0.746 <0.90 37 <0.80 3 gain mean 1.000 sd 0.000 (852s)
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/ceil_lin-s1.out: LIN STOPPED 17:38 (K512/graded linear comparisons dropped: linear read already fails training at 100 ideas)
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/ceil_mlp-s1.out: seed 1 mlp ideas 50 ntr 600 epoch 20: train 1.000 test mean 0.987 min 0.965 <0.90 0 <0.80 0 (1007s)
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/lever-grid.out: GRID STOPPED 17:22 (superseded by ceil_lin convex ceiling)
- Free memory: 4.9 GB
- Battery: 101%

Recent research commits:
- 900ed93 2026-12-10 16:28 docs(memory): memory meets its requirements with limits; unseen boards move to reasoning
- 3dac48a 2026-12-10 15:42 docs(memory): the retest pass does not meet the memory requirements
- 10154ed 2026-12-10 15:37 docs(memory): both retests pass all five fixed tests, limits first
- 4095d0d 2026-12-10 02:10 docs(status): both memory retests are running
- 0ee8fc9 2026-12-09 21:32 docs(memory): fix retest rules before the retest runs
