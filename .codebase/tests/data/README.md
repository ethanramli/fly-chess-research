# Puzzle data tests

These tests check data boundaries, not chess learning.

- [Old-game exclusion test](verify-old-game-exclusion.test.mjs): checks that restart inputs exclude the old game set.
- [audit-landing-checker.test.mjs](audit-landing-checker.test.mjs): checks blocked lines, pinned attackers, protected pieces and impossible piece counts on small boards.
- [label-phase-trials.test.mjs](label-phase-trials.test.mjs): checks that each move teaches only its own idea and that mixed moves teach none.

The synthetic-family audit test was removed with the unregistered audit script it exercised. Data files remain unchanged.
