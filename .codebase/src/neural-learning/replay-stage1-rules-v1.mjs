// Stage 1 pass rules of the replay diary (design section 7.3), frozen in
// research/reports/replay-diary-stage1-2026-11-23/protocol.md before any run. Pure arithmetic on records.
// A record is { seed, arm, tests: { T0..T{n-1}, Delay, Rev: [{ mNorm, greedy }] } }; an item is correct when mNorm > 0.

export const TASK_ARMS = ['informative', 'absent', 'shuffled', 'disabled'];
export const CONTROLS = ['nooldreplays', 'filler', 'nopulse', 'eventshuffle', 'moved'];
export const ARMS = [...TASK_ARMS, 'diary', 'nodiary', ...CONTROLS, 'feedbackcut'];

// Every file whose hash a stage 1 run pins; the runner and the auditor share this one list.
export const PIN_PATHS = ['.cache/full.npz', '.cache/flywire-annotations-v2.1.0.tsv',
  '.codebase/src/chess-input/eyes-v1.mjs', '.codebase/src/chess-input/eyes-v1-pictures.json',
  '.codebase/src/neural-learning/neuron-reader.mjs', '.codebase/src/neural-learning/neuron-reader-cells.json',
  '.codebase/src/neural-learning/local-cubic-reservoir-memory.mjs', '.codebase/src/neural-learning/local-reservoir-memory.mjs',
  '.codebase/src/neural-learning/local-gated-memory.mjs', '.codebase/src/neural-learning/local-supralinear-reservoir-memory.mjs',
  '.codebase/src/neural-learning/memory-assay-rule-prediction-scaled.mjs', '.codebase/src/neural-learning/memory-assay-fixture.mjs',
  '.codebase/src/neural-learning/mushroom-body.mjs', '.codebase/src/supervised-baselines/trainer.mjs',
  '.codebase/src/runtime/sparse-accumulator.mjs', '.codebase/src/runtime/graph.mjs',
  'research/reports/memory-retention-continuation-2026-11-01/cubic-exit-spec.md',
  '.codebase/scripts/neural-learning/run-eye-graph-memory-cubic.mjs',
  '.codebase/src/neural-learning/replay-diary-v1.mjs', '.codebase/src/neural-learning/replay-arms-v1.mjs', 'package-lock.json',
  '.codebase/scripts/neural-learning/run-replay-diary-cubic-v1.mjs', '.codebase/src/neural-learning/replay-stage1-rules-v1.mjs',
  '.codebase/scripts/neural-learning/audit-replay-diary-v1.mjs', '.codebase/scripts/neural-learning/audit-eye-memory.mjs',
  'runs/memory-retention-2026-11-01/eye-graph-memory-cubic-v1-recovery1/records.jsonl', 'research/reports/replay-diary-stage1-2026-11-23/protocol.md'];

// The exact files one seed must leave: frames and test snapshots for every arm, plus the restore check in the first seed.
// The heap option must be given exactly once, as 256 MiB, and not through NODE_OPTIONS.
export const heapLaunchOk = (execArgv, nodeOptions = '') => JSON.stringify(execArgv.filter(x => x.includes('max-old-space-size'))) === JSON.stringify(['--max-old-space-size=256']) && !/max-old-space-size/.test(nodeOptions ?? '');

export function seedArtifacts(seed, n, first) {
  const tests = [...Array.from({ length: n }, (_, j) => `T${j}`), 'Delay', 'Rev'];
  const runs = [...ARMS, ...(first ? ['informative-restored'] : [])];
  return runs.flatMap(r => [`frames-${seed}-${r}.jsonl`, ...tests.map(t => `snapshot-${seed}-${r}-${t}.json`)]).sort();
}

const median = xs => { const s = [...xs].sort((p, q) => p - q), i = s.length >> 1; return s.length % 2 ? s[i] : (s[i - 1] + s[i]) / 2; };
const ratio = (n, d) => (d > 0 ? n / d : 0);
const m = (r, t, j) => {
  const x = r.tests[t][j];
  if (!Number.isFinite(x.mNorm) || x.greedy !== (x.mNorm > 0)) throw Error(`Bad test value ${r.seed}/${r.arm}/${t}/${j}`);
  return x.mNorm;
};
const range = (from, to) => Array.from({ length: to - from }, (_, i) => from + i);

// Tests after new learning, each with the items it judges and the margin each is compared with.
export function laterTests(n) {
  return [
    ...range(1, n).map(k => ({ name: `T${k}`, items: range(0, k), base: j => `T${j}` })),
    { name: 'Rev', items: range(1, n), base: () => 'Delay' },
  ];
}
const kept = (r, t) => t.items.filter(j => m(r, t.name, j) > 0).length;
const keptRatio = (r, t) => median(t.items.map(j => ratio(m(r, t.name, j), m(r, t.base(j), j))));

export function seedRules(byArm, n) {
  const D = byArm.diary, N = byArm.nooldreplays, last = `T${n - 1}`, tests = laterTests(n);
  const endTest = tests.find(t => t.name === last), revTest = tests.find(t => t.name === 'Rev');
  const rule1 = range(0, n).every(j => m(D, `T${j}`, j) > 0 && m(D, `T${j}`, j) >= 0.20);
  const rule2 = kept(D, endTest) === endTest.items.length && keptRatio(D, endTest) >= 0.5;
  const reversed = m(D, 'Rev', 0) > 0 && m(D, 'Rev', 0) >= 0.15;
  const rule3 = reversed && kept(D, revTest) === revTest.items.length && keptRatio(D, revTest) >= 0.8;
  const delayKept = r => range(0, n).filter(j => m(r, 'Delay', j) > 0).length;
  const rule4 = delayKept(D) >= delayKept(N);
  // Damage in the no-old-replays arm: among items that arm had learned (correct at the earlier test), one is lost or their
  // median ratio is below the mark, at the end of learning or after reversal. An item never learned cannot be forgotten.
  const loss = (r, t, mark) => {
    const learned = t.items.filter(j => m(r, t.base(j), j) > 0);
    return learned.length > 0 && (learned.some(j => m(r, t.name, j) <= 0) || median(learned.map(j => ratio(m(r, t.name, j), m(r, t.base(j), j)))) < mark);
  };
  const damaged = { [last]: loss(N, endTest, 0.5), Rev: loss(N, revTest, 0.8) };
  const fillerUninformative = tests.some(t => kept(byArm.filler, t) < kept(N, t));
  const judged = CONTROLS.filter(c => !(c === 'filler' && fillerUninformative));
  const atLeast = judged.every(c => tests.every(t => kept(D, t) >= kept(byArm[c], t)));
  // How each required win was won: by more items kept, or (same count) by a higher median ratio, which is relative retention only.
  const winBy = (c, t) => (!damaged[t.name] ? 'not required' : kept(D, t) > kept(byArm[c], t) ? 'count'
    : kept(D, t) === kept(byArm[c], t) && keptRatio(D, t) > keptRatio(byArm[c], t) ? 'ratio' : 'lost');
  const wins = Object.fromEntries(judged.map(c => [c, Object.fromEntries([endTest, revTest].map(t => [t.name, winBy(c, t)]))]));
  const beats = Object.values(wins).every(w => Object.values(w).every(x => x !== 'lost'));
  const rule5 = atLeast && beats;
  const perArm = Object.fromEntries(Object.entries(byArm).map(([arm, r]) => [arm, {
    kept: Object.fromEntries(tests.map(t => [t.name, kept(r, t)])),
    keptRatio: Object.fromEntries(tests.map(t => [t.name, keptRatio(r, t)])),
    delayKept: delayKept(r),
    delayRatio: median(range(0, n).map(j => ratio(m(r, 'Delay', j), m(r, last, j)))),
  }]));
  return { rule1, rule2, rule3, reversedItem: reversed, rule4, rule5, ruleParts: { atLeast, beats }, wins, damaged, fillerUninformative, perArm };
}

// Original cubic-exit marks R1-R4 (six-seed medians), applied to any arm's records.
export function originalMarks(rs, n) {
  const all = range(0, n), old = all.slice(0, n / 2), last = `T${n - 1}`;
  const share = (r, t, js) => js.filter(j => m(r, t, j) > 0).length / js.length;
  const own = all.map(j => ({ m: median(rs.map(r => m(r, `T${j}`, j))), g: rs.filter(r => m(r, `T${j}`, j) > 0).length / rs.length }));
  const r2 = { share: median(rs.map(r => share(r, last, old))), ratio: median(rs.map(r => median(old.map(j => ratio(m(r, last, j), m(r, `T${j}`, j)))))) };
  const r3 = { item: median(rs.map(r => m(r, 'Rev', 0))), greedy: rs.filter(r => m(r, 'Rev', 0) > 0).length / rs.length, others: median(rs.map(r => median(all.slice(1).map(j => ratio(m(r, 'Rev', j), m(r, 'Delay', j)))))) };
  const r4 = { share: median(rs.map(r => share(r, 'Delay', all))), ratio: median(rs.map(r => median(all.map(j => ratio(m(r, 'Delay', j), m(r, last, j)))))) };
  return {
    R1: { pass: own.every(x => x.m >= 0.2 && x.g >= 0.9), observed: own },
    R2: { pass: r2.share >= 0.9 && r2.ratio >= 0.5, observed: r2 },
    R3: { pass: r3.item >= 0.15 && r3.greedy >= 0.9 && r3.others >= 0.8, observed: r3 },
    R4: { pass: r4.share >= 0.9 && r4.ratio >= 0.7, observed: r4 },
  };
}

export function stage1Verdict(rows, seeds, n = 4) {
  const bySeed = Object.fromEntries(seeds.map(s => [s, Object.fromEntries(rows.filter(r => r.seed === s).map(r => [r.arm, r]))]));
  for (const r of rows) if (!seeds.includes(r.seed) || !ARMS.includes(r.arm)) throw Error(`Unexpected record ${r.seed}/${r.arm}`);
  if (new Set(rows.map(r => `${r.seed}/${r.arm}`)).size !== rows.length) throw Error('Duplicate record');
  const complete = seeds.every(s => ARMS.every(arm => bySeed[s][arm]));
  if (!complete) return { verdict: 'inconclusive: incomplete run', complete };
  const perSeed = Object.fromEntries(seeds.map(s => [s, seedRules(bySeed[s], n)]));
  const S = Object.values(perSeed), every = k => S.every(x => x[k]);
  const prerequisite = S.some(x => Object.values(x.damaged).some(Boolean));
  const passes = every('rule1') && every('rule2') && every('rule3') && every('rule4') && every('rule5');
  // The filler control must count in at least one damaged seed, or extra practice is not excluded.
  const fillerCounts = S.some(x => Object.values(x.damaged).some(Boolean) && !x.fillerUninformative);
  const verdict = !prerequisite ? 'cannot test: the no-old-replays arm showed no damage after new learning'
    : !every('rule1') ? 'uninterpretable: the diary arm did not acquire every item'
    : passes && !fillerCounts ? 'partial: rules 1-5 hold, but the filler control was uninformative in every damaged seed, so extra practice is not excluded'
    : passes ? 'pass'
    : every('rule2') && every('rule5') && !every('reversedItem') ? 'fail: the diary blocks correction (reversed item)'
    : 'fail';
  const marks = Object.fromEntries(ARMS.map(arm => [arm, originalMarks(seeds.map(s => bySeed[s][arm]), n)]));
  const ratioOnlyWins = S.flatMap(x => Object.values(x.wins).flatMap(w => Object.values(w))).filter(x => x === 'ratio').length;
  return { verdict, complete, prerequisite, fillerCounts, ratioOnlyWins, perSeed, originalMarksByArm: marks };
}
