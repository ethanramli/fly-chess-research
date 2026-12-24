# Heartbeat

A temporary script on the laptop rewrites this page and pushes it at every even hour (00:00, 02:00, ... 22:00) while the researcher is away (2026-12-10 to 12-16, then from 2026-12-19). Claude writes the first section; the script writes the rest. Results and verdicts stay in [current status](current-status.md).

## What Claude is doing now

Goal (set 2026-12-10): find where the memory stops working, and make it 100 times larger without weakening the science.

Status 2026-12-16 19:20: the capacity study has its answer.
- The memory holds 50 ideas today. The best fly-supported version holds 81: all five final runs on fresh seeds lose 0 (lowest end score 0.913 to 0.933), by a rule written before any 81-idea run. 75 ideas also passed 5 of 5. 87 fails (seed 52 loses 1).
- Gain: at most 1.6 times. The memory alone was not run at 81; it loses 2 at 75, so its own limit is 50 to 74.
- 100 times is out of reach on the fly's real wiring: gradient-trained upper bounds put any fly-supported change at 100 to 150 ideas, and at 500 ideas the best bound still leaves 367 below 0.90. The wall is the 31 fixed-valence MBON types that must separate every idea at once.
- Still running: 87-idea finals on seeds 53 and 54 (lesson 82 of 87, end about 21:00). They cannot change the verdict; they complete the record.

Rules kept: cable power, battery held near 56%; 2 cores outside 22:00 to 04:00; Wi-Fi watch on; even-hour pushes.
Full write-up: research/reports/sparse-consolidating-memory/README.md

<!-- queue -->
2026-12-16 20:10 capacity queue, stage: best stack: finals ni87
alone: s4 lost 9, s1 lost 10
tuning: s4 lost 7, s1 lost 4
label: s4 lost 6, s1 lost 9
combo: s4 lost 2, s1 lost 3
k512: s4 lost 6, s1 lost 5
k512tune: s4 lost 2, s1 lost 4
gate: s4 not finished, s1 lost 4
lobe: s4 lost 7, s1 lost 13
stack: s4 lost 1, s1 lost 4
jobs running: b98-final-stack-ni87-s55
<!-- /queue -->

Note last edited: 2026-12-16 20:10.

## Automatic status

2026-12-24 14:00, written by the even-hour script.

- Experiment processes running: 13 (guard.py, fairshare.py, run.py, run.py, run.py, run.py, run.py, run.py, run_engineered_extra.py, guard.py, reader_ceiling.py, c1_score_check.py, scan.py)

Latest output lines:
- c1-score-check-2026-12-24/check.out: 0.1 1-2 {'full': [27.2, 19.6], 'idea1': [15.4, 23.8], 'idea2': [26.1, 18.0], 'fresh': [15.5, 15.6], 'fixed-sum': [22.2, 21.6]}
- phase-bc-sets-2026-12-24/trials-train.out: idea-3 good 395, bad 1128, boards 760, boards with both 198
- phase-bc-sets-2026-12-24/train-idea-2.out: {"set":"idea-2","games":120,"movesTried":9084,"pairs":240,"kinds":{"idea-2":240},"balance":{"ownCount":-1,"opponentCount":-2,"ownMaterial":8.999999999999064,"op
- phase-bc-sets-2026-12-24/dev-idea-2.out: {"set":"idea-2","games":48,"movesTried":1876,"pairs":48,"kinds":{"idea-2":48},"balance":{"ownCount":1,"opponentCount":-1,"ownMaterial":8.999999999999876,"oppone
- phase-bc-sets-2026-12-24/dev-idea-1.out: {"set":"idea-1","games":48,"movesTried":140,"pairs":48,"kinds":{"idea-1":48},"balance":{"ownCount":0,"opponentCount":1,"ownMaterial":0,"opponentMaterial":-0.999
- phase-bc-sets-2026-12-24/dev-idea-3.out: {"set":"idea-3","games":48,"movesTried":72,"pairs":48,"kinds":{"idea-3":48},"balance":{"ownCount":0,"opponentCount":0,"ownMaterial":0,"opponentMaterial":193.999
- Free memory: 3.2 GB
- Battery: 59%

Recent research commits:
- 23e15e8 2026-12-24 13:58 docs(status): Phase B to C2 sets are built, C1 score check running
- f218512 2026-12-24 13:47 chore(heartbeat): status 2026-12-24 13:47
- 31e0bfd 2026-12-24 13:38 fix(data): pin practice pairs may move a piece; audit every Phase B to C2 set
- 69105f2 2026-12-24 13:30 fix(data): ordinary Phase B pairs move one piece, so piece counts cannot give the answer
- 3d54856 2026-12-24 13:16 docs(reasoning): the fly's code collapses between its visual cells and its Kenyon cells

## Last heartbeat

2026-12-24 15:48, written by the heartbeat script.

- Experiment processes running: 7
- run c1-score-check-2026-12-24: status done (started 2026-12-24 13:47:26)
  last output: can express partly reachable {0.1: 0.5166666666666667, 0.3: 0.1, 1.0: 0.0} {0.1: [-2.0, 0.0, 6.0, 12.0, 14.0], 0.3: [-10.0, -6.05, 1.0, 6.0, 7.0], 1.0: [-7.0, -
- run phase-bc-sets-2026-12-24: status done (started 2026-12-24 13:31:43)
  last output: idea-3 good 395, bad 1128, boards 760, boards with both 198
- run phase-a-fixes-v3-2026-12-24: status waiting (started 2026-12-24 11:48:01)
- run phase-checks-2026-12-24: status waiting (started 2026-12-24 11:28:21)
- run phase-a-fixes-v2-2026-12-24: status done (started 2026-12-24 10:49:45)
  last output: fly-centre+base-s41: learn 12.6 score 2.8 CPU seconds
- run phases-b-to-c2-2026-12-24: status waiting (started 2026-12-24 11:13:08)
- Free memory: 2.5 GB
- Battery: 59%
- Last research commit: 24a5ae9 docs(c1): score check can express both ideas; lead over fixed sum partly reachable

Verdicts and results: [current status](current-status.md).
