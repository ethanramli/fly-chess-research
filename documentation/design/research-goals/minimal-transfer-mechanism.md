# Mechanism contract for elementary transfer

**Status: design contract, not a result.**

The elementary mechanism is consequence learning through the model's own feedback pathway. A certified checker supplies the consequence only after the model chooses; the model scores every legal move from unchanged memory before the update. No board answer, task label, idea selector, context signal, or hand-written combination enters the choice.

The contract must record the input frame, legal moves, chosen move, certificate, feedback event, memory hash before and after feedback, frozen-score receipt, random seed, and audit result. Unknown certificates produce no event. Controls include learning-off, shuffled feedback, fresh memory, a simple learner, similarity recall, and exact recall.

Use the [science rules](science-rules.md), [restart plan](restart-plan-2026-10-30.md), and [transfer protocol](transfer-and-combination-protocol-2026-11-03.md). Detailed mechanism history remains at the [before-cleanup-2026-11-24 tag](https://github.com/ethanramli/fly-chess-research/tree/before-cleanup-2026-11-24).
