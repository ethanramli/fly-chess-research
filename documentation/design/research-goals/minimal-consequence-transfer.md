# Smallest credible consequence-transfer milestone

**Status: design target, not a result.** The first credible Volume 3 milestone is transfer of one learned chess consequence to an unfamiliar task.

Phase A teaches safe captures: after the model captures, can the opponent legally capture the capturing piece on its landing square? Phase B teaches no new fact. It tests quiet moves, where the same landing-square safety consequence is unfamiliar because training rewarded captures only.

A pass requires the registered Phase B conditions: Eyes v2 with zero collisions; frozen scores from unchanged memory; verified feedback only for the chosen move; disjoint training, development, and locked sets; matched practice and seeds; learning-on, learning-off, shuffled, fresh, simple-learner, similarity, and exact-recall controls; all three runs; and independent replay. Use the exact scores and cutoffs in the [transfer protocol](transfer-and-combination-protocol-2026-11-03.md).

This milestone supports transfer in the tested model only. It does not establish biological learning or reasoning. The long proposal remains at the [before-cleanup-2026-11-24 tag](https://github.com/ethanramli/fly-chess-research/tree/before-cleanup-2026-11-24).
