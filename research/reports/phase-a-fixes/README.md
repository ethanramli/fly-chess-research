# Can a change to the code or the memory let the fly learn its taught boards?

Volume 3 (*Can a Fly Play Chess?*, reasoning), chapter 4. **Status 2026-12-22 18:40:** rules written before any run. Phase A step 2.

## Result

Not run yet.

## Versions

| Version | Date | Change |
| --- | --- | --- |
| 1 | 2026-12-22 | Rules written before any run. |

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

## Science Review before the run

- **Fair comparison.** Every fix runs on all three wirings with the same seed, settings and events, so a gain shared by all wirings shows up as no lead.
- **No answers reach the move policy.** The `PROJ` and `WHITEN` fits use Kenyon activity only, never outcomes. The sparse code in `CODE=both` is the same code stage B86 uses. The engineered memory uses the same teaching feedback as the others.
- **One seed.** This is a screen. Only a fix that passes goes to three seeds with rest, and only those runs count for Phase A.
- **Twins reused.** The screening twins were used for tuning before. They rank fixes here but do not count as Phase A evidence.
