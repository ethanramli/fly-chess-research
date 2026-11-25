# More measurements from the own-connections study

In one feedback probe, practice changed the safe move’s score by 18%, and the score changed almost as much without the feedback pulse. The move stayed at rank 32. These records trace that failure and the software checks behind the study.
[Main report](README.md)

## 2026-11-07 fly connections memory

- Code inspection also finds a definite compiler/loader integration error: `apls[].index` is an ordinal 0/1, whereas installLocalApl requires the real graph neuron index (17267/64810 for the production roots). [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-11-07-fly-connections-memory.md#L84)
- Bias 0.005: 100% of gamma KCs active, within-board difference 0.008. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-11-07-fly-connections-memory.md#L167)
- Probe v2 result (board Q04sIPQ5:13, 16 events): scores now move 18% (practised safe move -6.732e-5 to -5.533e-5), but the practised no-pulse move moves almost as much (-7.078e-5 to -5.867e-5). Rank stays 32. Margin -1.684e-5, -1.535, -1.447, -1.395, -1.365 (e-5) with shrinking steps (0.149, 0.088, 0.052, 0.030), so it levels off below 0. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-11-07-fly-connections-memory.md#L182)
- First verify attempt failed: 1 - 0.8 rounds to 0.19999999999999996 < 0.2. Fixed by clipping in the solver (my mistake), verification rerun. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-11-07-fly-connections-memory.md#L196)
