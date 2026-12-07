# Sparse consolidating memory

## Result

**2026-12-06 06:40: the old rule's scores below pass but fail test 3; the three-factor rule passes test 3 but fails the smell end bar and the chess test.** This page is the checkpoint the researcher reads on GitHub while away. It changes after each result.

**Test 3 failure, found by the outside review.** Every update in the tested code multiplied the change by the output cell's slope, `1 − h²`. That slope depends on every other connection onto the same output cell, and it makes the rule an exact gradient step. The plan's test 3 forbids both. A new version (`bound84`) uses the plan's three-factor rule instead: a connection changes by step × dopamine × Kenyon cell activity, nothing else. A code test now checks this: moving every other connection leaves a connection's change the same under the new rule, and changes it under the old one. The results below used the old rule.

**New rule, 2026-12-06 03:45: fails the end bar.** On tuning seeds 1 and 4, every idea scored at least 0.954 right after its rest, and test 1 and the delay held (largest drops 0.013 and 0.022). At the end, 3 of 50 ideas fell below 0.90 on each seed (lowest 0.818 and 0.849). Every idea lost about 0.05, whatever its age, so the problem is crowding of shared Kenyon cells, not slow fading. Two fixes that keep the three-factor rule are running on the tuning seeds: twice the rest replay, and half the rest step. On chess tuning boards the new rule passed (weakest lesson 0.75 and 0.65, bar 0.60).

**Chess test, new rule, 2026-12-06 06:40: fails on all three fresh seeds.** Over 20 lessons the lowest lesson right after its rest was 0.45, 0.50 and 0.50 (bar 0.60), and test 2 drops reached 0.30, 0.35 and 0.40 (bar 0.15). The full memory beat the single store (end mean 0.57 to 0.61 against 0.14 to 0.19) and learning off (0.01 to 0.04), so it learns chess but does not keep 20 lessons. My error: the chess settings were tuned on 7 lessons, not the 20 tested. Likely cause of both failures: the new rule has no limit on a weight, so replay keeps pushing saturated output cells and overwrites shared Kenyon cells. Tried next: a soft weight limit that depends only on the weight itself, which test 3 allows.

**2026-12-06 11:30: that diagnosis was wrong.** Weights do grow without limit (largest smell weight 0.08 at lesson 1, 8.8 at lesson 41), but limiting them makes forgetting worse: with limit 0.5, 10 and 8 ideas ended below 0.90; with 0.2, 16 and 14 (no limit: 3 and 3). Halving the rest step changed nothing, and twice the replay made it worse (8 and 5). Three fixes in a row failed, so I stopped turning settings. Two checks are running: the same run with 25 ideas (if it passes, the limit is how many ideas the rule can hold), and an outside review of the diagnosis.

**2026-12-06 13:30: two fixes from a second outside review fail; the slope is the working part.** In the same code on tuning seeds 1 and 4, end lowest idea (bar 0.90) and ideas below 0.90: three-factor rule 0.818 / 0.849, 3 / 3; per-compartment dopamine (`o·v[m] − h[m]`) 0.683 / 0.632, 20 / 19; ranking replay 0.874 / 0.832, 5 / 8; the old slope rule 0.964 / 0.960, 0 / 0. The slope shrinks change where an output cell is near its limit. Whether a dopamine cell may do this from its own compartment's output (fly MBON-to-DAN feedback) is the researcher's decision under test 3. Runs started 13:35 test two slope-free gates: half dopamine when |output| > 0.9 (also 0.2 instead of half), and dopamine × (1 − |output|).

**2026-12-07 08:45: why both gate tests failed (diagnostics after the verdict; the verdicts stand).** Smells: new shuffled outcomes on seeds 41 to 45 end at 0.462 to 0.538, and seed 45 drops from 0.561 to 0.521 and 0.514. Over 12 shuffle runs the mean is 0.511 (chance 0.5, standard error about 0.008). The failing gaps come from plasticity off keeping a seed-specific offset below 0.5 (0.443 and 0.464 on the failing seeds) plus one high draw, not from wrong feedback teaching the store. Chess: lesson 1 loses its stored answer on the same boards on every seed tried (pxRVYzrz:16, 3hHnsBJZ:29 and EcEvEKqC:20 on seeds 34 and 35). The first two each have a safe move whose input code is identical, in all 256 active cells, to an unsafe move taught in a later lesson. A store that reads only the code must give both the same score, so this is a limit of the input code, not of the memory rule. Removing the start weights did not change the drop (0.150 and 0.200). Limit: post hoc, on boards already scored.

**2026-12-07 04:45: smell test with the gate fails test 4 on two seeds.** Fresh seeds 41 to 45, limits unchanged. Learning lowest 0.987; test 1 max drop 0.002; test 2 max 0.018, mean 0.012 (single store loses 0.491, so the test counts); swapped feedback 0.012 to 0.018 against plasticity off 0.443 to 0.507. Shuffled feedback ends 0.075 above plasticity off on seed 41 and 0.118 on seed 45; the limit is 0.05. No path from the true answer into the shuffled arm was found in the code; the standard error of that difference is about 0.03 per seed. A single store with the same replay passes every test the full model passes (lowest 0.984, test 2 max 0.022), so the second store adds nothing measurable and replay of the store's own earlier answers does the work.

**2026-12-07 04:15: chess test with the gate fails test 1 on one lesson.** Fresh seeds 34 to 36, mean of seeds, limits unchanged: learning passes (lowest 0.733, at least 0.683 above off), test 2 passes (max drop 0.117, mean 0.057), swapped and shuffled feedback pass. Test 1 fails: lesson 1 drops 0.150 after lesson 10 (limit 0.10); every other lesson drops 0.05 or less. The single store forgets most of what it learns (end mean 0.12 to 0.14). Limit: these 401 boards were already scored once with the ungated rule.

**2026-12-06 18:40: chess tuning with the gate; fresh tests running.** On tuning boards (20 lessons × 7 boards, seeds 0 / 2), the gate raised the right-after mean from 0.802 / 0.807 to 0.921 / 0.843 and removed forgetting (test 2 max 0.000), but seed 2 lesson 10 learned only 2 of 7 boards (0.286). Running now with no setting changed: smells on fresh seeds 41 to 45 (all six arms) and chess on fresh seeds 34 to 36 (five arms). The chess test reuses the 401 test boards already scored once with the ungated rule, so it is a second look at those boards.

**2026-12-06 16:15: slope-free gates pass smell tuning.** End lowest idea on seeds 1 / 4 (bar 0.90), none below 0.90 in any run: half dopamine when |output| > 0.9, 0.958 / 0.949; 0.2 instead of half, 0.955 / 0.953; dopamine × (1 − |output|), 0.958 / 0.953 (slope rule 0.964 / 0.960). Test 2 largest drop 0.027 to 0.050. Saturation feedback is the working part; the exact slope is not needed. The 1 − |output| gate is carried forward (no free settings); chess tuning with it started 16:20. Fresh test seeds wait for the researcher's test 3 decision.

**What was tested.** The memory learns 50 made-up "ideas", one lesson at a time. In each idea, a good board shows a fixed group of 6 input cells and a bad board shows another group of 6. The fly must pick the good board on boards it has never seen. Only the real FlyWire connections from Kenyon cells to output cells learn, with a local rule. During rest after each lesson, the memory replays old boards without being given the answers. A fast store holds the new lesson until the rest copies it into the slow store.

**The bar.** Every one of the 50 ideas must score at least 0.90 on new boards at the end. Test 1 and test 2 limit how much is forgotten. Test 2 counts only if a single-store memory forgets at least 0.20 over the same delay. Every limit must hold on every test seed on its own. The rules for the final test were written down before any test seed ran.

**Tuning seeds 1 and 4 pass the whole sequence, including the delay.**

| Seed | Lowest of 50 ideas at the end (bar 0.90) | Test 2 largest drop (bar 0.15) | Single store, test 2 average drop (must be at least 0.20) |
| --- | --- | --- | --- |
| 4 | 0.950 | 0.027 | 0.53 |
| 1 | 0.958 | 0.021 | 0.47 |

**Fresh test seeds 21 and 22, old rule:** test 1 largest drop 0.002 and 0.003; delay largest drop 0.003 and 0.004. Every idea scored at least 0.998 right after its rest. At the end, the lowest idea scored 0.958 and 0.965, and the largest test 2 drop was 0.020 and 0.034. Seeds 23 to 25 and the comparison runs are still running with the old rule.

**Limits, stated first:**
1. Ideas are drawn only from the 223 of 285 input cells that make at least 200 synapses onto Kenyon cells. With all 285 cells, one tuning seed fails (lowest idea 0.870). Cells with few Kenyon cell synapses barely reach the memory.
2. The ideas are made up, not chess. Chess (Stage B) with the new rule fails on test seeds 31 to 33. The chess cell scaling is fitted on tuning boards only. There are about 160 tuning boards, so chess cannot be tuned at the 20-lesson load of the test.
4. Rest replays stored boards with labels the memory chose for itself right after each idea's rest. Those labels sit outside the synapses (about 246 MB per run). The researcher approved answer-free replay as a declared mechanism; the stored labels are part of that declaration.
5. The single-store comparison also has no replay, so it shows the full method beats a store without rest. It does not yet show that the second store itself is needed.
3. Each idea gets 4,800 teaching boards, and each rest replays 10,000 boards per lesson learned so far.

**Next, in order:** the researcher decides whether (1) the shuffle limit should compare with 0.5 or with an off arm that also overwrites its start weights, and (2) a fresh chess test may use new certified boards with identical-code opposite-outcome moves listed in advance; then fresh validation of the gate; then all 285 input cells and how many ideas fit.

The [plan](../../../documentation/design/neural-learning/sparse-consolidating-memory.md) fixed the original test numbers on 2026-11-27. Probe tables stay on the laptop in `runs/sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/capacity-results-2026-11-29.md`.

[Experiment reports](../README.md)
