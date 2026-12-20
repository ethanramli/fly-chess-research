# Phase A stop report: the fly's wiring gives no edge over control wirings

Volume 3 (*Can a Fly Play Chess?*, reasoning), chapters 4 and 5. **Status 2026-12-21 01:15:** published. The last check ([Eyes v2 arms](../eyes-v2-arms/README.md)) gave no Go, so Phase A stops here on this memory family.

## Result

Phase A asks whether the fly, after checked feedback, scores a capture higher on the board where it is safe than on its twin, where the opponent can capture back. It must beat every comparator by 6 of 60 pairs ([restart plan](../../../documentation/design/research-goals/restart-plan-2026-10-30.md)). On development pairs, under every memory version, view, code width, firing threshold, learner, graph seed and memory seed tried, the fly's wiring does no better than a shuffled wiring or eyes wired straight to the Kenyon cells. Phase A cannot pass on this evidence, so the locked pairs are not built or opened.

What does work: the memory learns its taught boards, and the fly's eye and Kenyon cells carry the recapture difference beyond what a piece count explains. What fails is the fly-specific part. Control wirings carry the difference as well or better, and memories on them learn as well or better.

## The steps, first wrong step first

| Step | Question | Result | Report |
| --- | --- | --- | --- |
| 1 | Is a choice rebuilt exactly? | Yes: 8,000 of 8,000 teaching draws on three seeds, by separate code | [First replay](../first-replay/README.md) |
| 2 | Does the recapture difference reach the Kenyon cells? | Yes, beyond the count: 0.85–0.94 on equal-count pairs. The 256-cell sparse code drops it to chance (0.524) | [Relationship trace](../relationship-trace/README.md) |
| 3 | Does the sparse-code memory prefer the safe twin? | No: 0.420, against 0.423 without feedback | [Phase A pilot](../phase-a-pilot/README.md) |
| 4 | Do control wirings keep more at the cut? | Yes: 0.773 and 0.801 against the fly's 0.584 | [Control-wiring readout](../control-wiring-readout/README.md) |
| 5 | Does a dense memory, reading all Kenyon cells, beat the controls? | It learns (0.688 against 0.485) but ties them (0.688 and 0.699) | [Dense memory](../dense-memory/README.md) |
| 6 | Do other thresholds, graph seeds, memory seeds, learners or the visual cells alone give an edge? | No lead of 0.10 survives | [Threshold check](../threshold-check/README.md), [rival checks](../rival-checks/README.md), [visual Kenyon cells](../visual-kenyon-cells/README.md) |
| 7 | Does the one remaining view, Eyes v2, give a Go? | No: the fly scores 0.513 on 77 confirmation games, against 0.574 for the shuffled wiring and 0.519 for eyes straight to the Kenyon cells | [Eyes v2 arms](../eyes-v2-arms/README.md) |

## Rivals ruled out

- **A pipeline fault.** The replay rebuilt choices exactly. The scorer rebuilt every taught board's code. The Eyes v2 rerun matched the retest line for line.
- **The cut to 256 cells.** The dense memory reads every Kenyon cell and still ties the controls.
- **Firing thresholds.** No setting gives the fly a larger twin difference than the controls.
- **Changing how the Kenyon cells respond first** (option 3 of the [view proposal](../../../documentation/design/research-goals/phase-a-input-view-proposal.md)). The [threshold check](../threshold-check/README.md) covered the change that option named: per-cell thresholds and a fixed share of active cells (5% to 25%), the kind of sparseness the fly's inhibitory APL neuron enforces. At matched sparsity, the controls keep the edit 5 to 12 times better. Under adaptive thresholds only 229 of the fly's 5,177 Kenyon cells vary from board to board. The real wiring sends little board-specific visual signal to the Kenyon cells, which fits a mushroom body that mostly takes smell input. A response rule cannot add a signal the wiring does not deliver.
- **An unlucky shuffled wiring.** Graph seeds 2 and 3 give leads of 0.044 and 0.015.
- **An unlucky memory seed.** With seed-38 events, every shuffled seed beats the fly.
- **The learner.** Ridge regression puts the fly 0.09 to 0.15 behind every shuffled seed.
- **Too many non-visual cells.** Reading only the 423 visual Kenyon cells, leads run from −0.044 to +0.088.
- **The view.** On Eyes v2, every Phase A arm of the dense memory ran with the setting already chosen. The fly's lead over the shuffled wiring is −0.061 (95% range −0.156 to +0.030). Its lead over eyes straight to the Kenyon cells is −0.006 (−0.100 to +0.084). Its accuracy, 0.513, is far below 0.733.

## One open lead

Reported beside the branch, not a branch. On Eyes v2, split by the unsafe twin's extra opponent pieces:

| Arm | Same piece count (44 pairs) | One more opponent piece (180 pairs) |
| --- | --- | --- |
| Fly | 0.647 | 0.476 |
| Shuffled wiring | 0.343 | 0.629 |
| Eyes straight to Kenyon cells | 0.314 | 0.569 |
| No feedback | 0.426 | 0.442 |
| Raw-input learner | 0.157 | 0.507 |

The controls win overall by preferring the board with fewer opponent pieces. On equal-count pairs they score below chance, and the fly scores above it. This subset was not a decision rule. The [equal-count check](../equal-count-check/README.md) then tested it on 180 fresh pairs from 73 unused games, with rules written first. It gave **Fails**. The fly beat the three control wirings by 0.18 to 0.24, with lower limits above 0. Against its own untaught memory, it led by 0.118 (range −0.006 to +0.241). On fresh equal-count pairs the fly's wiring does carry something the controls lack. But this check does not show that feedback adds to it, which is what Phase A needs, and the fly's 0.687 is still below 0.733. The stop stands.

## Limits

- Development pairs only, familiar kinds only. New-kind pairs were not built, because the familiar kinds already fail the margin.
- One memory design family (sparse and dense versions of the Stage B memory). A memory of another design could do better. Any such memory is a new version with matched controls, and on this evidence it would have to beat the same control wirings.
- The landing-square view hides every recapturer on 1.4% of unsafe captures. That is too small to explain the result.

## Focused Science Review

- **Claim at risk.** "No tried fix gives the fly's wiring a Phase A lead over control wirings." Each fix had its branches written before it ran, and each landed on a no-lead branch.
- **Does the failure reproduce?** Yes. Memory seeds 37 and 38, three shuffled graph seeds, two views, two learners and two memory widths all show it. Leads above 0.10 appeared twice, with a fixed learner step and with Eyes v2 events. The first vanished once the step was chosen per input on discovery pairs. The second vanished when a real memory, not a learner, ran on Eyes v2 (step 7).
- **Was the bar weakened?** No. Phase A's cutoffs and comparators are unchanged. No locked pair was built, read or opened.
- **Reused pairs.** The confirmation pairs served more than one check, so they are development evidence. That is acceptable for a stop: reuse can only flatter the fly, and the fly still has no lead.
- **Strongest supported sentence.** On development pairs from unseen games, nothing tried gave the fly's real wiring an edge over a random wiring of the same size.

## What this does not say

It does not say the fly cannot learn chess captures. Its memory learns taught boards (safe share 0.743 against 0.075 without feedback, sparse memory). It says that on unseen boards, the fly's real wiring adds nothing a random wiring of the same size does not.

[Reports](../README.md)
