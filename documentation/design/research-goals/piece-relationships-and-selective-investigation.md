# Piece relationships, contextual usefulness and selective investigation

**Status: accepted scope, not a result.**

The model should learn consequences involving piece relationships, then test them on unfamiliar boards. The first family asks whether a move exposes the moved piece to a legal capture; later families add pins and exchange value. These are chess consequences, not hand-written answers.

Tests score every legal move, use verified certificates, keep training and locked sets disjoint, and compare learning-off, shuffled-feedback, simple-learning, similarity, and exact-recall controls. Reports must distinguish the model's computation from any engineered aid.

Use the [transfer protocol](transfer-and-combination-protocol-2026-11-03.md) for frozen Phase B and C conditions. The [restart plan](restart-plan-2026-10-30.md) and [science rules](science-rules.md) govern approval. Earlier scope notes remain at the [before-cleanup-2026-11-24 tag](https://github.com/ethanramli/fly-chess-research/tree/before-cleanup-2026-11-24).
