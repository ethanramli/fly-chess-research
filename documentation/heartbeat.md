# Heartbeat

A temporary script on the laptop rewrites this page and pushes it at every even hour (00:00, 02:00, ... 22:00) from 2026-12-10 to 2026-12-16, while the researcher is away. Claude writes the first section; the script writes the rest. Results and verdicts stay in [current status](current-status.md).

## What Claude is doing now

Now (2026-12-11 22:00): two bound probes at 100 ideas run until about 22:50. (1) 512 active Kenyon cells (9.9%, the top of the 5 to 10% seen in flies) with fixed links: 5 of 100 below 0.90 at pass 10, against 16 with 256 cells after all 15 passes. If it ends at 8 or fewer, the real memory with 512 cells starts on seeds 4 and 1 by itself. (2) Dopamine-gated input-link rule: 13 at pass 10, the same as the plain rule, so no gain so far. The combined fix (link tuning plus label fix) runs on seeds 4 and 1, ends about 04:00. Report and status pushed (affc621).

Goal (set 2026-12-10): find where the memory stops working, and make it 100 times larger without weakening the science.

Rules while you are away: at most 2 CPU cores (a guard pins every Python process to cores 0 and 1). The laptop runs on cable power and holds the battery at 60%. If the cable power drops, the guard pauses the research runs until it returns (added after the power cut at 17:52 on 2026-12-11).

Baseline: the memory keeps 50 smell ideas at 0.90 or more each (75: loses 2; 100: loses 7 to 8). 100 times = 5,000 ideas. Chess: 20 lessons of 20 taught boards; 100 times (40,000 boards) cannot be built on this laptop by 2026-12-16.

Findings so far (17:33):
1. The best single linear read of the Kenyon-cell code, trained to the end, keeps 49 of 50 ideas at 0.90 or better (960 boards per idea), but at 100 ideas it cannot even fit its training boards (0.90). The memory itself keeps 92 of 100. So the memory's 31 MBON outputs, each a saturating sum with a fixed approach or avoid sign, already do better than any linear read.
2. A free nonlinear network (not fly wiring) keeps all 50 ideas at 0.965 or better with only 600 boards, so the code holds much more than the memory uses.

3. (17:56) The same 31 MBONs, trained by the best general method to the end, keep 91 of 100 ideas; the memory keeps 92. So the memory already sits at the limit of its own design. It is not forgetting; it runs out of room. No better learning rule can make it 100 times larger. The readout must grow, or the Kenyon cells must change.

Finding 4 (19:12): letting the fly's input links to the Kenyon cells change, on real links only, lifts the 100-idea ceiling: after 15 passes every one of 100 ideas scores at least 0.914 on new boards (mean 0.969), against 16 ideas below 0.90 with fixed links. This is a gradient-trained ceiling, not yet a fly rule. Fly papers support this kind of change on gamma Kenyon cells (Qiao 2022; Boto 2019). The free reader holds 200 ideas on new boards (7 of 200 below 0.90 after 5 passes), so the code has room; the fly's read-out is the bottleneck.

Running now (2 cores): free reader at 500 then 1,000 ideas (at 200 ideas it keeps 199 of 200); gamma-only plastic links at 100 ideas, then the real-memory test above.

Note last edited: 2026-12-11 22:01.

## Automatic status

2026-12-12 00:00, written by the even-hour script.

- Experiment processes running: 5 (bound91.py, bound91.py, bound93.py, bound93.py, ceil_pnkc_k512.py)

Latest output lines:
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/b93-k512-ni100-s4.out: seed 4 lesson 66: fast 0.999 after rest 0.988 |w| p50 0.0728 p99 0.5360 max 1.9416
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/b92-combo-ni100-s1.out: seed 1 lesson 47: fast 1.000 after rest 0.997 |w| p50 0.0569 p99 0.6243 max 1.7387
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/b93-k512-ni100-s1.out: seed 1 lesson 54: fast 0.997 after rest 0.994 |w| p50 0.0680 p99 0.4881 max 1.2720
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/b92-combo-ni100-s4.out: seed 4 lesson 42: fast 1.000 after rest 0.997 |w| p50 0.0523 p99 0.5967 max 2.1501
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/probe-k512-ni200-s1.out: seed 1 pnkc gfix 1 gamma 0 rule grad ideas 200 bpi 1920 k 512 gmax 4.0 epoch 10: train 0.896 test mean 0.879 min 0.660 <0.90 128 <0.80 14 gain mean 1.000 sd 0.0
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/b94-gate.out: (empty)
- Free memory: 4.8 GB
- Battery: 59%

Recent research commits:
- affc621 2026-12-11 21:51 docs(memory): label fix gives 6 and 9 lost at 100 ideas; status after the power cut
- bb4228f 2026-12-11 20:00 chore(status): even-hour status 2026-12-11 20:00
- f35e8b5 2026-12-11 18:10 chore(status): even-hour status 2026-12-11 18:10
- 27dd88f 2026-12-11 16:00 chore(status): even-hour status 2026-12-11 16:00
- 9853a87 2026-12-11 14:00 chore(status): even-hour status 2026-12-11 14:00
