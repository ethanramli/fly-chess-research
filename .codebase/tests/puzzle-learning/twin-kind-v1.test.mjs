import { test } from 'node:test';
import assert from 'node:assert/strict';
import { KINDS, NEW_KINDS, between, twinKind } from '../../src/puzzle-learning/twin-kind-v1.mjs';

// Each fixture is a hand-checked position. Good and bad are the same FEN unless the edit matters.
const FIXTURES = {
  // White pawn e5 takes d6 en passant right after black plays d7-d5.
  enpassant: { move: 'e5d6', edit: { square: 'a8', piece: null },
    good: { fen: 'rnbqkbnr/ppp1pppp/8/3pP3/8/8/PPPP1PPP/RNBQKBNR w KQkq d6 0 3' },
    bad: { fen: 'rnbqkbnr/ppp1pppp/8/3pP3/8/8/PPPP1PPP/RNBQKBNR w KQkq d6 0 3' } },
  // Rook a1 takes bishop d1. Black pawn e2 can only recapture on d1, always promoting.
  'promotion-only': { move: 'a1d1', edit: { square: 'h8', piece: null },
    good: { fen: '4k3/8/8/8/8/8/4p3/R2bK3 w - - 0 1' }, bad: { fen: '4k3/8/8/8/8/8/4p3/R2bK3 w - - 0 1' } },
  // Bishop c3 takes knight b2 and checks the black king a1, which can only take back.
  'king-only': { move: 'c3b2', edit: { square: 'h8', piece: null },
    good: { fen: '7K/8/8/8/8/2B5/1n6/k7 w - - 0 1' }, bad: { fen: '7K/8/8/8/8/2B5/1n6/k7 w - - 0 1' } },
  // Rook d4 moves down and takes knight d1. Black rook d7 was hidden behind d4 and now recaptures.
  revealed: { move: 'd4d1', edit: { square: 'h8', piece: null },
    good: { fen: 'k7/3r4/8/8/3R4/8/8/3n3K w - - 0 1' }, bad: { fen: 'k7/3r4/8/8/3R4/8/8/3n3K w - - 0 1' } },
  // Rook h1 takes knight d1. Edit adds white knight c1 (bad) between black rook a1 and d1, so the recapture is blocked.
  blocked: { move: 'h1d1', edit: { square: 'c1', piece: { type: 'n', color: 'w' } },
    good: { fen: 'k7/8/8/8/8/7K/8/r2n3R w - - 0 1' }, bad: { fen: 'k7/8/8/8/8/7K/8/r1Nn3R w - - 0 1' } },
  // Knight e3 takes pawn d5 with no slider and no hidden line.
  familiar: { move: 'e3d5', edit: { square: 'a2', piece: null },
    good: { fen: 'k7/8/8/3p4/8/4N3/8/7K w - - 0 1' }, bad: { fen: 'k7/8/8/3p4/8/4N3/8/7K w - - 0 1' } },
};

test('KINDS lists six kinds and NEW_KINDS the five non-familiar ones', () => {
  assert.equal(KINDS.length, 6);
  assert.deepEqual(NEW_KINDS, ['enpassant', 'promotion-only', 'king-only', 'revealed', 'blocked']);
});

test('between gives strict squares on a slider line and null otherwise', () => {
  assert.deepEqual(between('r', 'a1', 'd1'), ['b1', 'c1']);
  assert.equal(between('b', 'a1', 'd1'), null);
  assert.equal(between('n', 'a1', 'c2'), null);
});

for (const [kind, fixture] of Object.entries(FIXTURES)) {
  test(`twinKind classifies the ${kind} fixture`, () => {
    assert.equal(twinKind(fixture), kind);
  });
}
