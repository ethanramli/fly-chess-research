# Memory plasticity development, 2026-10-31

## Result

The from-scratch synthetic learner failed retention after conflicting training. It also failed to revise association A while keeping association B correct in two tested cells. No candidate is ready for a real-connectome memory test.

The decisive fixed-readout capacity check used `q=.5`, `w=.5`, and background `bg=0` or `bg=.1`. Its optimistic median normalized-A bounds were **.276163** (**0.276163**) and **.274257** (**0.274257**), below the revision cutoff of **.40**. It covered **108** cells and **1,296** seed certificates. This bounded synthetic result is not evidence that a fly cannot remember or reason: no graph training, eye test, held-out fixture, sealed chess test, or transfer test ran.

The evidence repair recorded **14,160** records from **6,912** trials and **48** trajectories, including **864** unknown trials. All **48** trajectory summaries matched the original data. The final registered npm check reported **628 pass, 6 unchanged historical-path failures of 634, 0 skipped**, in **637.27 s** wall time. The capacity check used **4.33 s** wall, **1.80 s** CPU, and **57.20 MiB** high-water RSS. These are evidence-plumbing and small-math results, not biological memory or graph-performance results.

## Versions

| Version | Date | What changed | Result |
| --- | --- | --- | --- |
| Initial synthetic assay and candidate | 2026-10-31 | Built the bounded rate fixture, reciprocal signal candidate and controls | Validity-v1 exposed measurement problems; no candidate passed all gates |
| Reciprocal-signal family | 2026-10-31 | Added the punishment-side DAN dip after source checking | Family 1 passed **11/28** declared cells, but failed shared-conflict retention and other requirements |
| Slow-memory family | 2026-10-31 | Tested `rho=.25` and `rho=.5` slow states | Both settings failed joint acquisition, retention and reversal; neither was selected |
| Evidence repair v2/v3 | 2026-10-31 | Added synchronous records, certificate checking, replay and copied-registration guards | Nine repair checks passed standalone; exact equivalence held for the unchanged failed learner |
| Fixed-readout capacity diagnostic | 2026-10-31 | Exhaustively bounded the conflicting high-overlap cell | The bound rules out that static readout outcome, not every cell or memory rule |

## What was tested

The fixture used fixed random weights, **200** Kenyon cells, **20** focal cells, an approach-minus-avoid readout, and seeded softmax at temperature **.1**. Each arm had **24** acquisition, **48** interference, **24** reversal, **24** post-reversal, and **24** final trials: **144** trials per arm, including **18** unknown trials. Four arms were compared: informative, absent, yoked-shuffled, and disabled plasticity. The original plan covered **28** cells, with **108** conditions, **12** development seeds, and **4** arms per grid.

The six checks tested acquisition, new-association learning, retention during interference, reversal after changed consequences, control separation, and survival of B. The failed retention check was the shared-conflict case. The capacity bound missed the revision cutoff **.40**. The development table is preserved below; each entry is the count of cells passing that named check, out of **28**.

| Preserved run | All checks | Acquire A | Learn new | Retain A | Revise A | Controls | B survives |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Reversal baseline | 0 | 21 | 0 | 2 | 20 | 17 | 12 |
| Alpha baseline | 0 | 14 | 14 | 15 | 0 | 14 | 25 |
| Local v1, original asymmetric signal | 0 | 28 | 22 | 24 | 0 | 28 | 26 |
| Local v1, reciprocal signal | 0 | 28 | 23 | 24 | 11 | 28 | 27 |

The candidate used KC-local eligibility and DAN deviations from rest. Threshold **.2**, `eta=.5`, `tau=.5`, gain range `[.2,1]`, and scale **1.5** were engineering choices. Reciprocal dips were motivated by Cohn et al. 2015; active-KC strengthening came from a fitted model, not a measured synaptic rule. Inactive-KC protection remains unresolved because Cohn reports odor-independent potentiation while Handler 2019 reports that brief independent episodes may not overwrite an association.

The bound shows that keeping B correct limits A's reversal in the high-overlap cell. The allowed one B failure across **12** seeds still leaves both A medians below **.40**. An oracle witness found compatible bounded states in a lower-overlap cell with reciprocal gain-pair sum **1.2**; it supplies no feedback, learned state, or reachability proof. Proposed en-passant and reachable-gain corrections were made before data: the gain corner is **.2** to **1.0**, not **1.8**. The later two-relation combination test is written only, not run, approved, or evidence for reasoning.

## What went wrong

- The first action configuration omitted `artifacts` and `report_fields`; the child still started.
- Delivered gate code omitted the shuffled arm from the controls check; it was corrected before pinning.
- The first source reading missed the punishment-side reciprocal dip.
- Slow settings, the self-limit prediction, stale state, the positive-control capacity interpretation, missing historical events, and the first receipt trial count were corrected or preserved as failures.
- The first CLI lacked a copied-registration hash guard. A concurrency option after paths was ignored, so it moved before paths while the existing **300 s** guard remained. The first repaired run was **627 pass / 7 fail of 634** because of a **90 s** harness timeout; failed temporary fixtures remain preserved.

The evidence repair followed rate limiting of the required Haiku provider. The researcher said exactly **"Yes, write the repair here"**. The researcher challenged **"supports measuring long-term memory"**; the corrected claim is that the repair makes an interference/retention experiment auditable, not that it establishes a biological timescale, consolidation mechanism, or improved retention. No replacement provider or independent review is claimed.

The visual route remains a static anatomy proposal. DAN resting activity, compartment crosswalks, output valence, and the supported graph receiver remain unresolved. No selected candidate, held-out confirmation, sensitivity campaign, graph run, consolidation mechanism, calibrated chess result, or reasoning claim follows.

The verification record also reports **93 pass, 0 fail** in **6.79 s** for the focused configuration; **618 pass, 6 fail of 624** in **139.39 s** for the required serial suite before repair; **102** memory-package checks after repair, including **9** new repair checks; V3 at **22.54 s** wall, **11.42 s** CPU, and **65.95 MiB** RSS; separate replay at **24.72 s** and **13.33 s** CPU with **105.85 MiB** RSS; and original grids at about **78.65–101.09 MiB** RSS. The slow-memory settings included **0.25** and **0.5**; V2 and V3 hashes match, so they are not independent samples.

For audit continuity, the deleted discussion pages recorded these labelled values: **2/35** and **3/28** cell-count checks; **93/93** focused equivalence checks; model values **0.003**, **0.01**, **0.03**, **0.085**, **0.16**, **0.18**, **0.22**, **0.29**, **0.3**, **0.35**, **0.37**, **0.42**, **0.47**, **0.48**, **0.5**, **0.50**, **0.60**, **0.61**, **0.62**, **0.64**, **0.65**, **0.68**, **0.70**, **0.75**, **0.83**, **0.86**, **0.88**, **0.9**, and **0.94**; outcome counts **0/28**, **14.5**, and **1.6**; and timing or resource readings **315.65**, **354.3**, **392.12**, **633.98**, **79.21**, and **79.77**. The detailed source records define each value's measure and condition.

## Files

- [Earlier measurements](earlier-measurements.md) gives exact recorded values with links to the original context.

- [Synthetic memory assay plan](../../../documentation/design/diagnostics/synthetic-memory-assay.md) covers the conditions, cutoffs, commands and original frozen versions.
- Source and anatomy records: [visual pathway](anatomy/visual-pathway.md), [working source snapshot](source-snapshot/README.md), [final repair source snapshot](receipt-repair-source-snapshot/README.md), and [checksum-verified historical source recovery](historical-source-recovery/README.md). These three snapshot READMEs are pinned historical records; their bytes remain unchanged.
- Checks and identities: [verification](verification.json), [run inventory](run-inventory.json), [artifact manifest](artifact-manifest.json), [pre-repair artifact manifest](artifact-manifest-before-receipt-repair.json), [source recheck](source-recheck.json), [session state](session-state.json), [record coverage audit](record-coverage-audit.json), and [link check](link-check.json).
- Raw outputs are in `runs/overnight-memory-plasticity-2026-10-31/` on the run laptop and in the saved files in this report folder.
