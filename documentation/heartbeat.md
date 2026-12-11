# Heartbeat

A temporary script on the laptop rewrites this page and pushes it at every even hour (00:00, 02:00, ... 22:00) from 2026-12-10 to 2026-12-16, while the researcher is away. Claude writes the first section; the script writes the rest. Results and verdicts stay in [current status](current-status.md).

## What Claude is doing now

Now (2026-12-11 10:50): in-lesson input-link tuning at 100 ideas, seed 4: 7 of 100 ideas below 0.90 (memory alone 9). Small gain, does not hold 100. Diagnosis: late-taught ideas fail most, because the saved practice labels are the memory's own answers taken after the rest, when late ideas have already slipped to 0.90-0.96; later rests replay those wrong labels. Fix queued (bound91 LABW=fast): take the labels at the end of the lesson, when the memory is 0.997+ right. Still no true answers. Pass rule written first: fewer losses than memory alone on both seeds (9 and 10). Upper-bound probe: with every input link tuned using answers, 200 ideas leaves 4 below 0.90, so the real wiring's reach is between 100 and 200 ideas (2 to 4 times today's 50); 100 times is not reachable on the fly's real links. A 150-idea probe is running.

Goal (set 2026-12-10): find where the memory stops working, and make it 100 times larger without weakening the science.

Rules while you are away: at most 2 CPU cores (a guard pins every Python process to cores 0 and 1; you gave the whole laptop for tonight, so until 2026-12-11 06:00 the guard allows 7 of 8 cores, then returns to 2 by itself); the laptop runs on cable power (battery held, not charging past full, not draining).

Baseline: the memory keeps 50 smell ideas at 0.90 or more each (75: loses 2; 100: loses 7 to 8). 100 times = 5,000 ideas. Chess: 20 lessons of 20 taught boards; 100 times (40,000 boards) cannot be built on this laptop by 2026-12-16.

Findings so far (17:33):
1. The best single linear read of the Kenyon-cell code, trained to the end, keeps 49 of 50 ideas at 0.90 or better (960 boards per idea), but at 100 ideas it cannot even fit its training boards (0.90). The memory itself keeps 92 of 100. So the memory's 31 MBON outputs, each a saturating sum with a fixed approach or avoid sign, already do better than any linear read.
2. A free nonlinear network (not fly wiring) keeps all 50 ideas at 0.965 or better with only 600 boards, so the code holds much more than the memory uses.

3. (17:56) The same 31 MBONs, trained by the best general method to the end, keep 91 of 100 ideas; the memory keeps 92. So the memory already sits at the limit of its own design. It is not forgetting; it runs out of room. No better learning rule can make it 100 times larger. The readout must grow, or the Kenyon cells must change.

Finding 4 (19:12): letting the fly's input links to the Kenyon cells change, on real links only, lifts the 100-idea ceiling: after 15 passes every one of 100 ideas scores at least 0.914 on new boards (mean 0.969), against 16 ideas below 0.90 with fixed links. This is a gradient-trained ceiling, not yet a fly rule. Fly papers support this kind of change on gamma Kenyon cells (Qiao 2022; Boto 2019). The free reader holds 200 ideas on new boards (7 of 200 below 0.90 after 5 passes), so the code has room; the fly's read-out is the bottleneck.

Running now (2 cores): free reader at 500 then 1,000 ideas (at 200 ideas it keeps 199 of 200); gamma-only plastic links at 100 ideas, then the real-memory test above.

Note last edited: 2026-12-11 10:42.

## Automatic status

2026-12-11 12:00, written by the even-hour script.

- Experiment processes running: 2 (ceil_pnkc.py, bound91.py)

Latest output lines:
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/b91-labfast-ni100-s4.out: seed 4 lesson 45: fast 0.999 after rest 0.994 |w| p50 0.0813 p99 0.6085 max 2.9606
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/pnkc7-all150-e40.out: seed 1 pnkc gfix 0 gamma 0 rule grad ideas 150 bpi 1920 k 256 gmax 4.0 epoch 20: train 0.979 test mean 0.959 min 0.801 <0.90 3 <0.80 0 gain mean 0.930 sd 0.242 
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/b90-100.out: B90-100 DONE
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/b90-online-ni100-s1.out: END seed 1: right after mean 0.989 min 0.954 <0.90: 0; end mean 0.948 min 0.851 <0.90: 4; test2 drop mean +0.037 max +0.087 >0.15: 0; untaught mean 0.501
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/b91-labfast-ni100-s1.out: (empty)
- sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/b91-chain.out: (empty)
- Free memory: 6.6 GB
- Battery: 100%

Recent research commits:
- c1d45ba 2026-12-11 04:41 docs(memory): memory alone holds 50 to 100 ideas; input-link tuning cuts losses
- 324546a 2026-12-11 04:00 chore(status): even-hour status 2026-12-11 04:00
- b2f5cc2 2026-12-11 02:00 chore(status): even-hour status 2026-12-11 02:00
- a43b67d 2026-12-11 00:00 chore(status): even-hour status 2026-12-11 00:00
- 3f17578 2026-12-10 22:00 chore(status): even-hour status 2026-12-10 22:00
