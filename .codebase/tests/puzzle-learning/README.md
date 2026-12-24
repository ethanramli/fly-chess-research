# Puzzle training tests

These checks cover how the model receives a puzzle, records feedback and saves enough state to continue.

[Tests guide](../README.md) · [Code guide](../../README.md)

[Design and scientific boundaries](../../../documentation/design/puzzle-learning/README.md)

- [adaptive-coverage-experiment.test.mjs](adaptive-coverage-experiment.test.mjs)
- [dual-valence-puzzle-brain.test.mjs](dual-valence-puzzle-brain.test.mjs)
- [mapped-puzzle-brain.test.mjs](mapped-puzzle-brain.test.mjs)
- [puzzle-experience-plan.test.mjs](puzzle-experience-plan.test.mjs)
- [puzzle-round.test.mjs](puzzle-round.test.mjs)

Run `npm test` from the repository root. Software checks do not establish biological validation or useful learning.

- [record-neuron-candidates.test.mjs](record-neuron-candidates.test.mjs): actual Eyes/rate-model plumbing on a 17-cell fixture, order invariance, complete declared state preservation and failed-set completion handling.
- [twin-kind-v1.test.mjs](twin-kind-v1.test.mjs): sorts hand-built twin pairs into the familiar kind and each of the five new kinds, with the stated precedence.
- [phase-pairs-v1.test.mjs](phase-pairs-v1.test.mjs): checks that a pin pair changes only the pin, that a pair widening a full piece-count gap is skipped, and that double pushes lost en passant are refused.
- [seal-locked-pairs.test.mjs](seal-locked-pairs.test.mjs): one game gives its first capture with a pair whose kind has room, a full kind is never picked, and the command refuses buckets that are not locked.
- [quiet-kind-v1.test.mjs](quiet-kind-v1.test.mjs): one hand-built board per Phase B kind, and refusals for captures, king moves and safe boards; the pinned-attacker filter on one pinned and one free board.
