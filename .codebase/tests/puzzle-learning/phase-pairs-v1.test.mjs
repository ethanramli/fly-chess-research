import assert from 'node:assert/strict';
import test from 'node:test';
import { Chess } from 'chess.js';
import { findPair, losesEnPassant, SETS } from '../../src/puzzle-learning/phase-pairs-v1.mjs';
import { certifyLandingSquare } from '../../src/search-and-feedback/landing-square-certificate.mjs';

const random = () => 0.5;
const facts = (fen, move) => certifyLandingSquare(new Chess(fen), move).certificate;
// White's rook takes the pawn on d5. Black's knight on f6 is the only piece that can take back.
const LOSSY = '5k2/8/5n2/3p4/8/8/8/3RK3 w - - 0 1';

test('a pin pair keeps the same single attacker and changes only its pin', () => {
  const pair = findPair({ fen: LOSSY, move: 'd1d5', set: 'c-pin', random });
  const good = facts(pair.good.fen, 'd1d5'), bad = facts(pair.bad.fen, 'd1d5');
  assert.deepEqual(good.attackers, bad.attackers);
  assert.equal(good.attackers.length, 1);
  assert.deepEqual(good.pinnedAttackers, good.attackers);
  assert.deepEqual(bad.pinnedAttackers, []);
});

test('a pair that would widen a full piece-count gap is skipped', () => {
  // This board can only gain a pin by adding a white piece, so a full gap leaves no pair.
  assert.equal(findPair({ fen: LOSSY, move: 'd1d5', set: 'c-pin', random, tally: [2, 0, 0, 0] }), null);
});

test('a double push that can be taken en passant is refused', () => {
  const fen = '4k3/8/8/8/3p4/8/4P3/4K3 w - - 0 1';
  assert.equal(losesEnPassant(fen, 'e2e4'), true);
  assert.equal(losesEnPassant(fen, 'e2e3'), false);
  assert.equal(findPair({ fen, move: 'e2e4', set: 'quiet', random }), null);
});

test('every set names a task that makeTwinPair knows', () => {
  for (const set of Object.values(SETS)) assert.ok(['capture', 'landing', 'combined'].includes(set.task));
});
