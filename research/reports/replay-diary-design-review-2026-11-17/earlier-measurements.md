# Measurements consulted for the replay diary

The proposed diary review recorded a 1.5% chance of reaching 32 or more by guessing under its stated comparison. The other entries identify earlier experiments or settings the reviewers consulted. The design review supplied no diary run result.
[Main report](README.md)

## Settings proposed in the design

- Section 4.4 proposed how much to store and when to discard an entry. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/design/neural-learning/replay-diary-memory-design-2026-11-17.md#L185)
- Chance of 32 or more by guessing: 1.5%. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/design/neural-learning/replay-diary-memory-design-2026-11-17.md#L326)
- Model-free episodic control. arXiv:1606.04460. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/design/neural-learning/replay-diary-memory-design-2026-11-17.md#L460)

## Example score used to check the combination rule

- A reviewer proposed an example method that scores 54/60 combination pairs, including 18/20 per group, while the specified controls score at most 42. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/reports/replay-diary-design-review-2026-11-17/design-review-r1-foundational.md#L9)

## Earlier retention used to set the delayed check

- The earlier aggregate retention check passes at 0.7199, while individual seed medians include 0.5941, 0.6832 and 0.4203. “Original ratio” and “every run” therefore yield different verdicts. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/reports/replay-diary-design-review-2026-11-17/design-review-r1-peer.md#L18)

## Prerequisites requested by the second review

- Smallest fix: make section 8 reference the stage-specific prerequisites in sections 7.3 and 7.4. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/reports/replay-diary-design-review-2026-11-17/design-review-r2-peer.md#L14)

## Example showing why unknown boards matter

- Identical totals of 90 verified successes could become 90/183 versus 90/192 merely because one arm excludes nine unknown boards—within the 5% allowance. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/reports/replay-diary-design-review-2026-11-17/design-review-r2-skeptic.md#L14)

## First draft’s entry rule

- Section 4.1 proposed which experiences would enter the diary. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/reports/replay-diary-design-review-2026-11-17/design-revision-1.md#L55)

## Past measurements and the chance comparison

The first record comes from earlier retention work. The second refers to the [engineered memory test](../engineered-memory-test/README.md). The third is a probability calculation for the proposal.

- Per seed, the delay ratios are 0.7566, 0.5941, 0.6832, 0.8118, 0.8714 and 0.4203. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/reports/replay-diary-design-review-2026-11-17/lead-recheck-round2.md#L52)
- 2. v8 (`summary.json`): full store 349.33, piece-value rule 294.67, all-legal 30.60 against 21.92. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/reports/replay-diary-design-review-2026-11-17/lead-recheck-round2.md#L53)
- Chance of 32 or more of 48 pairs by guessing: 1.47%. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/reports/replay-diary-design-review-2026-11-17/lead-recheck-round2.md#L56)
