import assert from 'node:assert/strict';
import test from 'node:test';
import { grade } from '../../scripts/reasoning/grade_phases.mjs';

const first = n => Array.from({ length: 60 }, (_, i) => i < n);
const c1 = (full, other) => ({
  phase: 'C1', wiring: 'fly', memory: 'm', seed: 37, twins_with_equal_input: 0, kinds: Array(60).fill(null),
  groups: Array.from({ length: 60 }, (_, i) => (i % 2 ? 'pin' : 'recapture')), games: Array.from({ length: 60 }, (_, i) => `g${i}`),
  arms: { full: { right: first(full), retention: { a: 1, b: 0.95 } }, 'fixed-sum': { right: first(other) }, 'exact-recall': { right: first(0), repeated_inputs: 0 } },
});

test('a clear lead passes and a five-pair lead does not', () => {
  assert.equal(grade(c1(50, 38)).pass, true);
  const close = grade(c1(50, 45));
  assert.equal(close.pass, false);
  assert.equal(close.rules.margins, false);
});

test('a phase fails on one weak group, lost retention or a repeated input', () => {
  const weak = c1(50, 30); weak.groups = Array.from({ length: 60 }, (_, i) => (i < 30 ? 'pin' : 'recapture'));
  assert.equal(grade(weak).rules.groups, false);
  const lost = c1(50, 30); lost.arms.full.retention.b = 0.85;
  assert.equal(grade(lost).rules.retention, false);
  const repeat = c1(50, 30); repeat.arms['exact-recall'].repeated_inputs = 1;
  assert.equal(grade(repeat).rules.inputs, false);
});

test('Phase B needs 22 of 30 pairs of the new kinds', () => {
  const b = c1(50, 30); b.phase = 'B'; b.kinds = Array.from({ length: 60 }, (_, i) => (i < 30 ? 'ordinary' : 'pawn-only')); b.arms.full.phase_a_pairs = [200, 190];
  const g = grade(b);
  assert.deepEqual(g.groups, { ordinary: 30, 'new kinds': 20 });
  assert.equal(g.rules.groups, false);
  assert.equal(g.rules.retention, true);
});
