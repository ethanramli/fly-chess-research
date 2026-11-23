import test from 'node:test';
import assert from 'node:assert/strict';
import { ARMS, stage1Verdict, seedRules } from '../../src/neural-learning/replay-stage1-rules-v1.mjs';

// Margins per test for 4 items; good is the item's correct side, so positive = correct.
const t = xs => xs.map(mNorm => ({ mNorm, greedy: mNorm > 0 }));
const healthy = { T0: t([.4, 0, 0, 0]), T1: t([.4, .4, 0, 0]), T2: t([.4, .4, .4, 0]), T3: t([.4, .4, .4, .4]), Delay: t([.3, .3, .3, .3]), Rev: t([.3, .3, .3, .3]) };
const damaged = { ...healthy, Rev: t([.3, .3, -.05, .3]) }; // one unrelated item lost after reversal
const record = (seed, arm, tests) => ({ seed, arm, tests: structuredClone(tests) });
const run = (seeds, override = {}) => seeds.flatMap(s => ARMS.map(arm => record(s, arm, override[arm] ?? (arm === 'diary' ? healthy : damaged))));

test('diary that keeps everything while every control loses an item passes', () => {
  const v = stage1Verdict(run([1, 2]), [1, 2]);
  assert.equal(v.verdict, 'pass');
  assert.equal(v.prerequisite, true);
});

test('missing arm makes the stage inconclusive, not failed', () => {
  const rows = run([1]).filter(r => r.arm !== 'moved');
  assert.match(stage1Verdict(rows, [1]).verdict, /^inconclusive/);
});

test('no damage in the no-old-replays arm means the stage cannot test the diary', () => {
  const v = stage1Verdict(run([1], { nooldreplays: healthy }), [1]);
  assert.match(v.verdict, /^cannot test/);
});

test('a margin exactly on 0.20 acquires; just below does not', () => {
  const at = { ...healthy, T0: t([.2, 0, 0, 0]) };
  assert.equal(seedRules(Object.fromEntries(ARMS.map(a => [a, record(1, a, a === 'diary' ? at : damaged)])), 4).rule1, true);
  const below = { ...healthy, T0: t([.19999, 0, 0, 0]) };
  assert.match(stage1Verdict(run([1], { diary: below }), [1]).verdict, /^uninterpretable/);
});

test('a control that matches the diary where the no-old-replays arm was damaged fails rule 5', () => {
  const v = stage1Verdict(run([1], { moved: healthy }), [1]);
  assert.equal(v.perSeed[1].rule5, false);
  assert.equal(v.verdict, 'fail');
});

test('equal kept counts are broken by the higher median ratio', () => {
  const weaker = { ...healthy, Rev: t([.3, .2, .2, .2]) }; // all kept, ratio .667 < diary's 1
  const v = stage1Verdict(run([1], Object.fromEntries(['filler', 'nopulse', 'eventshuffle', 'moved'].map(a => [a, weaker]))), [1]);
  assert.equal(v.perSeed[1].rule5, true);
});

test('filler that keeps fewer items than no-old-replays is set aside for that seed', () => {
  const worse = { ...damaged, T1: t([-.1, .4, 0, 0]) };
  const v = stage1Verdict(run([1, 2], { filler: worse }), [1, 2]);
  assert.equal(v.perSeed[1].fillerUninformative, true);
  // Set aside in every damaged seed: extra practice is not excluded, so the stage cannot pass.
  assert.match(v.verdict, /^partial/);
  const rows = run([1, 2]).map(r => (r.seed === 1 && r.arm === 'filler' ? { ...r, tests: structuredClone(worse) } : r));
  assert.equal(stage1Verdict(rows, [1, 2]).verdict, 'pass');
});

test('an item the no-old-replays arm never learned does not count as forgotten', () => {
  const neverLearned = { ...healthy, T1: t([.4, -.1, 0, 0]), T2: t([.4, -.1, .4, 0]), T3: t([.4, -.1, .4, .4]), Delay: t([.3, .3, .3, .3]) };
  const v = stage1Verdict(run([1], { nooldreplays: neverLearned }), [1]);
  assert.equal(v.perSeed[1].damaged.T3, false);
  assert.match(v.verdict, /^cannot test/);
});

test('a win by median ratio alone is counted and labelled', () => {
  const sameCount = { ...damaged, Rev: t([.3, .3, .3, .3]), T3: t([.4, .4, .4, .4]) };
  const lowerRatio = { ...sameCount, Rev: t([.3, .2, .2, .2]) };
  const v = stage1Verdict(run([1], { nopulse: lowerRatio }), [1]);
  assert.equal(v.perSeed[1].wins.nopulse.Rev, 'ratio');
  assert.equal(v.ratioOnlyWins, 1);
});

test('diary that keeps old items but fails the reversed item is reported as blocking correction', () => {
  const stuck = { ...healthy, Rev: t([-.1, .3, .3, .3]) };
  assert.match(stage1Verdict(run([1], { diary: stuck }), [1]).verdict, /blocks correction/);
});

test('rule 4: the diary may not keep fewer items over the delay than no-old-replays', () => {
  const v = stage1Verdict(run([1], { diary: { ...healthy, Delay: t([.3, .3, .3, -.01]) } }), [1]);
  assert.equal(v.perSeed[1].rule4, false);
});
