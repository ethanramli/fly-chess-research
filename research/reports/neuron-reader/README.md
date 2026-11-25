# Neuron reader design and build

## Result

The new reader records selected cells' activity without changing the model. All ten focused software checks passed, and the team matched all 14 cell identities to the released data. The full software suite passed 741/747 checks. The six failures already existed and pointed to files moved to the archive. This gives Volume 1, *Methodology*, a tested way to record activity. The team did not test whether the activity can guide chess choices.

## Versions

| Version | Date | What changed | Result |
| --- | --- | --- | --- |
| Design review | 2026-10-31 | Defined observation targets, signs, measurement and memory boundaries. | Passive recording was recommended; scalar choice remained unvalidated. |
| Build | 2026-10-31 | Built and checked the reader implementation. | Focused and regression checks preserved historical failures. |
| Graph audit | 2026-11-01 | Audited graph identities and completeness. | Wiring and sign evidence were retained; no learning claim follows. |

## What was tested

The reader copies each selected cell's activity before the model reuses its buffers. The team checked the cell IDs and types, which transmitter labels the code used to set each sign, and whether the reader left the board, model and memory unchanged. They verified the protected input files by hash. The six older software failures concerned the legacy cue map, Stage 1 registration, plasticity assay paths and a six-neuron fixture. [Verification](verification.json)

The graph audit matched every retained connection and weight against the complete table. The graph kept 21,438 of 62,261 Kenyon cell to output cell connections (34.4%) and 169,931 of 256,719 individual synapses (66.2%). The paper's 44.7% rate for attaching the receiving end of a synapse is a global figure and cannot correct an individual connection weight. The graph had 134,181 connected neurons and 28 isolated output nodes. All 5,543 selected visual input cells had outgoing connections. Thirteen lacked the expected retina label in the pinned annotations. The separate retina report records how the annotation products differed. [Graph audit](complete-source-result.json) and [retina report](../eyes-retina-identity-2026-11-01/README.md)

## What went wrong

An earlier rationale omitted a type and mixed anatomical coverage with performance. The build also retained historical failures rather than silently deleting them. The fix was to name the observation contract, preserve source identities and report failures separately.

## Additional saved measurements

### Build regression

- The final full regression terminates at 747 tests: 741 pass, six fail, zero skipped, exit 1, 357159.7828 ms reported wall duration. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-31-neuron-reader-build.md#L22)

### Output cell included in the comparison

- Comparator omitted MBON07. Earlier explanations described the old reader as MBON12/01/14. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-31-neuron-reader-design-review.md#L9)

### Earlier cell-level result

- The existing cell-resolved report:12 reports 14 cells: 2/2/4/4/2 for MBON05/27/09/07/06. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/reports/neuron-reader-design-review-2026-10-31/README.md#L83)

## Files

- [Earlier restart plan examined by the review](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/reports/neuron-reader-design-review-2026-10-31/restart-plan-before-neuron-reader-update.md)
- Plan: [neuron reader design](../../../documentation/design/neural-learning/neuron-reader.md)
- Raw results: files in this folder.
- Source findings: [baseline-tag source report](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/reports/neuron-reader-build-2026-10-31/README.md)
