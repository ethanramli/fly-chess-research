import assert from 'node:assert/strict';
import test from 'node:test';
import { Chess } from 'chess.js';
import { certifyLandingSquare } from '../../src/search-and-feedback/landing-square-certificate.mjs';
import { trainingSets } from '../../scripts/data/label-phase-trials.mjs';

const sets = (fen, move) => trainingSets(certifyLandingSquare(new Chess(fen), move).certificate);

test('quiet moves teach safety only when nobody or at least two pieces attack; one attacker teaches the pin idea', () => {
  assert.deepEqual(sets('4k3/8/8/8/8/8/8/R3K3 w - - 0 1', 'a1a4'), { quiet: true });
  assert.deepEqual(sets('4k3/8/8/1p6/8/8/8/R3K3 w - - 0 1', 'a1a4'), { 'idea-2': false });
  assert.deepEqual(sets('4k3/8/8/1pn5/8/8/8/R3K3 w - - 0 1', 'a1a4'), { quiet: false });
});

test('the king-only kind of the Phase B test is never taught, safe or unsafe', () => {
  assert.deepEqual(sets('8/8/8/1k6/8/8/8/R3K3 w - - 0 1', 'a1a4').quiet, undefined);
  assert.deepEqual(sets('8/8/8/1k6/8/1P6/8/R3K3 w - - 0 1', 'a1a4').quiet, undefined);
});

test('a pinned only attacker teaches idea 2 and nothing else', () => {
  assert.deepEqual(sets('4k3/8/4n3/8/8/8/4R3/3RK3 w - - 0 1', 'd1d4'), { 'idea-2': true });
});

test('captures teach idea 1 when they would lose material, and idea 3 when they can be recaptured', () => {
  assert.deepEqual(sets('4k3/8/8/8/p7/8/8/R3K3 w - - 0 1', 'a1a4'), { 'idea-1': true });
  assert.deepEqual(sets('4k3/8/8/1p6/p7/8/8/R3K3 w - - 0 1', 'a1a4'), { 'idea-1': false, 'idea-3': false });
  assert.deepEqual(sets('4k3/8/8/1p6/r7/8/8/R3K3 w - - 0 1', 'a1a4'), { 'idea-3': true });
});

test('a capture attacked by a pinned piece mixes two ideas and is never taught', () => {
  assert.deepEqual(sets('4k3/8/4n3/8/3p4/8/4R3/3RK3 w - - 0 1', 'd1d4'), {});
});

test('a capture that is safe only by check teaches nothing', () => {
  const c = { capture: true, recaptures: [], pinnedAttackers: [], attackers: ['c8'], inCheckAfter: true, capturedValue: 1, moverValue: 5 };
  assert.deepEqual(trainingSets(c), {});
  assert.deepEqual(trainingSets({ ...c, attackers: [] }), { 'idea-1': true });
});
