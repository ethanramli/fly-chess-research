# Engineered memory tests

## Result

Version 8 passed all five memory checks in each starting seed and all 10/10 independent audit checks. The full store scored 349.3 in each seed, 115.6 points above the version without memory, and lost 0/627 recalls. It looked up learned outcomes in a separate store using a key built from Kenyon-cell activity. These are engineered memory results for Volume 2, chapters 3 (To Learn) and 5 (Evidence for Learning). The earlier comparisons below show which versions failed and what changed.

## Versions

| Version | Date | What changed | Result |
| --- | --- | --- | --- |
| 1 | 2026-11-03 | Tested the gamma4 reversal memory on an arbitrary knight-versus-bishop association, with informative, no-feedback, shuffled-feedback and learning-off controls. | Does not pass: every arm scored 4/4 after practice, 4/4 after the delay and 3/4 after reversal; gains changed 2,094 times in every learning-on arm and 0 times with learning off. |
| 2 | 2026-11-03 | Stored Kenyon-cell patterns and verified outcomes from 96 practice twin pairs, then used nearest-neighbour retrieval on 38 new pairs. | Does not pass: graph scored 22/22/20 of 38; raw eyes 23/23/25; random features 26/26/29. The graph passed the seen-board check at 90/91/92 of 96 but not the 25/38 new-board bar or the four-point comparison margins. |
| 3 | 2026-11-04 | Used real positions, every legal move, one unchanged memory per score and feedback only for the chosen move. | Does not pass: graph scored 1/2/8 of 184 safe captures, versus raw 24/18/11 and random 15/22/16. Ties and unequal safe-capture exposure made the comparison unclean; the first launch also exhausted the JavaScript heap after 47 seconds. |
| 4 | 2026-11-05 | Gave every arm the same 1,551 verified experiences and compared raw, random, sparse graph, centred graph and graph keys. | Does not pass: graph scored 9.1/9.3/9.7 of 184, versus no memory 7.2 and raw 37.2/28.1/31.2. Raw and random keys learned; Kenyon-cell keys gained only 2 to 6. The independent audit passed all 8 checks. |
| 5 | 2026-11-05 | Selected a position-centred Kenyon-cell key from practice games, then tested 150 fresh positions with full, half, quarter, shuffled and no-memory stores. | Does not pass: full beat no memory by 13.8/11.3/16.1 and shuffled outcomes by 14.0/8.6/19.4, but the full-minus-quarter lower bounds were -4.9/-7.5/-1.3 and seed 6102's shuffled lower bound was -0.7. Retention was 0/749 lost in every seed. |
| 6 | 2026-11-06 | Ran a frozen replication on 573 positions from 300 never-used games, with the same key, memory and gate as v5. | Passes its frozen gate in all three seeds and later passes the independent audit's 8/8 checks: full scored 130.9/145.1/134.5, beat quarter by 47.9/43.0/52.3 with lower bounds 28.4/22.7/33.5, and lost 0/749 memories. It remained below the post-hoc random-capture score of 250.1. |
| 7 | 2026-11-06 | Restricted choice to known-certificate captures, removing v6's capture-versus-quiet shortcut. | Does not pass: seeds 6102 and 6103 passed, but seed 6101 failed all three comparisons. Full scored 258.1/286.9/273.6 versus random capture 240.9, shuffled 232.4/210.3/221.1 and quarter 253.2/254.4/249.4. Retention was 0/749 lost; the audit passed 9/9 checks. |
| 8 | 2026-11-07 | Stored every known-certificate capture from 750 practice positions: 2,509 experiences, 991 safe. The key, v5 calibration, nearest-episode memory and v7 worker stayed unchanged. | Passes all five written memory-goal conditions in all seeds and the independent audit's 10/10 checks. Full scored 349.3 in every seed, beat no memory by 115.6 and shuffled outcomes by 106.9 to 141.1, beat quarter by 30.7 to 31.7, and lost 0/627 recalls. |

## What was tested

Version 1 used `ReversalMemory` with eta = 0.5 on Kenyon-cell to MBON05 connections, driven by PAM08 cells. The researcher approved it in these words: "you can run the memory test, you can train the fly a little just to see if memory works". The fly chose between knight and bishop boards for four items. The knight was rewarded in practice blocks B0-B3, then item 0 reversed after a 16-board delay. The pass rule required acquisition, retention and reversal in all three seeds, with every control failing. The fly already preferred the knight, so acquisition was untestable. Visual input also activated PAM08, so no-feedback was not a true no-update control. These results do not prove that board input caused the equal changes; that remains an interpretation.

Versions 2 through 8 used a disclosed engineered nearest-episode store. The researcher approved v2 in the words "run teh memory test". It records input or neural activity patterns with verified outcomes and answers by similarity; the brain connections do not change. The original v2 comparison used Euclidean distance, three neighbours, per-feature RMS scaling, latest evidence for an identical pattern, raw eyes, random features, mismatched outcomes and no memory. Two of 40 new pairs were exact eye-input repeats and were removed, leaving 38; all 272 certificates were rechecked with 0 hash mismatches, 0 unknown and 0 label mismatches. The pathway trace found the twin difference fell from ratio 0.116 at 5,543 photoreceptors to 0.0024 at 5,177 Kenyon cells and 0.0021 at 96 MBONs. With perfect labels, no stage exceeded about 28/38; the brightness rule alone scored 23/38 and 64/96. Every stage was active, and top-5% or top-10% Kenyon-cell masks did not fix retrieval.

Version 3 used 21,054 brain passes, 7,927 seconds wall time, 7,640 CPU seconds and 1,058 MiB peak RSS. The researcher approved it in the words "continue on testing out the fly. use a little more CPU, finish it in 1.5 hours". It scored each move from unchanged memory, but about 94% of practice outcomes were -1, so ties dominated. The graph arm found 12/14/13 safe practice experiences, versus raw 32/35/34. The no-memory score was zero by construction and cannot support a comparison claim. The rerun stored eye inputs in `Int32Array` and `Float64Array`; the first launch remains preserved as an interrupted heap-failure attempt.

Version 4 used 21,055 brain passes, 2 hours 1 minute wall time, 7,223 CPU seconds and 1,142 MiB peak RSS. Each arm received the same 1,551 verified experiences per seed. Graph-sparse scored 12.5/11.4/13.6, graph-centred 13.0/10.5/10.5, graph-mismatched 7.1/8.7/4.7, graph-sparse-mismatched 12.5/7.2/4.8 and no memory 7.2 in every seed. After blank subtraction, 4,248 of 5,177 Kenyon cells were never top 5% on any calibration board. The audit rebuilt 21,053 certificates, all 8 arms and all 3 seeds exactly; 15 king captures were scope-unknown.

Version 5 selected K3, the graph position-centred key: its development margin was +79.1, versus +15.2 for K1 and +17.8 for K2. It ran 16,326 new brain passes with 3,000 slots and found 137/129/122 verified safe-capture experiences. The full-store mean was 20.47/150 versus 6.8/150 for no memory, about 3.01 times better, but this was not a threefold increase in chess strength. The 150 test positions came from held-out games reused by v3 and v4, so they were not an untouched final test. The full audit was interrupted and v5 remains unaudited.

Version 6 used the same K3 key and gate on 573 positions from 300 never-used games. The run used the v5 memory and key, with 3,000 experiences and the scores above. The first three launches were interrupted or hit the copied 5-hour guard: r4 copied 21 completed jobs byte-for-byte after rebuilding and hashing the partition, certificates and cache, then ran 3 missing jobs. The independent audit rebuilt all 24 jobs exactly. The random-capture comparison is descriptive, not a gate condition. During the baseline check, the researcher asked: "are we giving clues?" The check found no direct route from answer to choice; test certificates were read only after the choice was fixed.

Version 7 used 567 positions from 300 never-used games, with 3.54 known-certificate capture candidates per position. Launch 1 stopped at Windows shutdown with 12/24 jobs; r2 rebuilt the partition and cache, copied 12 outputs and ran 12 jobs. Its 2.3-hour elapsed time is recovery time, not the whole experiment runtime. The audit rebuilt all 24 jobs exactly. Only externally filtered known captures were candidates; quiet moves and unknown captures were excluded.

Version 8 used 560 positions from 300 never-used games, after 5 board exclusions, with 3.56 known-certificate capture candidates per position. It made 20,743 brain passes, used 2,509 writes, 2 replacements with identical values and 0 evictions, and had 245 MiB peak RSS. The full store, half store, quarter store and shuffled store had 2,509, 1,254, 627 and 2,509 slots. Full scores were identical across seeds because every full store held the same experiences; seeds varied order, prefixes and shuffles. The all-legal score was 30.6/560 for full versus 21.9/560 for random. Raw input scored 383, random features 363 and the fly key 349 with the same store. The piece-value rule scored 294.7. Certificates were rechecked before ledger construction; the full audit replayed 46,723 certificates and rebuilt every ledger and job.

The v8 result is exploratory and outcome-informed because its design followed v7. The fixture filters choices to captures with known safety, and feedback is written into the store rather than delivered through the fly's teaching pathway. The store never filled, retention was exact-key recall, and no connection changed. Thus v8 is a lookup-only baseline and ceiling, not evidence that the fly's representation adds value, that overwriting is solved, or that the system reasons.

## Detailed results

The source reports' tables are retained here so every reported number remains available.

### Version 1

| Arm (every seed) | After each practice block | After the delay | After the reversal | Gains changed |
|---|---|---|---|---|
| Informative | 4/4 | 4/4 | 3/4 (item 0 not reversed) | 2,094 |
| No feedback | 4/4 | 4/4 | 3/4 | 2,094 |
| Shuffled | 4/4 | 4/4 | 3/4 | 2,094 |
| Learning off | 4/4 | 4/4 | 3/4 | 0 |

### Version 2

Chance gives 48/96 on practice pairs and 19/38 on new pairs. The run made 273 passes, took 193.6 seconds elapsed and 96.9 CPU seconds, and used 330.5 MiB at peak.

| Arm | Seen pairs (of 96), seeds 5101/5102/5103 | New-board pairs (of 38) |
|---|---|---|
| graph (Kenyon cells) | 90 / 91 / 92 | 22 / 22 / 20 |
| raw eyes | 88 / 92 / 92 | 23 / 23 / 25 |
| random features | 93 / 92 / 92 | 26 / 26 / 29 |
| mismatched outcomes | 32 / 28 / 32 | 9 / 12 / 18 |
| no memory | 0 / 0 / 0 | 0 / 0 / 0 |

| Rule | Result | Met? |
|---|---|---|
| Store check: graph seen >= 77/96 | 90, 91, 92 | yes |
| New boards: graph >= 25/38 | 22, 22, 20 | no |
| Beat raw by >= 4, lower bound > 0 | margins -1, -1, -5 | no |
| Beat random by >= 4, lower bound > 0 | margins -4, -4, -9 | no |
| Beat mismatched | margins 13, 10, 2 (lower bounds 6, 3, -6) | seeds 1-2 only |
| Beat none | margins 22, 22, 20 | yes |

The pathway trace ratios and retrieval scores were:

| Stage | Neurons | Ratio | Oracle new /38 (none, rms, z-score) | Leave-one-out /96 (none, rms, z-score) |
|---|---:|---:|---|---|
| photoreceptors | 5,543 | 0.116 | 24, 27, 27 | 68, 61, 72 |
| optic lobe | 77,202 | 0.105 | 22, 23, 23 | 62, 59, 67 |
| visual projection | 8,046 | 0.033 | 22, 26, 24 | 63, 66, 64 |
| visual centrifugal | 519 | 0.019 | 23, 21, 25 | 64, 62, 61 |
| central brain | 27,026 | 0.023 | 25, 28, 26 | 64, 64, 66 |
| Kenyon cells | 5,177 | 0.0024 | 22, 23, 18 | 68, 60, 65 |
| MBONs | 96 | 0.0021 | 18, 19, 23 | 63, 61, 56 |

### Version 3

The graph arm chose the safe capture on 1/184, 2/184 and 8/184 test positions for seeds 6101, 6102 and 6103, respectively. Each seed missed the 96-position cutoff.

| Arm | 6101 | 6102 | 6103 | Ties at the top, per seed |
|---|---:|---:|---:|---|
| graph (Kenyon cells) | 1 | 2 | 8 | 111, 126, 106 |
| raw (eye input) | 24 | 18 | 11 | 56, 81, 97 |
| random features | 15 | 22 | 16 | 118, 99, 90 |
| mismatched | 2 | 1 | 4 | 126, 122, 124 |
| none | 0 | 0 | 0 | 184, 184, 184 |

Safe-capture experiences during practice, of 388, were graph 12/14/13, none 11/14/12, mismatched 13/18/15, raw 32/35/34 and random 15/34/33. The pass bar was 96 in every seed; chance was 3.9% for a random move and 42.0% for a random capture, about 7 and 77 positions.

### Version 4

| Arm | 6101 | 6102 | 6103 |
|---|---:|---:|---:|
| raw eye input | 37.2 (3) | 28.1 (2) | 31.2 (6) |
| random features | 36.4 (34) | 30.4 (39) | 30.3 (55) |
| graph-sparse (KC) | 12.5 (36) | 11.4 (34) | 13.6 (39) |
| graph-centred (KC, diagnostic) | 13.0 (45) | 10.5 (60) | 10.5 (60) |
| graph (KC) | 9.1 (48) | 9.3 (58) | 9.7 (64) |
| graph-mismatched | 7.1 | 8.7 | 4.7 |
| graph-sparse-mismatched | 12.5 | 7.2 | 4.8 |
| none | 7.2 | 7.2 | 7.2 |

The graph-versus-none margins were +1.9, +2.1 and +2.6, all with lower bounds below 0. Graph-sparse-versus-none margins were +5.3, +4.3 and +6.5; versus its shuffled control they were 0.0, +4.2 and +8.8. Both candidates missed the 96 bar and 9-position margins. Raw and random bounds against the graph ranged from -27 to -41.

### Version 5

Development margins were K1 graph +15.2, K2 graph-sparse +17.8 and K3 graph-pc +79.1. K3 scored 55.7 / 51.1 against shuffled 9.8 / 17.8.

| Arm | 6101 | 6102 | 6103 |
|---|---:|---:|---:|
| full (3,000 experiences) | 20.6 | 18.0 | 22.8 |
| half | 23.9 | 11.5 | 22.7 |
| quarter | 16.9 | 15.3 | 15.0 |
| shuffled outcomes | 6.5 | 9.5 | 3.4 |
| none | 6.8 | 6.8 | 6.8 |
| raw-pc (secondary) | 30.4 | 23.5 | 28.7 |
| random-pc (secondary) | 21.8 | 17.6 | 15.0 |

The full-minus-none margins and lower bounds were +13.8 (6.3), +11.3 (3.7) and +16.1 (7.0). Full-minus-shuffled was +14.0 (4.9), +8.6 (-0.7) and +19.4 (9.2). Full-minus-quarter was +3.7 (-4.9), +2.7 (-7.5) and +7.8 (-1.3). Retention lost / recalled was 0 / 749 in every seed.

### Version 6

| Arm | 6101 | 6102 | 6103 |
|---|---:|---:|---:|
| full (3,000 experiences) | 130.9 | 145.1 | 134.5 |
| half | 98.2 | 121.6 | 101.0 |
| quarter | 83.0 | 102.1 | 82.2 |
| eighth | 86.9 | 82.0 | 64.5 |
| shuffled outcomes | 19.2 | 39.1 | 12.0 |
| none | 23.4 | 23.4 | 23.4 |
| raw-pc (secondary) | 189.9 | 189.1 | 187.7 |
| random-pc (secondary) | 114.3 | 107.7 | 119.3 |

The full-minus-none margins and lower bounds were +107.5 (88.4), +121.7 (102.6) and +111.2 (92.1). Full-minus-shuffled was +111.7 (91.6), +106.0 (83.9) and +122.6 (103.4). Full-minus-quarter was +47.9 (28.4), +43.0 (22.7) and +52.3 (33.5). Retention lost / recalled was 0 / 749 in every seed. The descriptive random legal move score was 23.4 and random capture score 250.1.

### Version 7

| Arm | 6101 | 6102 | 6103 |
|---|---:|---:|---:|
| full (3,000 slots) | 258.1 | 286.9 | 273.6 |
| half | 233.0 | 263.6 | 249.7 |
| quarter | 253.2 | 254.4 | 249.4 |
| eighth | 257.8 | 274.6 | 230.5 |
| shuffled | 232.4 | 210.3 | 221.1 |
| none | 240.9 | 240.9 | 240.9 |
| raw-pc (secondary) | 295.4 | 309.3 | 293.2 |
| random-pc (secondary) | 264.0 | 278.6 | 255.7 |

Full-minus-none margins and lower bounds were +17.2 (-1.3), +46.0 (27.9) and +32.7 (14.1). Full-minus-shuffled was +25.7 (5.5), +76.6 (54.0) and +52.5 (31.6). Full-minus-quarter was +4.9 (-14.2), +32.4 (14.0) and +24.2 (4.5). Retention lost / recalled was 0 / 749 in every seed. The piece-value rule scored 314.9.

### Version 8

The run took 2.16 hours.

| Arm | 6101 | 6102 | 6103 |
|---|---:|---:|---:|
| full (2,509 slots) | 349.3 | 349.3 | 349.3 |
| half (1,254) | 322.2 | 343.7 | 325.6 |
| quarter (627) | 317.7 | 318.3 | 318.7 |
| eighth (313) | 289.0 | 283.0 | 299.6 |
| shuffled | 223.0 | 208.2 | 242.4 |
| none | 233.8 | 233.8 | 233.8 |
| raw-pc (secondary) | 383.2 | 383.2 | 383.2 |
| random-pc (secondary) | 362.6 | 362.6 | 362.6 |

Full-minus-none margins and lower bounds were +115.6 (93.6) in every seed. Full-minus-shuffled was +126.3 (97.6), +141.1 (110.3) and +106.9 (78.5). Full-minus-quarter was +31.7 (6.4), +31.0 (4.7) and +30.7 (4.3). Retention lost / recalled was 0 / 627 in every seed. The piece-value rule scored 294.7; all-legal scores were 30.6 for full and 21.9 for random capture.

## What went wrong

- v1 rewarded the fly's built-in preference and let board input activate PAM08; the design was retained as a failed mechanism test.
- v2 used brightness and dense random-feature shortcuts; the shortcut was measured and the next design removed the comparison defects.
- v3 first exhausted the 256 MiB JavaScript heap; typed-array storage fixed the runner, but ties and unequal exposure remained.
- v4 added a zero-RMS mask after its first dry run and changed its auditor after launch; both versions and hashes remain disclosed, and the final audit passed.
- v5's first dry-run worker evaluated `expand` before `rawOf`; the code was fixed and two reruns were byte-identical apart from time and memory fields. Its audit was interrupted and not rerun.
- v6 and v7 copied a 5-hour wall guard from the smaller v5 test; v6-r4 resumed after 21 of 24 jobs and v7-r2 resumed after 12 of 24 jobs. Both rebuilt inputs and audits independently.
- v6-v8 initially lacked a capture-only baseline; v7 added it, and v8 stored every relevant capture experience. The capture-only fixture still limits the claim.
- The v8 detached chain initially omitted the full-run audit; the queue was stopped and rebuilt so v8's 10/10 audit ran before the later audits.

## Files

- [Earlier measurements](earlier-measurements.md) gives exact recorded values with links to the original context.

- [Engineered memory plan and versions](../../../documentation/design/neural-learning/engineered-memory-test.md) · [Earlier memory goal](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/design/research-goals/memory-goal-2026-11-04.md) · [Current requirements](../../../documentation/design/research-goals/memory-handoff-2026-11-07.md)
- Code: `.codebase/scripts/neural-learning/` runners, workers and auditors named by each plan
- Raw results: `runs/memory-test-2026-11-03/` and `runs/engineered-memory-test-2026-11-03/` through `runs/engineered-memory-test-2026-11-07/` on this laptop
- Superseded reports: [v1](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/reports/memory-test-2026-11-03/README.md), [v2](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/reports/engineered-memory-test-v2-2026-11-03/README.md), [v3](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/reports/engineered-memory-test-v3-2026-11-04/README.md), [v4](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/reports/engineered-memory-test-v4-2026-11-05/README.md), [v5](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/reports/engineered-memory-test-v5-2026-11-05/README.md), [v6](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/reports/engineered-memory-test-v6-2026-11-06/README.md), [v7](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/reports/engineered-memory-test-v7-2026-11-06/README.md), [v8](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/reports/engineered-memory-test-v8-2026-11-07/README.md)
