import assert from 'node:assert/strict';
import test from 'node:test';
import { geometry, hitters, parseBoard, possibleMaterial } from '../../src/search-and-feedback/board-geometry.mjs';

test('sliding attackers stop at the first piece', () => {
  const board = parseBoard('4k3/8/8/3r4/3p4/8/3N4/4K3 w - - 0 1');
  assert.deepEqual(hitters(board, 'd2', false), []);
  assert.deepEqual(hitters(board, 'd4', false), ['d5']);
});

test('a pinned attacker is listed as pinned and not as a capturer', () => {
  // Black knight e5 hits d3 but is pinned to e8 by the rook on e1.
  const facts = geometry('4k3/8/8/4n3/8/3B4/8/K3R3 b - - 0 1')('d3');
  assert.deepEqual(facts.attackers, ['e5']);
  assert.deepEqual(facts.capturers, []);
  assert.deepEqual(facts.pinned, ['e5']);
});

test('a king cannot capture a protected piece', () => {
  const facts = geometry('4k3/4Q3/8/8/8/8/4R3/K7 b - - 0 1')('e7');
  assert.deepEqual(facts.attackers, ['e8']);
  assert.deepEqual(facts.capturers, []);
  assert.equal(facts.inCheck, true);
});

test('extra pieces need missing pawns', () => {
  assert.ok(possibleMaterial('rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1'));
  assert.ok(possibleMaterial('rnbqkbnr/ppppppp1/8/8/8/8/PPPPPPPP/RNBQKBNq w kq - 0 1'));
  // A real pair that the generator accepted before this rule: eight black pawns and three black rooks.
  assert.ok(!possibleMaterial('rnbqkbnr/pp2pppp/2p5/8/r3p3/2N2N2/PPPP1PPP/R1BQKB1R w KQkq - 0 4'));
});
