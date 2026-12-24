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

2026-12-24 12:00, written by the even-hour script.

- Experiment processes running: 10 (guard.py, fairshare.py, run.py, run_engineered_extra.py, run.py, run.py, run.py, run.py, run.py, run.py)

Latest output lines:
- reader-ceiling-2026-12-24/cache-shuffled-3-v2.out: shard 0: rows 3000 elapsed 345s
- phase-bc-sets-2026-12-24/test-b.out: (empty)
- reader-ceiling-2026-12-24/cache-shuffled-2-v2.out: merged 3167 rows
- reader-ceiling-2026-12-24/cache-shuffled-1-v2.out: merged 3167 rows
- phase-bc-sets-2026-12-24/test-c2-pin.out: {"set":"c-pin","games":342,"movesTried":43461,"pairs":20,"kinds":{"c-pin":20},"balance":{"ownCount":-2,"opponentCount":-2,"ownMaterial":7.999999999999993,"oppon
- reader-ceiling-2026-12-24/cache-eyes-straight-v2.out: merged 3167 rows
- Free memory: 4.0 GB
- Battery: 59%

Recent research commits:
- 164c350 2026-12-24 12:00 fix(data): Phase B pairs no longer count check as safety, and king-only pairs can be built
- 8f0a2af 2026-12-24 11:49 chore: merge heartbeat status
- 398f37d 2026-12-24 11:48 fix(reasoning): batch arms wait for free RAM, so parallel runs keep 3 GB spare
- 8894da9 2026-12-24 11:46 chore(heartbeat): status 2026-12-24 11:46
- 717a540 2026-12-24 11:45 docs(reasoning): rules for repeating every Phase A memory fix on the Eyes v2 input

## Last heartbeat

2026-12-24 13:47, written by the heartbeat script.

- Experiment processes running: 7
- run phase-bc-sets-2026-12-24: status done (started 2026-12-24 13:31:43)
  last output: idea-3 good 395, bad 1128, boards 760, boards with both 198
- run phase-a-fixes-v3-2026-12-24: status waiting (started 2026-12-24 11:48:01)
- run phase-checks-2026-12-24: status waiting (started 2026-12-24 11:28:21)
- run phase-a-fixes-v2-2026-12-24: status done (started 2026-12-24 10:49:45)
  last output: 2026-12-24 11:22:19 engineered exit 0
- run phases-b-to-c2-2026-12-24: status waiting (started 2026-12-24 11:13:08)
- run reader-ceiling-2026-12-24: status running (started 2026-12-24 09:31:25)
  last output: (empty)
- Free memory: 1.3 GB
- Battery: 59%
- Last research commit: 31e0bfd fix(data): pin practice pairs may move a piece; audit every Phase B to C2 set

Verdicts and results: [current status](current-status.md).
