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

test('pin practice can move a piece, so a full piece-count gap still leaves a pair', () => {
  // The rook on d5 is hit by the knight on f6. White's bishop can move onto the line to the king on h8 and pin that knight.
  const pair = findPair({ fen: '7k/8/5n2/8/8/8/3R3B/4K3 w - - 0 1', move: 'd2d5', set: 'idea-2', random, tally: [2, -2, 0, 0] });
  assert.ok(pair.edit.from);
  assert.ok(pair.delta.every(d => d === 0));
  assert.deepEqual(facts(pair.good.fen, 'd2d5').pinnedAttackers, ['f6']);
  assert.deepEqual(facts(pair.bad.fen, 'd2d5').pinnedAttackers, []);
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

test('a king-only pair changes only whether the moved piece is protected', () => {
  // The rook lands beside the black king and nothing protects it.
  const pair = findPair({ fen: '8/8/8/1k6/8/8/8/R3K3 w - - 0 1', move: 'a1a4', set: 'quiet', random, attacked: true });
  const good = facts(pair.good.fen, 'a1a4'), bad = facts(pair.bad.fen, 'a1a4');
  assert.equal(pair.quietKind, 'king-only');
  assert.equal(pair.edit.kind, 'guard');
  assert.deepEqual([good.attackers, bad.attackers], [['b5'], ['b5']]);
  assert.deepEqual([good.inCheckAfter, bad.inCheckAfter], [false, false]);
});

test('an attacked piece that is safe only by check is refused', () => {
  const twin = (attackers, inCheckAfter) => ({ attackers, inCheckAfter, pinnedAttackers: [], capturedValue: 1, moverValue: 5, capture: true });
  for (const set of ['quiet', 'idea-1']) {
    assert.equal(SETS[set].pair(twin(['b5'], true), twin(['b5', 'c6'], false)), false);
    assert.equal(SETS[set].pair(twin([], true), twin(['b5'], false)), true);
    assert.equal(SETS[set].pair(twin(['b5'], false), twin(['b5', 'c6'], false)), true);
  }
});

test('wants gives only the kinds that are still needed, and the kind found by geometry matches the certified one', () => {
  // The knight's move to d4 is safe here. Many different edits make it unsafe, one for each kind of attacker.
  const at = { fen: '4k3/8/8/8/8/5N2/8/4K3 w - - 0 1', move: 'f3d4', set: 'quiet', random };
  for (const kind of ['pawn-only', 'knight-only', 'open-line', 'unblocked'])
    assert.equal(findPair({ ...at, wants: k => k === kind })?.quietKind, kind === 'unblocked' ? undefined : kind);
  assert.equal(findPair({ ...at, wants: () => false }), null);
  // The game board is the bad one here: only the king can take.
  const king = { fen: '8/8/8/1k6/8/8/8/R3K3 w - - 0 1', move: 'a1a4', set: 'quiet', random };
  assert.equal(findPair({ ...king, wants: k => k === 'king-only' }).quietKind, 'king-only');
  assert.equal(findPair({ ...king, wants: k => k !== 'king-only' }), null);
});

test('an ordinary pair moves one piece, so both boards hold the same pieces', () => {
  // The bishop on d5 blocks the rook's line to d4. Moving it to a square that also hits d4 gives two capturers.
  const pair = findPair({ fen: '3rk3/8/8/3b4/8/5N2/8/4K3 w - - 0 1', move: 'f3d4', set: 'quiet', random, wants: k => k === 'ordinary' });
  const pieces = fen => [...fen.split(' ')[0].replace(/[\d/]/g, '')].sort().join('');
  assert.equal(pair.quietKind, 'ordinary');
  assert.ok(pair.edit.from);
  assert.equal(pieces(pair.good.fen), pieces(pair.bad.fen));
  assert.ok(pair.delta.every(d => d === 0));
  assert.equal(facts(pair.good.fen, 'f3d4').attackers.length, 0);
  assert.ok(facts(pair.bad.fen, 'f3d4').attackers.length >= 2);
});

test('attacked skips a move to a square nobody attacks', () => {
  const at = { fen: '4k3/8/8/8/8/8/8/R3K3 w - - 0 1', move: 'a1a4', set: 'quiet', random };
  assert.ok(findPair(at));
  assert.equal(findPair({ ...at, attacked: true }), null);
});
