import test from 'node:test';
import assert from 'node:assert/strict';
import { measureInput, validateCutoffs } from '../../scripts/chess-input/input-pattern-metrics.mjs';

const cutoffs = { activeRate: 0, minSeparation: 0.7, maxActiveShare: 0.5,
  maxShortcutScore: 0.5, minCellScore: 1, minCellAdvantage: 0.5 };
function board(id, split, flip = false) {
  return { id, position: id, family: id, split,
    safe: { cells: [1, 0], raw: flip ? [0, 1] : [1, 0], pieces: 9 },
    unsafe: { cells: [0, 1], raw: flip ? [1, 0] : [0, 1], pieces: 9 } };
}

test('separates moves and beats the same probe on raw data without shortcut success', () => {
  const result = measureInput([board('fit', 'fit'), board('test', 'test', true)], cutoffs);
  assert.equal(result.pass, true);
  assert.deepEqual(result.checks.map(check => check.value), [Math.SQRT1_2, 0.5, 0.5, 1]);
  assert.deepEqual(result.scores.raw, { value: 0, wins: 0, ties: 0, total: 1 });
});

test('flags dense identical patterns, a piece-count shortcut, and raw collisions', () => {
  const fit = board('fit', 'fit'), held = board('test', 'test');
  fit.safe.pieces = held.safe.pieces = 10;
  held.safe.cells = held.unsafe.cells = [1, 1];
  held.safe.raw = held.unsafe.raw;
  const result = measureInput([fit, held], cutoffs);
  assert.equal(result.pass, false);
  assert.equal(result.rawCollisionOnTest, true);
  assert.deepEqual(result.checks.map(check => check.pass), [false, false, false, false]);
});

test('refuses a leaking board or family and leaves unset cutoffs rejected', () => {
  const fit = board('fit', 'fit'), held = board('test', 'test');
  assert.throws(() => measureInput([fit, { ...held, family: fit.family }], cutoffs), /Family crosses/);
  assert.throws(() => measureInput([fit, { ...held, position: fit.position }], cutoffs), /duplicate board position/);
  assert.throws(() => validateCutoffs({ ...cutoffs, minSeparation: null }), /Set the cutoff/);
});
