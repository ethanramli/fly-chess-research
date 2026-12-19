# Why does a one-square edit shrink on its way to the Kenyon cells?

Volume 3 (*Can a Fly Play Chess?*, reasoning), chapter 4, process. **Status 2026-12-19 22:45:** done. Branch **Wiring**: no change in steps, input strength or normalisation undoes the shrink. With the eye wired straight to the Kenyon cells, or the wiring shuffled, the edit survives about 7 times better.

## Result

The branch is **Wiring**. The pinned setting reproduces the trace: the twin edit is 2.1% of the difference between unrelated boards (the check required 0.9–3.6%). No setting comes near the twofold bar. More steps raise the ratio by at most 1.2 times, weaker or stronger input changes it by less than that, and one shared scale for all cells gives 1.4 times. At the eye the same ratio is 11–13%.

| Steps | Input | Normalisation | Shrink ratio | Pairs with the same 256 cells | Kenyon cells active |
| --- | --- | --- | --- | --- | --- |
| 8 | × 0.25 | row | 0.0166 | 0.217 | 1.000 |
| **8** | **× 1** | **row (pinned)** | **0.0207** | **0.283** | **1.000** |
| 8 | × 4 | row | 0.0211 | 0.267 | 1.000 |
| 16 | × 0.25 | row | 0.0252 | 0.150 | 1.000 |
| 16 | × 1 | row | 0.0230 | 0.183 | 1.000 |
| 16 | × 4 | row | 0.0205 | 0.200 | 1.000 |
| 32 | × 0.25 | row | 0.0239 | 0.150 | 1.000 |
| 32 | × 1 | row | 0.0222 | 0.183 | 1.000 |
| 32 | × 4 | row | 0.0208 | 0.200 | 1.000 |
| 8 | × 1 | global | 0.0296 | 0.267 | 1.000 |

60 pairs, one per game. The grid ran in 335 seconds.

- **The shrink is a property of the path from eye to Kenyon cells** in this simulation, not of its operating point. A one-square edit reaches the Kenyon cells as a change about 50 times smaller than the change between unrelated boards. At the eye it is about 8 times smaller.
- **Every Kenyon cell is active on every board under every setting.** The simulation has no sparse Kenyon code of its own. The memory's 256-cell code is made afterwards, by picking each board's most unusual cells, and that choice is dominated by whole-board features.
- **Ties stay common.** Even the best setting leaves 15% of pairs with identical 256-cell codes, so no memory reading those codes can separate those pairs.

What this means:

- **A pass through the pinned code is capped.** On these 60 pairs, 28% tie at the pinned setting. If the memory's own codes tie as often, its best twin-pair score is about 0.72, below the pilot's Go cutoff of 0.733. The pilot scoring measures the memory's own tie share.
- **Rival explanations ruled out:** too few steps, saturation, weak input and row averaging. Still open: the eye encoding, which already shrinks the edit to 12%, and the anatomy of the visual route into the Kenyon cells.

**Wiring controls:** the reading is **The real route blurs the edit**. With the [Phase A control wirings](#wiring-controls) at the pinned setting, the edit survives at about the eye's level:

| Wiring | Shrink ratio | Pairs with the same 256 cells |
| --- | --- | --- |
| Real connectome | 0.0207 | 0.283 |
| Eyes straight to Kenyon cells | 0.1447 | 0.083 |
| Shuffled wiring | 0.1287 | 0.083 |

- **The blur comes from the structure of the real route** between eye and Kenyon cells, not from the eye encoding: a random direct projection from the same eye cells keeps the edit 7 times better. A shuffled graph, which keeps every cell's number of connections, keeps it 6 times better.
- **Consequence for Phase A:** the fly must beat both of these wirings by 6 of 60 pairs. Through the real wiring, a one-square edit arrives about 7 times weaker and ties 3 times as often. Unless learning uses the real code far better than the same learning uses the control codes, Phase A fails on these comparators.

Outputs: `runs/kenyon-shrink-2026-12-19/summary.json`, `control-eyes-to-kenyon.json`, `control-shuffled.json`, their `.out` logs, `manifest.json` and the grid rows (untracked).

## Versions

| Version | Date | Change | Approval |
| --- | --- | --- | --- |
| Wiring controls | 2026-12-19 22:45 | Follow-up written after the grid result and before any control row: the pinned setting on the two Phase A control wirings. Rules under [Wiring controls](#wiring-controls). | Self-approved by Claude after a focused Science Review. |
| Rules | 2026-12-19 21:55 | Settings, measures and branches below, written before any grid row was computed. | Self-approved by Claude (researcher away) after a focused Science Review (below). |

## Question

The [relationship trace](../relationship-trace/README.md) found that a one-square edit is 11–13% of the difference between unrelated boards at the eye, measured with each cell scaled by its spread over boards. At the Kenyon cells it is 1.4–1.8%. The 256-cell code then ties for both boards in 29% of gaze pairs. This check asks which part of the simulation causes the shrink. It is a diagnosis. It changes no model, and any setting that helps would need a new version with matched controls.

The simulation is a leaky rate model of the full wiring (`SparseTrainer`). It starts from zero, holds the eye input as a fixed drive and runs 8 steps. Each cell's input strengths are scaled so they sum to the same total ("row" normalisation), so each cell takes a weighted average of its inputs.

## Explanations and settings

| Explanation | Setting that tests it |
| --- | --- |
| Too few steps: the local signal has not yet reached the Kenyon cells | 16 and 32 steps |
| Saturation: strongly driven cells flatten differences | Eye input × 0.25 |
| Input too weak: the edit's drive fades before it arrives | Eye input × 4 |
| Row averaging: every cell averages its inputs, so local detail dilutes at each layer | "global" normalisation, one shared scale for all cells |
| The wiring itself: the path from eye to Kenyon cells pools many squares | None of the above changes the shrink |

The full grid runs steps 8, 16 and 32 with input × 0.25, 1 and 4 under row normalisation, plus global normalisation at 8 steps and input × 1. That is 10 settings. Every other setting matches the pinned simulation (`seed: 47`, saturation 10, recurrent scale 0.9).

## Data

One twin pair from each of the first 60 games of the development pairs (`pairs-dev-all.jsonl`, the relationship trace's test pairs), in file order. Gaze view only. The good and bad boards of each pair run under every setting. No locked set is used.

## Measures

1. **Shrink ratio (main):** each cell is scaled by its spread over the 120 boards of that setting. The ratio is the median distance between a pair's two boards divided by the median distance between good boards of neighbouring pairs, which come from different games. At 8 steps under row normalisation this should land near the trace's 1.8%.
2. **Tie share:** share of pairs whose two boards keep the same 256 cells after scaling.
3. **Active share:** share of Kenyon cells above 0.

## Branches (fixed before the run)

Against the pinned setting (8 steps, input × 1, row):

- **Too few steps:** the ratio at 32 steps is at least twice the pinned ratio.
- **Saturation:** the ratio at input × 0.25 is at least twice the pinned ratio.
- **Input too weak:** the ratio at input × 4 is at least twice the pinned ratio.
- **Row averaging:** the ratio under global normalisation is at least twice the pinned ratio.
- **Wiring:** none of the above.

More than one branch can hold. **Inconclusive:** the pinned ratio falls outside 0.009 to 0.036, half to twice the trace's 1.8%. That would mean the 60-pair sample does not reproduce the trace.

## Science Review (focused, before the run)

- **Claim at risk:** "the fly's wiring blurs local detail." A setting could raise the ratio by adding noise that differs between the two boards rather than chess detail. The simulation is deterministic, so both boards of a pair get the same noise-free run, and the ratio compares two boards of the same game with boards of different games under the same setting.
- **Scale of the sample:** 60 games give a stable median for a ratio but no fine comparison. The twofold bar is set wide for that reason.
- **What it cannot say:** a higher ratio does not mean the memory would learn the relationship. That needs a new version, its matched controls and the twin test.
- **Same pairs as the trace:** these pairs come from the trace's test set and were seen there. The check is a diagnosis, so reuse is acceptable, and the pilot's scores do not use it.

Verdict: ready to run.

## Science Review (focused, of the result)

- **Branch read correctly:** the highest ratio is 0.0296, 1.43 times the pinned 0.0207, below the twofold bar. The pinned ratio is inside the reproduction window.
- **Sample:** 60 pairs, so ratios move by a few thousandths between settings. Changes of 1.1 to 1.4 times are within what this sample can show, and none of them is near 2.
- **What it supports:** "in this simulation, a one-square edit reaches the Kenyon cells about 50 times smaller than the difference between unrelated boards, whatever the steps, input strength or normalisation." It does not say a real fly's Kenyon cells behave this way. The simulation's weights are an explicit initialisation, not measured synapse strengths.

Verdict: the result stands as stated.

## Wiring controls

**Why:** the grid left two explanations open: the eye encoding, and the real route from the eye to the Kenyon cells. The [Phase A comparators](../../../documentation/design/research-goals/phase-a-comparators.md) already define two rewired graphs that separate them:

- **Eyes straight to Kenyon cells:** every input to a Kenyon cell is replaced by a direct connection from a random excitatory eye cell. The count of inputs and the synapse counts match the real cell. Nothing from the optic lobe reaches the Kenyon cells.
- **Shuffled wiring:** every connection moves to a random receiving cell, keeping each cell's number of inputs and outputs, signs and synapse counts.

Both use seed 1, the pinned setting (8 steps, input × 1, row normalisation) and the same 60 pairs and measures.

**Reading, fixed before the run:**

- **The real route blurs the edit:** the eyes-straight ratio is at least twice the real ratio (0.0207). Phase A's eyes-straight comparator would then likely beat the fly on twin pairs.
- **Pooling blurs it either way:** the eyes-straight ratio is below twice the real ratio. Random direct pooling of eye cells loses the edit about as much, so the eye encoding and the pooling of many eye cells per Kenyon cell are the cause.
- The shuffled-wiring ratio is reported beside them. It shows whether the connectome's structure matters at all.

**Focused Science Review:** one random draw per control. A single draw could be unusual, but the twofold bar is wide and the ratio is a median over 60 pairs. The controls were built for Phase A before this question arose and are used unchanged. This is a diagnosis, so it makes no Phase A claim. Verdict: ready to run.

## Code

- [Grid runner](../../../.codebase/scripts/reasoning/shrink_grid.mjs)
- [Measures](../../../.codebase/scripts/reasoning/shrink_measure.py)

[Reports](../README.md)
