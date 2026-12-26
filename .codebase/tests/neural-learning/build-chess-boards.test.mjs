import { test } from 'node:test';
import assert from 'node:assert/strict';
import { dropRepeatBoards, newGameCheck } from '../../scripts/neural-learning/build-chess-boards.mjs';

test('dropRepeatBoards keeps the first position of each board and drops later repeats', () => {
  const a = { id: 'a', fen: 'k7/8/8/8/8/8/8/K7 w - - 0 1' };
  const b = { id: 'b', fen: 'k7/8/8/8/8/8/8/K7 b - - 0 1' };
  const c = { id: 'c', fen: '7k/8/8/8/8/8/8/7K w - - 0 1' };
  assert.deepEqual(dropRepeatBoards([a, b, c]), { kept: [a, c], dropped: [b] });
});

test('newGameCheck passes when no new game id is in a prior selection', () => {
  assert.equal(newGameCheck(['a1', 'b2'], ['c3', 'd4']), true);
});

test('newGameCheck throws and names the overlapping id', () => {
  assert.throws(() => newGameCheck(['a1', 'b2'], ['b2', 'c3']), /overlap prior selections: b2/);
});
