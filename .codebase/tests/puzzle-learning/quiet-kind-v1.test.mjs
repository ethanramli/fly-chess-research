import { test } from 'node:test';
import assert from 'node:assert/strict';
import { quietKind } from '../../src/puzzle-learning/quiet-kind-v1.mjs';

const pair = (bad, move) => ({ move, bad: { fen: bad }, good: { fen: bad } });

test('quietKind sorts each new kind and the ordinary kind', () => {
  assert.equal(quietKind(pair('4k3/8/8/4p3/8/1N6/8/4K3 w - - 0 1', 'b3d4')), 'pawn-only');
  assert.equal(quietKind(pair('4k3/8/8/5n2/8/1N6/8/4K3 w - - 0 1', 'b3d4')), 'knight-only');
  assert.equal(quietKind(pair('3rk3/8/8/8/8/1N6/8/4K3 w - - 0 1', 'b3d4')), 'open-line');
  assert.equal(quietKind(pair('4k3/8/8/8/r1R5/8/8/4K3 w - - 0 1', 'c4e4')), 'unblocked');
  assert.equal(quietKind(pair('8/8/8/4k3/8/1N6/8/4K3 w - - 0 1', 'b3d4')), 'king-only');
  assert.equal(quietKind(pair('4k3/8/8/4pn2/8/1N6/8/4K3 w - - 0 1', 'b3d4')), 'ordinary');
});

test('quietKind refuses captures, king moves and safe bad boards', () => {
  assert.throws(() => quietKind(pair('4k3/8/8/8/3p4/1N6/8/4K3 w - - 0 1', 'b3d4')), /not a quiet/);
  assert.throws(() => quietKind(pair('4k3/8/8/8/8/1N6/8/4K3 w - - 0 1', 'e1e2')));
  assert.throws(() => quietKind(pair('4k3/8/8/8/8/1N6/8/4K3 w - - 0 1', 'b3d4')));
});

test('hasPinnedAttacker finds a pinned attacker of the landing square', async () => {
  const { hasPinnedAttacker } = await import('../../src/puzzle-learning/quiet-kind-v1.mjs');
  assert.equal(hasPinnedAttacker(pair('4k3/8/2n5/8/B7/1N6/8/4K3 w - - 0 1', 'b3d4')), true);
  assert.equal(hasPinnedAttacker(pair('4k3/8/8/5n2/8/1N6/8/4K3 w - - 0 1', 'b3d4')), false);
});
