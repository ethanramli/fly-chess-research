# Volume 2, Chapter 3 — To Learn: FlyChess principles curriculum

## Purpose and pass rule

This page tests whether a taught chess principle applies to a changed, unfamiliar position. It changes the curriculum stage while keeping input, feedback, controls, receipts, and transfer rules shared. A stage passes only when its stated all-legal and transfer cutoffs pass; then the next approved stage may begin.

Question: can the model apply a taught chess principle to a changed, unfamiliar position? This page owns the curriculum; [system design](system-design.md) owns shared input, feedback, controls, receipts, and transfer rules.

## Progression

Teach one verified distinction at a time: attack, defense and recapture; king safety; forcing moves and replies; double threats; lines and removal of defenders; move order and sacrifices; piece effectiveness; coordination; weaknesses and weak squares; restriction and prophylaxis; pawn breaks and endgames; then compositional plans. Keep training, validation, and final families disjoint.

## Lesson contract

Each lesson records board, history, task, prediction, committed action, independently checked consequence, surviving alternative, changed-context counterexample, and a trained sentinel. The receiver sees only public board/action/task information. Stockfish may propose candidates, but an independent verifier certifies the task. A teacher certificate is not an inference feature.

## Acceptance

Before launch, freeze legal-action counts, conditions, seed, presentation budget, and cutoffs. Require verified target repair, sentinel non-regression, exact repetition and reset/restoration, and superiority over exposure-matched controls. Then require success on disjoint positions and changed-context counterfactuals. A same-board retry or search win does not establish reasoning.

## Historical boundary

The former receiver check and stages F0–F3 are design history, not current evidence. The [archived curriculum record](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/design/puzzle-learning/principles-curriculum.md) preserves exact definitions, researcher wording, and result numbers. No new experiment is authorized here.
