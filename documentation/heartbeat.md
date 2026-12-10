# Heartbeat

A temporary script on the laptop rewrites this page and pushes it at every even hour (00:00, 02:00, ... 22:00) from 2026-12-10 to 2026-12-16, while the researcher is away. Claude writes the first section; the script writes the rest. Results and verdicts stay in [current status](current-status.md).

## What Claude is doing now

2026-12-10 16:45. New goal from the researcher (away until 2026-12-16): find the limits of the memory (Volume 2, chapters 3 and 5) and make it 100 times better without weakening the science.

Now: reading the memory code and its capacity results to measure where it fails. The memory currently keeps about 50 lessons (75 lessons lost 2, 100 lessons lost 7 to 8 on tuning seeds). No experiment is running yet.

Note last edited: 2026-12-10 16:38.

## Automatic status

2026-12-10 16:40, written by the even-hour script.

- Experiment processes running: 0

Latest output lines:
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/retest86b-shuffle-s39.out: END seed 39: right after mean 0.035 min 0.000 <0.60: 20; end mean 0.035 min 0.000; test2 drop mean +0.000 max +0.000 >0.15: 0; wall 3473s
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/retest86b-shuffle-s38.out: END seed 38: right after mean 0.028 min 0.000 <0.60: 20; end mean 0.025 min 0.000; test2 drop mean +0.000 max +0.000 >0.15: 0; wall 5382s
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/retest86a-shuffle-s50.out: END seed 50: right after mean 0.509 min 0.089 <0.90: 50; end mean 0.511 min 0.068 <0.90: 49; test2 drop mean -0.005 max +0.082 >0.15: 0; untaught mean 0.487
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/retest86b-shuffle-s37.out: END seed 37: right after mean 0.050 min 0.000 <0.60: 20; end mean 0.053 min 0.000; test2 drop mean +0.000 max +0.000 >0.15: 0; wall 6313s
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/retest86b-swap-s39.out: END seed 39: right after mean 0.000 min 0.000 <0.60: 20; end mean 0.000 min 0.000; test2 drop mean +0.000 max +0.000 >0.15: 0; wall 6389s
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/retest86b-swap-s38.out: END seed 38: right after mean 0.000 min 0.000 <0.60: 20; end mean 0.000 min 0.000; test2 drop mean +0.000 max +0.000 >0.15: 0; wall 6445s
- Free memory: 5.0 GB
- Battery: 101%

Recent research commits:
- 900ed93 2026-12-10 16:28 docs(memory): memory meets its requirements with limits; unseen boards move to reasoning
- 3dac48a 2026-12-10 15:42 docs(memory): the retest pass does not meet the memory requirements
- 10154ed 2026-12-10 15:37 docs(memory): both retests pass all five fixed tests, limits first
- 4095d0d 2026-12-10 02:10 docs(status): both memory retests are running
- 0ee8fc9 2026-12-09 21:32 docs(memory): fix retest rules before the retest runs
