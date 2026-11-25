# More measurements from the engineered store

An early memory test used 572 positions from 297 games, with 1.4 safe captures per position on average. Use the records below to check what the earlier tests stored, where the store tied and how the software was checked.
[Main report](README.md)

## Engineered memory test v3

- 1. 572 positions from 297 games. 36.8 legal moves per position on average. 1.4 safe captures per position. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/design/neural-learning/engineered-memory-test-v3.md#L34)
- Brain: 21,054 passes. About 0.26 s each at duty 0.5, so about 90 minutes. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/design/neural-learning/engineered-memory-test-v3.md#L75)

## 2026-11-05 memory v4 v5

- The spec (§5.1, §5.3) decides both, and the auditor was aligned to it. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-11-05-memory-v4-v5.md#L32)
- Dry run `v6-dry-run-limit5-r1`: complete (23 min, 5 test positions, retention 749/749). [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-11-05-memory-v4-v5.md#L33)

## Engineered Memory Test V3 2026 11 04, README

- The graph arm tied on 58-68% of positions. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/reports/engineered-memory-test-v3-2026-11-04/README.md#L26)

## Engineered Memory Test V7 2026 11 06, README

- The 27-point cutoff is the protocol's chosen 4.67 percentage-point margin, not a power guarantee. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/reports/engineered-memory-test-v7-2026-11-06/README.md#L54)

## Additional saved measurements

### Peer review of the representation comparison

- Fixed before any run: such pairs are removed and counted, leaving 38. The pass threshold was set for 38 (25 correct, the same 65% as 26/40). [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-11-03-peer-review-fixes.md#L69)
- More practice: symbolic boards improve (0.68 to 0.80 from 24 to 96 pairs). The Kenyon-cell code stays flat (0.59 to 0.65, k=5). [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-11-03-peer-review-fixes.md#L88)

### Expected successful events under random choices

- A uniformly random legal choice per position gives an expected 15.343 positive events per pass. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-11-04-memory-v3-review-proposal.md#L7)
