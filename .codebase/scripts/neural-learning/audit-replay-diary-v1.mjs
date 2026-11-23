// Independent audit of a replay diary stage 1 run (design sections 4 and 7.2; protocol in
// research/reports/replay-diary-stage1-2026-11-23/protocol.md). No graph execution. It replays every local update from
// its frame receipt, rebuilds every diary from its lesson receipts and checks it against the saved diary states,
// checks each yoked arm's trials, replays and their order against the diary arm's log, and requires the task's four
// original arms to reproduce the original cubic-exit records field by field.
// Not verified here (needs the graph): the Kenyon-cell activity in each frame, the test scores, the filler code's cells
// and the feedback cut's effect. The original arms' exact reproduction is the evidence that the graph path is intact.
import assert from 'node:assert/strict';
import { createHash } from 'node:crypto';
import { createReadStream, existsSync, readFileSync, writeFileSync } from 'node:fs';
import { createInterface } from 'node:readline';
import { parseArgs } from 'node:util';
import { replayFrame } from './audit-eye-memory.mjs';
import { ReplayDiary, Stream, hashStimulus } from '../../src/neural-learning/replay-diary-v1.mjs';
import { planArm } from '../../src/neural-learning/replay-arms-v1.mjs';
import { ARMS, CONTROLS, PIN_PATHS, TASK_ARMS, heapLaunchOk, seedArtifacts, stage1Verdict } from '../../src/neural-learning/replay-stage1-rules-v1.mjs';

const { values: a } = parseArgs({ options: { run: { type: 'string' }, original: { type: 'string' }, out: { type: 'string' }, dry: { type: 'boolean' } } });
assert(a.run && a.original && a.out && !existsSync(a.out), 'Require --run DIR --original ORIGINAL_RUN --out NEW_FILE [--dry]');
const FULL_SEEDS = [4101, 4102, 4103, 4104, 4105, 4106];
const FULL_SETTINGS = { seeds: '6', first: '4101', items: '4', delaySteps: '400' };
const LIMITS = { heapMiB: 256, rssMiB: 2048, freeMiB: 256, cpuDuty: 0.5, wallSeconds: 50400 };
const sha = x => createHash('sha256').update(x).digest('hex');
const stateHash = s => { const h = createHash('sha256'); for (const k of ['gains', 'traces', 'states']) h.update(Buffer.from(Float64Array.from(s[k]).buffer)); return h.update(JSON.stringify([s.time, s.pulses])).digest('hex'); };
const rngFor = seed => () => { let t = seed += 0x6D2B79F5; t = Math.imul(t ^ t >>> 15, t | 1); t ^= t + Math.imul(t ^ t >>> 7, t | 61); return ((t ^ t >>> 14) >>> 0) / 4294967296; };
const ARM_KEY = { informative: 0x11, absent: 0x22, shuffled: 0x33, disabled: 0x44, diary: 0x55 };
const scaleOf = (valence, now) => (valence ? Math.max(0, Math.min(1, (1.2 - (valence === 'reward' ? 1 : -1) * now) / 2.4)) : 0);
const levelOf = (valence, scale) => 0.75 + (valence === 'reward' ? 0.75 : valence === 'punish' ? -0.75 : 0) * scale;

// Missing evidence is reported before anything else is parsed.
const incomplete = why => { writeFileSync(a.out, JSON.stringify({ run: a.run, status: 'audit-incomplete', verdict: { verdict: 'inconclusive: incomplete run' }, why }, null, 1) + '\n', { flag: 'wx' }); console.log(JSON.stringify({ status: 'audit-incomplete', why })); process.exit(1); };
if (!existsSync(`${a.run}/manifest.json`)) incomplete('no manifest');
const manifest = JSON.parse(readFileSync(`${a.run}/manifest.json`, 'utf8'));
if (manifest.status !== 'complete') incomplete(`manifest status ${manifest.status}`);
if (!existsSync(`${a.run}/records.jsonl`) || !readFileSync(`${a.run}/records.jsonl`, 'utf8').trim()) incomplete('no records');
// Run identity: the exact pin inventory, unchanged; the fixed launch settings and limits, kept.
assert.deepEqual(Object.keys(manifest.pins).sort(), [...PIN_PATHS].sort(), 'Pin inventory differs from the frozen list');
for (const [p, h] of Object.entries(manifest.pins)) assert.equal(sha(readFileSync(p)), h, `Pin changed: ${p}`);
assert.deepEqual(manifest.limits, LIMITS, 'Limits differ from the protocol');
assert(heapLaunchOk(manifest.execArgv, manifest.nodeOptions), 'Heap launch option missing or conflicting');
assert(manifest.invocationMaxRssMiB <= LIMITS.rssMiB, 'RSS limit exceeded');
assert(manifest.invocationWall <= LIMITS.wallSeconds, 'Wall limit exceeded');
const full = JSON.stringify(manifest.settings) === JSON.stringify(FULL_SETTINGS);
const dryRun = JSON.stringify(manifest.settings) === JSON.stringify({ ...FULL_SETTINGS, seeds: '1' });
const n = Number(manifest.settings.items), delaySteps = Number(manifest.settings.delaySteps);
const seeds = Array.from({ length: Number(manifest.settings.seeds) }, (_, i) => Number(manifest.settings.first) + i);
const rows = readFileSync(`${a.run}/records.jsonl`, 'utf8').trim().split('\n').map(JSON.parse);
const original = readFileSync(`${a.original}/records.jsonl`, 'utf8').trim().split('\n').map(JSON.parse);
assert.equal(sha(readFileSync(`${a.original}/records.jsonl`)), manifest.pins['runs/memory-retention-2026-11-01/eye-graph-memory-cubic-v1-recovery1/records.jsonl'], 'Original records are not the pinned ones');
const rec = (seed, arm) => rows.find(r => r.seed === seed && r.arm === arm);
const report = { run: a.run, manifestSha256: sha(readFileSync(`${a.run}/manifest.json`)), seeds, designation: full && !a.dry ? 'full' : dryRun ? 'dry run' : 'smoke (reduced settings)', arms: {}, notChecked: [] };
const missing = seeds.flatMap(s => ARMS.filter(arm => !rec(s, arm)).map(arm => `${s}/${arm}`));
if (missing.length || rows.length !== seeds.length * ARMS.length) incomplete(`missing records: ${missing.join(', ')}`);

// Read one arm's receipts. Returns its tokens (trials, lessons, replays, tests in order), with every local update replayed.
async function readArm(seed, arm, file, record) {
  let start, state, rng, frames = 0, trials = 0, ended = false, lastChange = null, restored = false;
  const tokens = [], tests = {}, trialList = [], valences = {}, frameRoles = [], roles = [], seq = [];
  for await (const line of createInterface({ input: createReadStream(file), crlfDelay: Infinity })) {
    const r = JSON.parse(line);
    assert(!ended, 'Data after end');
    if (r.kind === 'start') {
      assert(!start); start = r; state = structuredClone(r.initial); assert.equal(stateHash(state), r.localHash);
      assert(state.gains.every(v => v === 1) && state.traces.every(v => v === 0) && state.time === 0 && state.pulses === 0);
      rng = rngFor((seed ^ (ARM_KEY[arm] ?? 0)) >>> 0);
      continue;
    }
    assert(start, 'Missing start');
    if (r.kind === 'frame') {
      assert.equal(r.frame, frames++);
      seq.push('F');
      frameRoles.push([r.context.phase, r.context.phase === 'Delay' ? r.context.step : r.context.trial, r.context.phase === 'Delay' ? 'delay' : r.context.step, r.dt]);
      const g0 = [...state.gains]; replayFrame(state, start.config, start.mapping, r);
      let changed = 0, absChange = 0; state.gains.forEach((g, i) => { if (g !== g0[i]) { changed++; absChange += Math.abs(g - g0[i]); } });
      lastChange = { frame: r.frame, changed, absChange };
    } else if (r.kind === 'trial') {
      trials++; assert.equal(r.context.trial, trials); assert.equal(r.good, r.context.phase === 'REV' ? 1 : 0); seq.push('trial');
      assert.equal(r.context.phase, blockOfTrial(trials), 'Trial phase does not match its trial index');
      assert.equal(r.unknown, trials % 8 === 0, 'Unknown flag');
      if (ARM_KEY[arm] !== undefined) assert.equal(r.choice, rng() < 1 / (1 + Math.exp((r.scores[1] - r.scores[0]) / 0.1)) ? 0 : 1);
      const item = start.items[r.context.item], cert = r.certificate;
      assert.equal(cert.criterion, 'assigned-action-association-v1'); assert.equal(cert.fen, item.fen); assert.deepEqual(cert.moves, item.moves);
      assert.equal(cert.chosenMove, item.moves[r.choice]); assert.equal(cert.goodMove, item.moves[r.good]); assert.equal(cert.known, !r.unknown);
      if (r.unknown || ['absent', 'disabled'].includes(arm)) assert.equal(r.valence, null);
      else if (['informative', 'diary'].includes(arm)) assert.equal(r.valence, r.choice === r.good ? 'reward' : 'punish');
      else assert(['reward', 'punish'].includes(r.valence));
      assert.equal(r.scale, scaleOf(r.valence, r.now)); assert.equal(r.level, levelOf(r.valence, r.scale));
      if (r.valence) (valences[r.context.phase] ??= []).push(r.valence);
      const tr = { item: r.context.item, choice: r.choice, unknown: r.unknown, valence: r.valence };
      trialList.push(tr); tokens.push({ t: 'trial', ...tr });
      roles.push(...[['choice', 1], ['choice', 4], ['choice', 1], ['choice', 4], ['chosen', 1], ['feedback', 1], ['feedback', 4]].map(([step, dt]) => [r.context.phase, trials, step, dt]));
    } else if (r.kind === 'lesson') {
      assert.equal(arm, 'diary'); assert.equal(sha(JSON.stringify(r.receipt)), r.receiptHash, 'Receipt hash'); seq.push('lesson');
      assert.equal(r.receipt.block, blockOfTrial(r.receipt.trial), 'Receipt block does not match its trial index');
      const last = trialList.at(-1), item = start.items[last.item];
      assert.equal(r.receipt.trial, trials); assert.equal(r.receipt.valence, last.valence);
      assert.equal(r.receipt.stimulusHash, hashStimulus(item.images[last.choice]), 'Receipt stimulus');
      tokens.push({ t: 'lesson', receipt: r.receipt, receiptHash: r.receiptHash });
    } else if (r.kind === 'replay') {
      seq.push(r.action === 'skip' ? 'skip' : 'replay');
      if (r.action !== 'skip') {
        assert(arm !== 'disabled'); assert.equal(r.context.step, 'replay');
        roles.push([r.context.phase, r.context.trial, 'replay', 1]);
        assert.equal(r.frame, lastChange.frame, 'Replay is not bound to its teaching frame');
        assert.equal(r.changed, lastChange.changed); assert(Math.abs(r.absChange - lastChange.absChange) <= 1e-12);
      }
      if (r.action === 'replay') { assert.equal(r.scale, scaleOf(r.valence, r.now)); assert.equal(r.level, levelOf(r.valence, r.scale)); }
      else if (r.action === 'filler') assert.equal(r.level, r.valence === 'reward' ? 1.5 : 0);
      tokens.push({ t: 'replay', action: r.action, ref: r.ref ?? null, valence: r.valence ?? null, cut: !!r.cut, lessonIndex: r.lessonIndex ?? null });
    } else if (r.kind === 'test') {
      seq.push('test');
      if (r.name === 'Delay') for (let d = 0; d < delaySteps; d++) roles.push(['Delay', d, 'delay', 4]);
      assert.equal(r.localHash, stateHash(state)); tests[r.name] = r.results;
      const suffix = file.slice(file.lastIndexOf('frames-') + 7, -6), saved = JSON.parse(readFileSync(`${a.run}/snapshot-${suffix}-${r.name}.json`, 'utf8'));
      assert.equal(stateHash(saved.snapshot), r.localHash); assert.deepEqual(saved.tests, r.results);
      assert.equal(saved.diary ? sha(saved.diary) : null, r.diarySha256 ?? null, 'Saved diary differs from its receipt');
      tokens.push({ t: 'test', name: r.name, hash: r.localHash, diarySha256: r.diarySha256 ?? null });
    } else if (r.kind === 'fresh-restore') { seq.push('restore'); assert.equal(r.after, r.before); assert.equal(r.before, stateHash(state)); restored = true; }
    else if (r.kind === 'end') { assert.equal(r.frames, frames); assert.equal(r.finalState, stateHash(state)); ended = true; }
    else assert.fail(`Unknown receipt ${r.kind}`);
  }
  assert(ended, 'Missing end'); assert.equal(trials, 24 * (n + 1));
  const teaching = tokens.filter(x => x.t === 'replay' && x.action !== 'skip').length;
  assert.equal(frames, arm === 'disabled' ? 0 : trials * 7 + teaching + delaySteps, 'Frame count');
  // Every frame has the role, phase, trial (or delay step) and time step its place in the schedule requires.
  if (arm !== 'disabled') assert.deepEqual(frameRoles, roles, 'Frame roles differ from the schedule');
  // Where frames sit among receipts: 5 frames before each trial receipt and 2 after it, one before each teaching replay,
  // the delay frames just before the Delay test, none before a test otherwise. So a snapshot cannot be taken early.
  const F = arm === 'disabled' ? 0 : 1, want = [];
  for (const k of seq.filter(x => x !== 'F')) {
    if (k === 'trial') want.push(...Array(5 * F).fill('F'), 'trial', ...Array(2 * F).fill('F'));
    else if (k === 'replay') want.push(...Array(F).fill('F'), 'replay');
    else if (k === 'test' && want.filter(x => x === 'test').length === n) want.push(...Array(delaySteps * F).fill('F'), 'test');
    else want.push(k);
  }
  assert.deepEqual(seq, want, 'Frames and receipts are out of order');
  if (record) { assert.deepEqual(tests, record.tests); assert.equal(stateHash(state), record.finalLocalState); assert.equal(frames, record.frames); }
  return { start, tokens, tests, trialList, valences, frames, restored, finalState: stateHash(state) };
}

const blockOfTrial = t => { const b = Math.floor((t - 1) / 24); return b < n ? `B${b}` : 'REV'; };
const refOf = (items, code) => { const s = JSON.stringify(code); for (const [j, x] of items.entries()) for (const [k, c] of x.images.entries()) if (JSON.stringify(c) === s) return [j, k]; assert.fail('Stimulus is not a lesson image'); };

// Expected token order. A lesson's replay runs before the next known trial, or after the block's test if none follows.
function schedule(trials, perLesson, afterTest, testExtra = () => ({})) {
  const out = []; let pending = null;
  trials.forEach(tr => {
    if (!tr.unknown && pending) { out.push(pending); pending = null; }
    out.push({ t: 'trial', item: tr.item, choice: tr.choice, unknown: tr.unknown, valence: tr.valence });
    if (tr.valence) { const x = perLesson(tr); out.push(...x.now); pending = x.replay; }
    if (!tr.endOfBlock) return;
    out.push({ t: 'test', name: tr.block < n ? `T${tr.block}` : 'Rev', ...testExtra() });
    if (pending) { out.push(pending); pending = null; }
    if (tr.block < n) out.push(...afterTest(tr.block));
    if (tr.block === n - 1) out.push({ t: 'test', name: 'Delay', ...testExtra() });
  });
  return out;
}
// Diary arm: rebuilt from its own lesson receipts with a fresh diary.
function expectedDiary(seed, items, trials, receipts) {
  const diary = new ReplayDiary({ capacity: Math.ceil((n + 1) * 24 / 4), runSeed: seed });
  let li = 0;
  return schedule(trials, tr => {
    const r0 = receipts[li++];
    assert.equal(r0.receipt.lessonIndex, li);
    diary.admit({ stimulus: items[tr.item].images[tr.choice], teaching: { kind: tr.valence }, lessonIndex: li, receiptHash: r0.receiptHash });
    const r = diary.nextReplay(li);
    return { now: [{ t: 'lesson', receipt: r0.receipt, receiptHash: r0.receiptHash }],
      replay: r ? { t: 'replay', action: 'replay', ref: refOf(items, r.stimulus), valence: r.teaching.kind, cut: false, lessonIndex: r.lessonIndex }
        : { t: 'replay', action: 'skip', ref: null, valence: null, cut: false, lessonIndex: null } };
  }, () => [], () => ({ diarySha256: sha(diary.state()) }));
}
// Yoked arms: the same trials, and replays planned from the diary arm's published log.
function expectedYoked(arm, items, seed, events, trials) {
  const blocks = [...items.map((_, j) => ({ name: `B${j}`, events: events[`B${j}`] })), { name: 'REV', events: events.REV }];
  const plan = arm === 'feedbackcut' ? planArm('diary', blocks, () => assert.fail('no draws'))
    : CONTROLS.includes(arm) ? (s => planArm(arm, blocks, m => s.uniformInt(m)))(new Stream(seed, arm === 'filler' ? 'filler' : 'shuffle')) : null;
  const tok = x => x.kind === 'skip' ? { t: 'replay', action: 'skip', ref: null, valence: null, cut: false, lessonIndex: null }
    : x.kind === 'filler' ? { t: 'replay', action: 'filler', ref: null, valence: x.valence, cut: false, lessonIndex: null }
    : { t: 'replay', action: 'replay', ref: refOf(items, x.code), valence: x.valence, cut: arm === 'feedbackcut', lessonIndex: null };
  const ev = blocks.map(() => 0);
  return schedule(trials, tr => ({ now: [], replay: plan ? tok(plan.now[tr.block][ev[tr.block]++]) : null }), bi => (plan ? plan.afterTest[bi].map(tok) : []), () => ({ diarySha256: null }));
}
const strip = toks => toks.map(x => (x.t === 'test' ? { t: 'test', name: x.name, diarySha256: x.diarySha256 } : x));

for (const seed of seeds) {
  const read = {};
  for (const arm of ARMS) read[arm] = await readArm(seed, arm, `${a.run}/frames-${seed}-${arm}.jsonl`, rec(seed, arm));
  const items = read.diary.start.items;
  for (const arm of ARMS) assert.deepEqual(read[arm].start.items, items, 'Arms saw different items');
  // Seed commit binds the records and every artifact file.
  const commit = JSON.parse(readFileSync(`${a.run}/seed-${seed}.json`, 'utf8'));
  assert.deepEqual(Object.keys(commit.files).sort(), seedArtifacts(seed, n, seed === seeds[0]), `${seed}: commit file set differs from the expected set`);
  assert.deepEqual(commit.records, rows.filter(r => r.seed === seed), `${seed}: commit records differ`);
  for (const [f, h] of Object.entries(commit.files)) assert.equal(sha(readFileSync(`${a.run}/${f}`)), h, `${seed}: ${f} differs from its commit`);
  // The task's original arms reproduce the original run field by field; the shuffled arm's pulses are the informative arm's, permuted.
  const sameAsOriginal = manifest.settings.items === '4' && manifest.settings.delaySteps === '400';
  if (!sameAsOriginal) report.notChecked.push(`${seed}: original reproduction (settings differ from the original)`);
  for (const arm of sameAsOriginal ? TASK_ARMS : []) {
    const o = original.find(r => r.seed === seed && r.arm === arm); assert(o, `No original record ${seed}/${arm}`);
    for (const k of Object.keys(o)) assert.deepEqual(rec(seed, arm)[k], o[k], `${seed}/${arm}.${k} does not reproduce the original`);
  }
  Object.entries(rec(seed, 'informative').realized).forEach(([block, list], b) => {
    const x = [...list], r = rngFor((seed ^ 0x77 ^ b) >>> 0);
    for (let i = x.length - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [x[i], x[j]] = [x[j], x[i]]; }
    assert.deepEqual(read.shuffled.valences[block] ?? [], x, `${seed}: shuffled pulses in ${block}`);
  });
  // Diary arm rebuilt from receipts; each replay is the latest earlier, unsuperseded lesson for its input.
  const trials = read.diary.trialList.map((tr, i) => ({ ...tr, block: Math.floor(i / 24), endOfBlock: i % 24 === 23 }));
  const receipts = read.diary.tokens.filter(x => x.t === 'lesson');
  assert.deepEqual(strip(read.diary.tokens), expectedDiary(seed, items, trials, receipts), `${seed}: diary does not rebuild from its receipts`);
  const latest = new Map();
  for (const x of read.diary.tokens) {
    if (x.t === 'lesson') { const tr = read.diary.trialList[x.receipt.trial - 1]; latest.set(JSON.stringify([tr.item, tr.choice]), x.receipt); }
    if (x.t === 'replay' && x.action === 'replay') { const l = latest.get(JSON.stringify(x.ref)); assert(l && l.lessonIndex === x.lessonIndex && l.valence === x.valence, `${seed}: replay is not the latest lesson for its input`); }
  }
  // Rebuild the diary arm's replay events from its verified receipts and replays: the k-th replay belongs to the k-th lesson.
  const lessons = read.diary.tokens.filter(x => x.t === 'lesson'), replays = read.diary.tokens.filter(x => x.t === 'replay');
  assert.equal(lessons.length, replays.length);
  const blockOf = new Map(lessons.map(x => [x.receipt.lessonIndex, x.receipt.block])), events = {};
  for (const name of [...items.map((_, j) => `B${j}`), 'REV']) events[name] = [];
  lessons.forEach((x, k) => {
    const r = replays[k];
    events[x.receipt.block].push({ block: x.receipt.block, entry: r.action === 'skip' ? null : { block: blockOf.get(r.lessonIndex), code: items[r.ref[0]].images[r.ref[1]], valence: r.valence } });
  });
  assert.deepEqual(rec(seed, 'diary').events, events, `${seed}: published replay events differ from the verified diary`);
  for (const arm of ['nodiary', ...CONTROLS, 'feedbackcut'])
    assert.deepEqual(strip(read[arm].tokens), expectedYoked(arm, items, seed, events, trials), `${seed}/${arm}: trials, replays or their order differ from the diary arm's log`);
  // First-block snapshot: every replay control equals the diary arm bit for bit (design 7.2).
  const t0 = read.diary.tokens.find(x => x.name === 'T0').hash;
  for (const arm of CONTROLS) assert.equal(read[arm].tokens.find(x => x.name === 'T0').hash, t0, `${seed}/${arm}: first-block snapshot differs from the diary arm`);
  if (seed === seeds[0]) {
    const restored = await readArm(seed, 'informative', `${a.run}/frames-${seed}-informative-restored.jsonl`, null);
    assert(restored.restored, 'Restore receipt missing'); assert.deepEqual(restored.tests, rec(seed, 'informative').tests); assert.equal(restored.finalState, rec(seed, 'informative').finalLocalState);
  }
  report.arms[seed] = Object.fromEntries(ARMS.map(arm => [arm, { frames: read[arm].frames, teachingReplays: read[arm].tokens.filter(x => x.t === 'replay' && x.action !== 'skip').length, fillerOverlap: rec(seed, arm).fillerOverlap }]));
}
// Resume lineage: every copied file is listed with the hash it has now.
if (existsSync(`${a.run}/resume.json`)) {
  const r = JSON.parse(readFileSync(`${a.run}/resume.json`, 'utf8'));
  assert.equal(sha(readFileSync(`${r.from}/manifest.json`)), r.fromManifestSha256, 'Parent manifest changed');
  const parent = JSON.parse(readFileSync(`${r.from}/manifest.json`, 'utf8'));
  assert.deepEqual(parent.pins, manifest.pins); assert.deepEqual(parent.settings, manifest.settings); assert.equal(parent.node, manifest.node);
  assert.deepEqual(r.seedsCopied, seeds.slice(0, r.seedsCopied.length), 'Copied seeds are not a prefix of the roster');
  for (const s of r.seedsCopied) {
    const p = JSON.parse(readFileSync(`${r.from}/seed-${s}.json`, 'utf8')), c = JSON.parse(readFileSync(`${a.run}/seed-${s}.json`, 'utf8'));
    assert.deepEqual(Object.keys(p.files).sort(), seedArtifacts(s, n, s === seeds[0]), `Parent commit ${s} file set`);
    assert.deepEqual(p.files, c.files, `Parent and child commits ${s} differ`); assert.deepEqual(p.records, c.records, `Parent and child records ${s} differ`);
  }
  const want = r.seedsCopied.flatMap(s => Object.entries(JSON.parse(readFileSync(`${r.from}/seed-${s}.json`, 'utf8')).files).map(([file, sha256]) => ({ file, sha256 })));
  assert.deepEqual(r.copied, want, 'Copied files differ from the parent commits');
  for (const c of r.copied) assert.equal(sha(readFileSync(`${a.run}/${c.file}`)), c.sha256, `Copied file changed: ${c.file}`);
  report.resumedFrom = r.from;
}
report.checks = ['required pins', 'limits', 'every local update replayed', 'trial, certificate and replay formulas', 'replay connection changes', 'frame counts', 'snapshots and saved diaries',
  'seed commits', 'original arms reproduce original run', 'shuffled pulses', 'diary rebuilt from receipts', 'replays are latest unsuperseded lessons', 'yoked trials, replays and order', 'first-block snapshots equal', 'restore', 'resume lineage'];
report.notChecked.push('Kenyon-cell activity in frames, test scores, filler code cells and the feedback cut effect (need the graph)');
// The verdict is computed only for the frozen six-seed roster and never for the dry run (protocol: no outcome before the full run).
if (report.designation !== 'full') report.verdict = { verdict: `not computed: ${report.designation}` };
else { assert.deepEqual(seeds, FULL_SEEDS); report.verdict = stage1Verdict(rows, seeds, n); }
report.status = 'audit-passed';
writeFileSync(a.out, JSON.stringify(report, null, 1) + '\n', { flag: 'wx' });
console.log(JSON.stringify({ status: report.status, verdict: report.verdict.verdict }));
