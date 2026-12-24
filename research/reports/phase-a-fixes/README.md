# Can a change to the code or the memory let the fly learn its taught boards?

Volume 3 (*Can a Fly Play Chess?*, reasoning), chapter 4. **Status 2026-12-24:** all 25 memory fixes of versions 2 and 3 are scored and none passed. The disclosed engineered memories are scored on all five seeds; neither reaches 0.70 on every seed on the landing view. On Eyes v2 they reach 0.70 but give no lead. Phase A step 2 is complete; [step 3](../reader-ceiling/README.md) found no lead from the Kenyon cells, and [step 4](../visual-routes/README.md) is running.

## Result

**No tested change to the memory lets the fly learn its taught boards.** The rule asked for a taught score of 0.70 on every seed. The best fix averaged 0.65 on the fly, and the same fix averaged 0.96 on both control wirings. The 25 settings covered shared activity, evening out, sparse and dense stores together, lesson size and learning rate. The engineered memories reach about 0.70 on average but miss 0.70 on at least one seed, and trail both control wirings on new boards. On the Eyes v2 input the biological fixes also stay below 0.70; the view is ruled out as the reason they failed.

These are the five fixes with the highest taught score on the fly, over memory seeds 37 to 41, with the baseline for comparison (seeds 37 to 39). A lead is the fly's twin score minus the control's.

| Fix | Fly taught score (lowest seed) | Eyes-straight taught score | Shuffled taught score | Fly twin score | Lead over eyes-straight | Lead over shuffled |
| --- | --- | --- | --- | --- | --- | --- |
| Even out at 0.01 | 0.65 (0.58) | 0.96 | 0.96 | 0.544 | +0.049 | +0.013 |
| Centre each board, even out at 0.01 | 0.64 (0.63) | 0.97 | 0.98 | 0.567 | -0.056 | -0.085 |
| Centre each board, even out at 0.1 | 0.62 (0.56) | 0.97 | 0.98 | 0.600 | -0.020 | -0.083 |
| Even out at 1 | 0.61 (0.60) | 0.97 | 0.96 | 0.518 | +0.009 | -0.094 |
| Even out at 0.1 | 0.60 (0.57) | 0.96 | 0.96 | 0.540 | +0.054 | -0.043 |
| None | 0.24 (0.22) | 0.88 | 0.90 | 0.510 | +0.006 | -0.022 |

- **Drop:** 18 of the 25 settings averaged below 0.50 on the fly. The nearest was sparse and dense together, at 0.498.
- **Never reached 0.70:** seven settings fell between 0.50 and 0.70. Seeds 40 and 41 were added as the rules require, and none reached 0.70 on any seed.
- **Impossible boards:** 105 of the 428 twin pairs hold more pieces than a real game allows ([checker audit](../checker-audit/README.md)). Without them, only evening out at 0.01 leads both controls on average, by 0.066 over eyes-straight and 0.035 over shuffled. The verdicts do not change, because they rest on the taught score.

The [score table](version-2-scores.csv) lists every setting on every wiring.

### The engineered memory, five seeds

**It keeps more lessons on the fly than any memory fix, but it never reaches 0.70 on every seed and does not carry them to new boards.** Over seeds 37 to 41, the fly's taught score averaged 0.70 for the nearest-match memory (lowest seed 0.67) and 0.71 when each board was centred (lowest seed 0.68). One seed scored 0.69, so the rules first called it inconclusive and added seeds 40 and 41; the five-seed verdict is "Never reaches 0.70" for both memories. This memory is engineered, not biological.

The twin columns pool all five seeds (2,140 answers for each row). A tie means the memory gives both twins the same score, and ties count wrong.

| Memory input | Taught score | Twins right | Twins wrong | Twins tied | Right among untied |
| --- | --- | --- | --- | --- | --- |
| Fly Kenyon cells | 0.70 | 328 | 376 | 1,436 | 0.47 |
| Fly Kenyon cells, each board centred | 0.71 | 323 | 429 | 1,388 | 0.43 |
| Eyes-straight Kenyon cells | 0.76 | 625 | 487 | 1,028 | 0.56 |
| Shuffled Kenyon cells | 0.78 | 616 | 526 | 998 | 0.54 |
| Raw eye input (three seeds) | 0.81 | 354 | 315 | 615 | 0.53 |

The earlier three-seed table (seeds 37, 38 and 39, 1,284 answers for each row) was the same picture.

| Memory input | Taught score | Twins right | Twins wrong | Twins tied | Right among untied |
| --- | --- | --- | --- | --- | --- |
| Fly Kenyon cells | 0.70 | 191 | 223 | 870 | 0.46 |
| Fly Kenyon cells, each board centred | 0.71 | 197 | 254 | 833 | 0.44 |
| Eyes-straight Kenyon cells | 0.75 | 380 | 287 | 617 | 0.57 |
| Shuffled Kenyon cells | 0.78 | 373 | 312 | 599 | 0.54 |
| Raw eye input | 0.81 | 354 | 315 | 615 | 0.53 |

- **The fly is behind both controls** by 0.14 to 0.17 on the three-seed twin score, and by 0.13 to 0.17 over five seeds, and also when tied pairs are left out.
- **Exact lookup** scored 0.96 on the fly's taught boards and tied on every twin. Storing the lessons is possible. Using them on a new board is what fails.
- **Score files.** `pair_accuracy` inside the raw score files counts only exact ties, so it reads higher (0.34 on the fly). This table uses the written tie rule.

### Version 3: Eyes v2

**The view does not repair the biological fixes.** All 25 biological settings and the engineered memories were scored on seeds 37 to 41 with the Eyes v2 input. No biological fix reached Keep or Learns but no lead. The best biological fix, centring each board with evening out at 0.01, averaged 0.673 on the fly's taught boards (lowest seed 0.628); the same fix reached 0.901 on eyes-straight and 0.9205 on shuffled, and the fly's twin score trailed both. Every other biological fix averaged below 0.65.

| Fix | Fly taught (lowest) | Eyes-straight taught | Shuffled taught | Fly twin | Lead over eyes-straight | Lead over shuffled |
| --- | --- | --- | --- | --- | --- | --- |
| Centre, even out at 0.01 | 0.673 (0.628) | 0.901 | 0.921 | 0.487 | -0.105 | -0.146 |
| Centre, even out at 0.1 | 0.643 (0.555) | 0.926 | 0.932 | 0.462 | -0.126 | -0.163 |
| Centre, even out at 1 | 0.570 (0.482) | 0.926 | 0.932 | 0.507 | -0.065 | -0.079 |
| Even out at 0.01 | 0.542 (0.533) | 0.609 | 0.761 | 0.474 | -0.001 | -0.106 |
| Centre, sparse and dense | 0.492 (0.460) | 0.705 | 0.700 | 0.497 | +0.013 | -0.035 |

The disclosed engineered memories are labelled, not biological. The nearest-match memory reached 0.8085 on the fly's taught boards (lowest 0.788), eyes-straight 0.844 and shuffled 0.813; its twin score was 0.349 against 0.511 and 0.502, so it learns but has no lead. Exact lookup reached 0.966 but tied every twin. The raw-eye version reached 0.8185 on the fly and 0.482 on twins. The run summary calls settings between 0.50 and 0.70 "inconclusive"; under the written version 3 rules they are Misses 0.70, because every arm ran and passed its scorer check. [Every setting](version-3-scores.csv).

### Science Review of the result

- **Supported sentence.** On these 400 taught boards, 25 changes to the code and the store did not bring the fly's dense memory to 0.70, and each change left the control wirings at 0.80 or above. The same holds on the Eyes v2 input, where the best biological fix averages 0.673.
- **Strongest rival.** The settings might be too coarse, and a finer one could cross 0.70. Evening out was tried at three strengths and gave 0.60 to 0.65, so a small change in strength is unlikely to add the missing 0.05 on every seed. Even if it did, no setting here comes near the 0.10 lead Phase A needs.
- **What this does not show.** It does not show that the fly's Kenyon cells lack the answer. The [reader ceiling](../reader-ceiling/README.md) tests that.

### Version 1

Version 1 finished 10 runs on seed 37 before it moved to a faster program. Removing the top 1, 2 or 8 shared directions did not repair learning on the fly.

| Fix | Fly taught score | Eyes-straight taught score | Shuffled taught score | Fly twin score | Eyes-straight twin score | Shuffled twin score |
| --- | --- | --- | --- | --- | --- | --- |
| None | 0.270 | 0.870 | 0.890 | 0.556 | 0.506 | 0.521 |
| Remove 1 direction | 0.210 | 0.868 | 0.880 | 0.401 | 0.434 | 0.530 |
| Remove 2 directions | 0.300 | 0.882 | 0.893 | 0.347 | 0.418 | 0.532 |
| Remove 8 directions | 0.360 | not run | not run | 0.416 | not run | not run |

## Versions

| Version | Date | Change |
| --- | --- | --- |
| 1 | 2026-12-22 | Rules written before any run. |
| 2 | 2026-12-24 | Rules written after 10 version 1 runs and before any version 2 run. Adds board centring and learning-rate arms, three memory seeds for every arm, and a noise check. Uses the fast engine for every arm. |
| 3 | 2026-12-24 | Rules written before any version 3 run. Repeats every version 2 fix on the Eyes v2 input, with five memory seeds for every arm. |

## Why this test

The [lesson swap](../lesson-swap/README.md) found where the fly's dense memory fails. Feeding it the control wirings' choices did not help, and feeding the control memories the fly's choices did not hurt them. So the choices are not the cause. A reader fitted exactly to the fly's teaching events picks the safe capture on 0.32 of the taught boards. The same reader on the eyes-straight wiring picks it on 0.90. On one board, the fly's Kenyon activity for different moves varies along about two directions, so most moves look the same.

This test tries the fixes the goal lists for Phase A step 2. Each fix changes how moves are coded or stored and leaves the fly's wiring alone. Each fix also runs on both control wirings, because a fix that helps every wiring equally gives the fly no lead.

## What runs

The code is `.codebase/scripts/reasoning/stage_b88_fixes.py`. With its new settings off, it is the dense memory `stage_b87_dense.py`. All runs use seed 37, the landing view, learning rate 0.3 and the pilot settings. They skip rest (`SINGLE=1`), which takes about 5 minutes a run instead of 1 to 3 hours. Teaching is where the fly fails, and rest does not change the end-of-teaching score.

1. **Same-code check.** Run stage B88 with every new setting off. Its saved store and records must equal the earlier stage B87 run `runs/dense-memory-2026-12-20/arms/tune-eta0.3-single1` exactly. If they differ, stop and fix the code before any screen.
2. **Remove shared activity** (`PROJ` = 1, 2, 8, 32). Remove the top 1, 2, 8 or 32 directions of Kenyon activity, fitted on up to 20,000 moves from the tuning and delay boards. No outcome enters the fit.
3. **Even out the directions** (`WHITEN` = 0.01, 0.1, 1). Rescale every direction of Kenyon activity toward equal spread. A smaller value evens them out more and also enlarges rounding noise.
4. **Sparse and dense stores together** (`CODE=both`). Each move gets its dense code plus its 256-cell on/off code, scaled to the same average length. Both copies use the real Kenyon-to-output wiring.
5. **Fewer or more boards per lesson.** 20 lessons of 5 or 10 boards, or 10 lessons of 40 boards (the 400 usable test-family boards allow no more). Fewer boards per lesson asks whether the store runs out of room. More boards asks whether it generalises within a lesson.
6. **Disclosed engineered memory** (protocol rule 3). The memory keeps every move tried in teaching with its verified outcome. It scores a move by the outcomes of the 5 kept moves whose Kenyon activity is most alike (cosine), weighted by likeness. This is engineered, not biological, so it is labelled as such everywhere. The handoff rules say an engineered store must beat two controls: lookup only (a move scores its own kept outcome and anything else scores 0) and the same memory on the raw eye input. All three use the same teaching events, taken from the baseline run of each wiring.
7. **Baseline.** Stage B88 with no fix, on each wiring, without rest. Every fix is compared with its own wiring's baseline and with the other wirings under the same fix.

Each fix runs on three wirings: the fly, eyes straight to the Kenyon cells, and the shuffled wiring. Each run is scored on two things.

- **Taught score.** The share of each lesson's 20 boards on which the move the memory scores highest is a safe capture, averaged over the 20 lessons, at the end of each lesson's teaching. Ties count only if every tied move is safe.
- **Twin score.** The share of development twin pairs on which the memory scores the safe capture above the unsafe twin, averaged within each game and then across games. Ties count wrong. Fly runs use `runs/phase-a-pilot-2026-12-19/twins-gaze` and control runs use their own twins in `runs/control-wiring-transfer-2026-12-19`. These are the screening twins; the final Phase A test uses fresh development games 1201 on.

## Reading the results

The fly needs a fix that lets it keep its lessons and also beat both controls on new boards. A fix that only raises the taught score is not enough, since Phase A also needs a lead of 0.10 over every comparator.

| Outcome | Rule | Next step |
| --- | --- | --- |
| Keep | The fly's taught score is at least 0.70, and its twin score beats each control's twin score under the same fix by at least 0.05. | Run the fix with rest on three memory seeds and fresh development pairs. |
| Learns but no lead | The fly's taught score is at least 0.70, but its twin lead over a control is below 0.05. | Record it. The fix repairs learning but not transfer. Go to step 3. |
| Drop | The fly's taught score stays below 0.50. | Stop pursuing that fix. |
| Inconclusive | The fly's taught score is between 0.50 and 0.70. | Rerun that fix on seed 38 before deciding. |

The 0.70 cutoff matches the 44/60 bar Phase A uses for new boards (0.73). The 0.50 cutoff is the halfway point between the fly's 0.31 and the controls' 0.96. The 0.05 screen lead is half the final 0.10, so a promising fix is not dropped on one seed's noise. These screen cutoffs were chosen for this practical decision; the protocol does not set them.

**What would change the plan.** If no fix reaches the fly's taught score of 0.70, the problem lies in the code the fly's wiring gives, not in the memory. Step 3 then measures the ceiling with linear and nonlinear readers, and step 4 tries another visual route or readout. If the engineered memory reaches 0.70 on the fly but no biological fix does, the information exists and the biological store cannot use it.

## Version 2 rules

**Why a new version.** Version 1 had no arm that removes each board's own average from the dense code. The lesson swap's probe learned 0.95 to 1.0 of four lessons that way, so it is the strongest untested fix. The [fast engine](../../../.codebase/scripts/reasoning/stage_b88_fast.py) also cuts one run from about 10 minutes to 8 seconds, so every arm can run on three seeds.

**Engine check.** On the fly baseline with seed 37, the fast engine gave a twin score of 0.559 against the original's 0.556. The first 10 lesson scores were identical. Rounding then changed some later choices, so all version 2 arms, baselines included, run on the fast engine.

**What runs.** Memory seeds 37, 38 and 39 on the fly, eyes-straight and shuffled wirings, with these fixes:

1. Every version 1 fix again: none; remove 1, 2, 8 or 32 directions; even out at 0.01, 0.1 or 1; sparse and dense together; lessons of 5, 10 or 40 boards.
2. **Centre each board.** Subtract the average Kenyon activity of a board's legal moves from each of its moves. The memory sees all legal moves when it chooses, so this uses no answers. The sparse code already does it.
3. Centring combined with each of: evening out at 0.01, 0.1 or 1; removing 2 or 8 directions; sparse and dense together; lessons of 5 or 10 boards.
4. Learning rates 0.1 and 1.0, with and without centring. The baseline rate is 0.3.
5. The disclosed engineered memory from version 1, with and without centring.

**Noise check.** Centring and evening out enlarge tiny differences, which could be rounding error. Any fix that reaches Keep or Learns runs again with random noise added to every Kenyon cell before centring. The noise spread is 1% of that cell's spread over all moves. A fix that falls below a taught score of 0.70 with this noise depends on differences no real neuron could hold, so it is dropped. The 1% level is a practical choice, well below the variability of real neurons.

**Outcomes.** Scores are averaged over the three seeds.

| Outcome | Rule | Next step |
| --- | --- | --- |
| Keep | Fly taught score at least 0.70 on every seed; twin lead over each control at least 0.05 on average and above 0 on every seed; passes the noise check. | Three seeds with rest on fresh development pairs. |
| Learns but no lead | Fly taught score at least 0.70 on every seed, with a smaller lead. | Record it and go to step 3. |
| Drop | Mean fly taught score below 0.50, or it fails the noise check. | Stop pursuing the fix. |
| Inconclusive | Anything else. | Add seeds 40 and 41, then apply the same rules to all five seeds. |

**Ties in the engineered memory (added 2026-12-24, after seeing its first score).** When all 5 nearest kept moves share one outcome, both twins score the same and only rounding separates them. On the fly with seed 37 this happened on 293 of 428 pairs. Any pair whose two scores differ by less than 1e-9 therefore counts as a tie, and ties count wrong as before. The same cutoff applies to every wiring.

With 26 fixes, one can pass by luck, and these twins have been used before. A Keep here only earns a test on fresh pairs.

## Version 3 rules

**Why a new version.** Versions 1 and 2 used only the landing view. The [protocol](../../../documentation/design/research-goals/transfer-and-combination-protocol-2026-11-03.md) names Eyes v2 as the input, and the one [open lead](../phase-a-stop/README.md#one-open-lead) in the stop report was on Eyes v2. No memory fix has run on that input, so a failure on the landing view alone could be a failure of the view.

**What runs.** Every version 2 fix, baseline and engineered memory, with the same code, settings and boards. Only the input changes, to the saved Eyes v2 activity of the same three wirings. The shuffled wiring uses graph seed 1, as in version 2. The boards, moves and twin pairs match version 2 row for row. All arms use memory seeds 37 to 41 from the start, so no fix gets extra seeds because of its score.

**Outcomes.** These apply to all five seeds.

| Outcome | Rule | Next step |
| --- | --- | --- |
| Keep | Fly taught score at least 0.70 on every seed; twin lead over each control at least 0.05 on average and above 0 on every seed; passes the version 2 noise check. | Test the fix with rest on fresh development pairs, against every Phase A arm. |
| Learns but no lead | Fly taught score at least 0.70 on every seed, with a smaller lead. | Record it. The input repairs learning but gives the fly's wiring no lead. |
| Drop | Mean fly taught score below 0.50, or it fails the noise check. | Stop pursuing the fix. |
| Misses 0.70 | Anything else. | Record it. No more seeds. |
| Inconclusive | An arm fails to run, or its scorer check fails. | Fix the fault and rerun that arm. |

**What the version decides.** If no fix reaches Keep on either view, the view is ruled out as the reason the memory fixes failed. If one does, the landing view was at fault, and Phase A continues on Eyes v2.

**Also reported, with no effect on the outcome:** twin scores without the impossible boards, and twin scores on pairs whose two boards hold equal numbers of opponent pieces. The second is where the open lead was.

**Known before the run.** On Eyes v2 the unchanged dense memory scored 0.513 on the twins, behind both controls. With 26 fixes on two views, one can pass by luck, so a Keep only earns a test on fresh pairs.

## Science Review before the run

- **Fair comparison.** Every fix runs on all three wirings with the same seed, settings and events, so a gain shared by all wirings shows up as no lead.
- **No answers reach the move policy.** The `PROJ` and `WHITEN` fits use Kenyon activity only, never outcomes. The sparse code in `CODE=both` is the same code stage B86 uses. The engineered memory uses the same teaching feedback as the others.
- **One seed.** This is a screen. Only a fix that passes goes to three seeds with rest, and only those runs count for Phase A.
- **Twins reused.** The screening twins were used for tuning before. They rank fixes here but do not count as Phase A evidence.
