# Phase A comparators

**2026-12-19 · Volume 3, Reasoning · Chapter 5, Evidence.** Draft; the two wiring controls are built in [graph-controls.mjs](../../../.codebase/src/runtime/graph-controls.mjs) and the raw-input learner in [raw_learner.py](../../../.codebase/scripts/reasoning/raw_learner.py). These are the learners the fly must beat in Phase A. It is written while the [Phase A pilot](../../../research/reports/phase-a-pilot/README.md) runs, so the comparators are ready if the pilot reaches its go branch. Nothing here is approved to run yet.

## Why each comparator is there

The [restart plan](restart-plan-2026-10-30.md#training-transfer-and-combinations) asks the fly to beat six comparators by at least six of 60 locked pairs, each with a positive game-level lower limit. Each comparator rules out one simpler story for a pass.

| Comparator | The simpler story it rules out | How it is built |
| --- | --- | --- |
| No feedback | Exposure to the boards alone produces the preference. | The same run with feedback off (`FB=off`). |
| Shuffled feedback | Any feedback of the right amount works, true or not. | Each board's outcomes permuted across its legal moves once (`FB=shuffle`). |
| Plasticity off | The untrained store already prefers safe twins. | The store saved before the first lesson. |
| Shuffled wiring | Any network with the same cell counts would do; the fly's particular wiring adds nothing. | The graph below, with the same memory rule and feedback. |
| Eyes straight to Kenyon cells | The optic lobe and projection neurons add nothing; a random projection of the eye would do. | The graph below, with the same memory rule and feedback. |
| Raw-input learner | A simple learner on the eye input does as well as the fly. | Online logistic regression on the move's gaze input, trained on the same feedback events in the same order. |
| Fixed chess rule | Sets the ceiling. It reads the certificates and is not a learner. | Reported only, never a bar to beat. |

The first three come from `stageB86.py` settings that already exist. The last three need new code.

## Shuffled wiring

Permute the target of every connection across the whole graph with a fixed seed. Each cell keeps its number of outgoing and incoming connections, and each connection keeps its sign and synapse count. A move that would connect a cell to itself or give a cell the same sender twice is redrawn, so the shuffled graph has neither; the number of redraws is reported. The eyes and the 5,177 Kenyon cells keep their positions in the cell list, so the memory reads the same columns.

Before any comparison, build three development rewires (seeds 1, 2 and 3) and check that at least one development reader recovers the recapture difference above chance on each. This follows the [prospective protocol](elife-prospective-protocol-2026-11-02.md), which asks that rewires carry some signal. A rewire whose Kenyon cells stay silent would make the comparison unfair to it.

## Eyes straight to Kenyon cells

Replace every connection into a Kenyon cell with a direct one from the eye. Each Kenyon cell gets as many input connections as it has in the real graph, drawn at random from the excitatory eye-input cells, with synapse counts drawn from its own real input counts. About a quarter of the eye cells' outputs are inhibitory, and a cell keeps one sign, so those cells are left out. All other connections stay, but nothing from the optic lobe reaches the Kenyon cells. The simulation settings stay fixed (`steps: 8`, `seed: 47`).

## Matching

Every comparator uses the gaze view, the same training boards, the same exclusion list, the same lesson order and choice seed per run, the same number of lessons and rest replays, and the same scorer. The raw-input learner sees each feedback event once, in the order the fly saw it, and has its step size chosen on development pairs only.

## Open questions before approval

- How many synapse-count draws the eyes-to-Kenyon graph needs for its activity to stay in the same range as the real Kenyon cells. Measure on training boards and report.

[Research goals](README.md)
