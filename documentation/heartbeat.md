# Heartbeat

A temporary script on the laptop rewrites this page and pushes it at every even hour (00:00, 02:00, ... 22:00) from 2026-12-10 to 2026-12-16, while the researcher is away. Claude writes the first section; the script writes the rest. Results and verdicts stay in [current status](current-status.md).

## What Claude is doing now

Now (2026-12-11 20:00): the cable power dropped at 17:52. The laptop ran on battery, went flat and restarted at 19:53, so the 18:00 status push could not reach GitHub (sent at 19:59) and both combined runs (seed 4 had reached lesson 81 of 100, seed 1 lesson 67) were lost. Both restarted at 19:59; they end around 04:00. A new guard now pauses the runs whenever the cable is out and resumes them when it is back, and it starts by itself after a reboot. Battery: charging from 1%; it will hold at 60%. Results so far at 100 ideas (ideas below 0.90, seeds 4 and 1): memory alone 9 and 10; in-lesson link tuning 7 and 4; label fix 6 and 9. Upper bound on the real wiring: about 150 ideas (3 times the current 50).

Goal (set 2026-12-10): find where the memory stops working, and make it 100 times larger without weakening the science.

Rules while you are away: at most 2 CPU cores (a guard pins every Python process to cores 0 and 1; you gave the whole laptop for tonight, so until 2026-12-11 06:00 the guard allows 7 of 8 cores, then returns to 2 by itself); the laptop runs on cable power (battery held, not charging past full, not draining).

Baseline: the memory keeps 50 smell ideas at 0.90 or more each (75: loses 2; 100: loses 7 to 8). 100 times = 5,000 ideas. Chess: 20 lessons of 20 taught boards; 100 times (40,000 boards) cannot be built on this laptop by 2026-12-16.

Findings so far (17:33):
1. The best single linear read of the Kenyon-cell code, trained to the end, keeps 49 of 50 ideas at 0.90 or better (960 boards per idea), but at 100 ideas it cannot even fit its training boards (0.90). The memory itself keeps 92 of 100. So the memory's 31 MBON outputs, each a saturating sum with a fixed approach or avoid sign, already do better than any linear read.
2. A free nonlinear network (not fly wiring) keeps all 50 ideas at 0.965 or better with only 600 boards, so the code holds much more than the memory uses.

3. (17:56) The same 31 MBONs, trained by the best general method to the end, keep 91 of 100 ideas; the memory keeps 92. So the memory already sits at the limit of its own design. It is not forgetting; it runs out of room. No better learning rule can make it 100 times larger. The readout must grow, or the Kenyon cells must change.

Finding 4 (19:12): letting the fly's input links to the Kenyon cells change, on real links only, lifts the 100-idea ceiling: after 15 passes every one of 100 ideas scores at least 0.914 on new boards (mean 0.969), against 16 ideas below 0.90 with fixed links. This is a gradient-trained ceiling, not yet a fly rule. Fly papers support this kind of change on gamma Kenyon cells (Qiao 2022; Boto 2019). The free reader holds 200 ideas on new boards (7 of 200 below 0.90 after 5 passes), so the code has room; the fly's read-out is the bottleneck.

Running now (2 cores): free reader at 500 then 1,000 ideas (at 200 ideas it keeps 199 of 200); gamma-only plastic links at 100 ideas, then the real-memory test above.

Note last edited: 2026-12-11 20:00.

## Automatic status

2026-12-11 22:00, written by the even-hour script.

- Experiment processes running: 4 (bound91.py, bound91.py, ceil_pnkc_k512.py, ceil_pnkc.py)

Latest output lines:
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/b92-combo-ni100-s1.out: ONLINE seed 1 lesson 30: gain mean 1.287 sd 0.883
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/b92-combo-ni100-s4.out: seed 4 lesson 28: fast 1.000 after rest 0.996 |w| p50 0.0330 p99 0.4367 max 1.7837
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/probe-dahebb-ni100-s1.out: seed 1 pnkc gfix 0 gamma 0 rule dahebb ideas 100 bpi 1920 k 256 gmax 4.0 epoch 10: train 0.954 test mean 0.945 min 0.844 <0.90 13 <0.80 0 gain mean 1.393 sd 1.1
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/b93-k512.out: (empty)
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/probe-k512-ni100-s1.out: seed 1 pnkc gfix 1 gamma 0 rule grad ideas 100 bpi 1920 k 512 gmax 4.0 epoch 10: train 0.960 test mean 0.947 min 0.809 <0.90 5 <0.80 0 gain mean 1.000 sd 0.000 
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/probe-dahebb.chain.out: (empty)
- Free memory: 6.0 GB
- Battery: 31%

Recent research commits:
- affc621 2026-12-11 21:51 docs(memory): label fix gives 6 and 9 lost at 100 ideas; status after the power cut
- bb4228f 2026-12-11 20:00 chore(status): even-hour status 2026-12-11 20:00
- f35e8b5 2026-12-11 18:10 chore(status): even-hour status 2026-12-11 18:10
- 27dd88f 2026-12-11 16:00 chore(status): even-hour status 2026-12-11 16:00
- 9853a87 2026-12-11 14:00 chore(status): even-hour status 2026-12-11 14:00
