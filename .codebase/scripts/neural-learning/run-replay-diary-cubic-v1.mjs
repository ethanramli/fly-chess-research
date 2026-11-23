// Stage 1 of the replay diary (documentation/design/neural-learning/replay-diary-memory-design-2026-11-17.md, section 7.3).
// Adds the diary arm and seven yoked arms (no diary, five replay controls, feedback cut) to the cubic-exit harness
// (run-eye-graph-memory-cubic.mjs, left unchanged). Frozen rules: research/reports/replay-diary-stage1-2026-11-23/protocol.md.
// Seed-level resume: --resume-from OLD_RUN copies every finished seed byte for byte after checking pins and settings.
// Cubic-exit development comparison, cubic-exit-spec.md; generated from the preserved v1 runner.
// Closed-loop real-graph memory through Eyes v1 (eye-graph-memory-spec.md). Arbitrary consequences, no chess meaning. Development only.
// shortcut: the rank code is computed from an eye pass at naive gains and relayed as KC current; replace with a modelled KC threshold/APL stage if this path holds.
import { createHash } from 'node:crypto';
import { appendFileSync, copyFileSync, createReadStream, existsSync, mkdirSync, readdirSync, readFileSync, writeFileSync, renameSync } from 'node:fs';
import { createInterface } from 'node:readline';
import { parseArgs } from 'node:util';
import os from 'node:os';
import { Chess } from 'chess.js';
import { loadGraph, readNpz } from '../../src/runtime/graph.mjs';
import { SparseTrainer, random } from '../../src/supervised-baselines/trainer.mjs';
import { createEyesV1, loadRetina } from '../../src/chess-input/eyes-v1.mjs';
import { mulberry32 } from '../../src/neural-learning/memory-assay-fixture.mjs';
import { LocalCubicReservoirMemory } from '../../src/neural-learning/local-cubic-reservoir-memory.mjs';
import { predictionScale } from '../../src/neural-learning/memory-assay-rule-prediction-scaled.mjs';
import { neuronReaderCells, readNeurons } from '../../src/neural-learning/neuron-reader.mjs';
import { ReplayDiary, Stream, hashStimulus } from '../../src/neural-learning/replay-diary-v1.mjs';
import v8 from 'node:v8';
import { planArm } from '../../src/neural-learning/replay-arms-v1.mjs';

const { values: a } = parseArgs({ options: { out: { type: 'string' }, seeds: { type: 'string', default: '6' }, first: { type: 'string', default: '4101' }, items: { type: 'string', default: '4' }, 'delay-steps': { type: 'string', default: '400' }, 'cpu-duty': { type: 'string', default: '0.5' }, probe: { type: 'boolean' }, 'resume-from': { type: 'string' } } });
if (a['cpu-duty'] !== '0.5') throw Error('This registration requires --cpu-duty 0.5');
if (!a.out || existsSync(a.out)) throw Error('Require fresh --out DIR');
if (v8.getHeapStatistics().heap_size_limit > 320 * 2 ** 20) throw Error('Launch with node --max-old-space-size=256');
mkdirSync(a.out, { recursive: true });
const WINNERS = 20, ITEMS = Number(a.items), TEMPERATURE = 0.1, TONIC = 0.75, ETA = 2, V0 = 1.2, TRIALS = 24, DELAY_STEPS = Number(a['delay-steps']);
// Diary capacity: one quarter of the planned lessons, counting every trial (an upper bound), fixed before data.
const DIARY_CAPACITY = Math.ceil((ITEMS + 1) * TRIALS / 4);
const COMPARTMENTS = [['MBON05', 'PAM08'], ['MBON07', 'PAM11']];
const WALL_SECONDS = 50400; // 14 h: planning estimate is 6-7 h; the original 3 h guard would stop this workload
const ARMS_PER_SEED = 12;
const started = performance.now();
const guard = () => { if (process.memoryUsage().rss > 2048 * 2 ** 20 || os.freemem() < 256 * 2 ** 20 || performance.now() - started > WALL_SECONDS * 1000) throw Error('Resource guard'); };
const sha = v => createHash('sha256').update(v).digest('hex');
const atomic = (file, value) => { writeFileSync(file + '.partial', JSON.stringify(value) + '\n'); renameSync(file + '.partial', file); };
const sleepWord = new Int32Array(new SharedArrayBuffer(4));
const paceModel = model => {
  const raw = model.forward.bind(model);
  model.forward = (...args) => { guard(); const t = performance.now(), r = raw(...args); Atomics.wait(sleepWord, 0, 0, performance.now() - t); return r; };
};
const localHash = memory => { const h = createHash('sha256'); for (const x of [memory.gains, memory.traces, memory.states]) h.update(Buffer.from(x.buffer, x.byteOffset, x.byteLength)); return h.update(JSON.stringify([memory.time, memory.pulses])).digest('hex'); };
const pins = Object.fromEntries(['.cache/full.npz', '.cache/flywire-annotations-v2.1.0.tsv',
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
  'runs/memory-retention-2026-11-01/eye-graph-memory-cubic-v1-recovery1/records.jsonl', 'research/reports/replay-diary-stage1-2026-11-23/protocol.md'].map(p => [p, sha(readFileSync(p))]));
const settings = { seeds: a.seeds, first: a.first, items: a.items, delaySteps: a['delay-steps'] };
const head = { schema: 'replay-diary-cubic-v1', volume: 3, chapter: '4 Process; 5 Evidence', pid: process.pid, argv: process.argv, node: process.version, started: new Date().toISOString(), settings, pins, limits: { heapMiB: 256, rssMiB: 2048, freeMiB: 256, cpuDuty: .5, wallSeconds: WALL_SECONDS } };
atomic(`${a.out}/manifest.json`, { ...head, status: 'running' });
const fail = (e, status = 'failed') => { atomic(`${a.out}/manifest.json`, { ...head, status, ended: new Date().toISOString(), error: String(e?.stack ?? e) }); console.error(e); process.exit(1); };
process.on('uncaughtException', e => fail(e)); process.on('unhandledRejection', e => fail(e));
for (const sig of ['SIGINT', 'SIGTERM', 'SIGBREAK', 'SIGHUP']) process.on(sig, () => fail(`signal ${sig}`, 'interrupted'));

const graph = loadGraph('.cache/full.npz'), roots = readNpz('.cache/full.npz', ['root_ids']).root_ids;
const indexOf = new Map(Array.from(roots, (r, i) => [r.toString(), i])), kcs = [], dans = new Map(), mbons = new Set();
let header;
for await (const line of createInterface({ input: createReadStream('.cache/flywire-annotations-v2.1.0.tsv'), crlfDelay: Infinity })) {
  const f = line.split('\t');
  if (!header) { header = f; continue; }
  const i = indexOf.get(f[header.indexOf('root_id')]), c = f[header.indexOf('cell_class')], t = f[header.indexOf('hemibrain_type')];
  if (i === undefined) continue;
  if (c === 'Kenyon_Cell') kcs.push(i);
  if (c === 'MBON') mbons.add(i);
  if (c === 'DAN') { if (!dans.has(t)) dans.set(t, []); dans.get(t).push(i); }
}
const kcSet = new Set(kcs), reader = {};
// Feedback cut (design 7.2, descriptive): every MBON-to-DAN connection, silenced during replay teaching passes only.
const danSet = new Set([...dans.values()].flat()), cutEdges = [];
for (const j of danSet) for (let e = graph.row[j]; e < graph.row[j + 1]; e++) if (mbons.has(graph.col[e])) cutEdges.push(e);
for (const c of neuronReaderCells.cells) (reader[c.type] ??= []).push(c.index);
const eyes = createEyesV1(loadRetina('.cache/full.npz'));
const eyeModel = new SparseTrainer(graph, { steps: 32, inputDim: 1, outputs: 1, seed: 47 });
paceModel(eyeModel);
eyeModel.forward([0]);
const eyeRest = Float32Array.from(eyeModel.h[32]);
const rise = (fen, uci) => { eyeModel.forward([0], eyes.encode(fen, uci).stimulation); const h = eyeModel.h[32]; return Float64Array.from(kcs, i => Math.max(0, h[i] - eyeRest[i])); };
// Seeded legal play from the start position; two moves per board, baseline over up to 12 legal moves. No puzzle file is opened.
function buildItems(seed) {
  const rng = random(seed), list = [];
  while (list.length < ITEMS) {
    const b = new Chess();
    for (let p = 0, plies = 6 + Math.floor(rng() * 40); p < plies && !b.isGameOver(); p++) { const ms = b.moves({ verbose: true }); b.move(ms[Math.floor(rng() * ms.length)]); }
    const ms = b.moves({ verbose: true }).map(m => m.from + m.to + (m.promotion ?? ''));
    if (b.isGameOver() || ms.length < 2) continue;
    const pair = [ms.splice(Math.floor(rng() * ms.length), 1)[0], ms.splice(Math.floor(rng() * ms.length), 1)[0]];
    const vs = [...pair, ...ms.slice(0, 10)].map(m => rise(b.fen(), m)), base = new Float64Array(kcs.length);
    for (const v of vs) for (let i = 0; i < v.length; i++) base[i] += v[i] / vs.length;
    const sd = new Float64Array(kcs.length);
    for (const v of vs) for (let i = 0; i < v.length; i++) sd[i] += (v[i] - base[i]) ** 2 / vs.length;
    const code = v => {
      const floor = 0.01 * Math.max(...v), c = v.map((x, i) => (sd[i] > 0 && x >= floor ? Math.max(0, x - base[i]) / Math.sqrt(sd[i]) : 0)), order = Array.from(c.keys()).filter(i => c[i] > 0).sort((p, q) => c[q] - c[p]).slice(0, WINNERS);
      return order.map((i, r) => ({ index: kcs[i], current: 1.5 - 0.6 * r / Math.max(1, order.length - 1) }));
    };
    list.push({ fen: b.fen(), moves: pair, images: [code(vs[0]), code(vs[1])] });
  }
  return list;
}
function makeWorld(seed) {
  const model = new SparseTrainer(graph, { steps: 8, inputDim: 1, outputs: 1, seed: 47 });
  paceModel(model);
  const groups = COMPARTMENTS.map(([m, d]) => {
    const edges = [], kc = [];
    for (const j of reader[m]) for (let e = graph.row[j]; e < graph.row[j + 1]; e++) if (kcSet.has(graph.col[e]) && graph.sign[e] === 1) { edges.push(e); kc.push(graph.col[e]); }
    return { mbonType: m, danType: d, edges, kc, dan: dans.get(d).map(index => ({ index })) };
  });
  const memory = new LocalCubicReservoirMemory(model, { groups }, { eta: ETA, V0 });
  const tonic = (level = TONIC) => COMPARTMENTS.flatMap(([, d]) => dans.get(d).map(index => ({ index, current: level })));
  model.forward([0], tonic());
  const rest = Float32Array.from(model.h[8]);
  return { model, memory, tonic, rest };
}
// Value: relative MBON response, mapped so naive is -.32 and a fully depressed response (gain .2) is +.32.
function makeReadout(world, images) {
  const { model, tonic, rest } = world, naive = new Map();
  const raw = code => {
    model.forward([0], [...tonic(), ...code]);
    return COMPARTMENTS.map(([m]) => reader[m].reduce((s, i) => s + model.h[8][i] - rest[i], 0) / reader[m].length);
  };
  for (const c of images) naive.set(c, raw(c));
  return code => { const r = raw(code), n = naive.get(code); return 0.8 * (1 - (r[0] + r[1]) / (n[0] + n[1])) - 0.32; };
}
function runArm(seed, items, arm, yoked, opts = {}) {
  let w = makeWorld(seed), { model, memory, tonic, rest } = w;
  const images = items.flatMap(x => x.images);
  let value = makeReadout(w, images);
  const suffix = `${seed}-${arm}${opts.restore ? '-restored' : ''}`, frameFile = `${a.out}/frames-${suffix}.jsonl`;
  let frame = 0, context = { phase: 'initial' };
  const log = record => appendFileSync(frameFile, JSON.stringify(record) + '\n');
  log({ kind: 'start', seed, arm, config: memory.config, identity: memory.identity, mapping: memory.mapping, initial: memory.snapshot(), items, localHash: localHash(memory) });
  const localKcs = [...new Set(memory.mapping.groups.flatMap(g => g.kc))];
  const observe = dt => {
    const t = performance.now(), h = model.h[model.steps], c = memory.config, before = localHash(memory);
    const ks = localKcs.map(i => [i, Math.min(1, Math.max(0, h[i] - rest[i]) / c.activityScale)]).filter(([, k]) => k > c.theta);
    const ds = memory.mapping.groups.map(g => {
      let excess = 0, deficit = 0;
      for (const { index } of g.dan) { excess += Math.max(0, h[index] - rest[index]) / c.activityScale; deficit += Math.max(0, rest[index] - h[index]) / c.activityScale; }
      return { excess: excess / g.dan.length, deficit: deficit / g.dan.length };
    });
    memory.observe(rest, dt);
    log({ kind: 'frame', frame: frame++, context, dt, ks, ds, before, after: localHash(memory) });
    if (frame % 50 === 0) atomic(`${a.out}/progress.json`, { seed, arm, restored: !!opts.restore, frame, context, time: memory.time });
    Atomics.wait(sleepWord, 0, 0, performance.now() - t);
  };
  const rng = mulberry32((seed ^ { informative: 0x11, absent: 0x22, shuffled: 0x33, disabled: 0x44, diary: 0x55 }[arm] ^ 0) >>> 0), delayRng = mulberry32((seed ^ 0x6a09e667) >>> 0);
  const learns = arm !== 'disabled', tests = {}, realized = {}, pulses = {};
  const gainsHash = () => sha(Buffer.from(memory.gains.buffer));
  const stateHash = () => sha(JSON.stringify(memory.snapshot()));
  const initialGains = gainsHash();
  const look = (code, level, dt) => { model.forward([0], [...tonic(level), ...code]); if (learns) observe(dt); };
  const gap = dt => { model.h[8].set(rest); if (learns) observe(dt); }; // nothing active, so the settled rest pattern needs no graph pass
  const test = (name, goodOf) => {
    const before = stateHash();
    tests[name] = items.map((x, j) => { const good = goodOf(j), m = value(x.images[good]) - value(x.images[1 - good]); return { mNorm: m / 1.6, greedy: m > 0 }; });
    if (stateHash() !== before) throw Error('Test changed persistent state');
    const diaryState = diary ? diary.state() : null;
    atomic(`${a.out}/snapshot-${suffix}-${name}.json`, { seed, arm, phase: name, snapshot: memory.snapshot(), localHash: localHash(memory), tests: tests[name], diary: diaryState });
    log({ kind: 'test', name, results: tests[name], localHash: localHash(memory), diarySha256: diaryState && sha(diaryState) });
  };
  let trial = 0, cursor = {};
  // Replay arms (design section 4.2 and 7.2). Live diary arm: admits each lesson and replays one earlier entry.
  // Yoked replay arms: receive the diary arm's trials (opts.yoke) and its schedule of replay actions (opts.plan).
  const trialLog = {}, events = {}, lessonInfo = [null], lessonCount = { n: 0 };
  const diary = opts.diary ? new ReplayDiary({ capacity: DIARY_CAPACITY, runSeed: seed }) : null;
  const FILLER = kcs.slice(-WINNERS).map(index => ({ index, current: 1.2 })); // arbitrary non-chess pairing, fixed before data
  const refOf = code => { const s = JSON.stringify(code); for (const [j, x] of items.entries()) for (const [k, c] of x.images.entries()) if (JSON.stringify(c) === s) return [j, k]; throw Error('Replay input is not a lesson image'); };
  // One replay teaching pass (design 4.2), logged after the pass with its connection change (4.2 item 4; dopamine is in the frame's ds).
  const replayStep = action => {
    if (action.kind === 'skip') { log({ kind: 'replay', context, action: 'skip' }); return; }
    const g0 = Float64Array.from(memory.gains), change = () => { let n = 0, sum = 0; for (let i = 0; i < g0.length; i++) if (memory.gains[i] !== g0[i]) { n++; sum += Math.abs(memory.gains[i] - g0[i]); } return { changed: n, absChange: sum }; };
    if (action.kind === 'filler') { const level = action.valence === 'reward' ? 1.5 : 0; look(FILLER, level, 1); log({ kind: 'replay', context, action: 'filler', valence: action.valence, level, frame: frame - 1, ...change() }); return; }
    // The readout keys its naive baseline by image object, so map the stored payload back to the identical image.
    const ref = refOf(action.code), code = items[ref[0]].images[ref[1]], now = value(code);
    const pulse = action.valence === 'reward' ? 1.5 : action.valence === 'punish' ? 0 : TONIC;
    const f = action.valence ? predictionScale(now, action.valence === 'reward' ? 1 : -1, V0) : 0, level = TONIC + (pulse - TONIC) * f;
    if (opts.cut) for (const e of cutEdges) model.signedMagnitude[e] = 0;
    look(code, level, 1);
    if (opts.cut) model.refreshSignedMagnitude(cutEdges);
    log({ kind: 'replay', context, action: 'replay', ref, lessonIndex: action.lessonIndex ?? null, valence: action.valence, now, scale: f, level, cut: !!opts.cut, frame: frame - 1, ...change() });
  };
  // Design 4.3: every test snapshot is taken after a lesson and before its replay. Each block ends with an unknown trial,
  // so the last lesson's replay waits until after the block's test.
  let pending = null;
  const flush = () => { if (pending) { const p = pending; pending = null; replayStep(p); } };
  const block = (name, bi, j, good) => {
    pulses[name] = { reward: 0, punish: 0, none: 0 }; realized[name] = []; cursor[name] = 0; trialLog[name] = []; events[name] = [];
    let ev = 0;
    for (let t = 0; t < TRIALS; t++) {
      guard();
      const fixed = opts.yoke ? opts.yoke.trials[name][t] : null;
      const unknown = fixed ? fixed.unknown : (trial + 1) % 8 === 0; trial++;
      // A lesson's replay runs just before the next lesson's trial, or after the block's test when no lesson follows.
      if (!unknown) flush();
      context = { phase: name, trial, item: j, step: 'choice', chosen: null };
      // value() has just run this image's graph pass at tonic level, so the rest frame can observe it directly.
      const scores = items[j].images.map(code => { const v = value(code); if (learns) observe(1); gap(4); return v; });
      const choice = fixed ? items[j].images.indexOf(fixed.code) : (rng() < 1 / (1 + Math.exp((scores[1] - scores[0]) / TEMPERATURE)) ? 0 : 1);
      const code = items[j].images[choice];
      let valence = null;
      if (fixed) valence = unknown ? null : fixed.valence;
      else if (!unknown && learns && arm !== 'absent') valence = arm === 'shuffled' ? yoked[name][cursor[name]++] : choice === good ? 'reward' : 'punish';
      if (valence) { pulses[name][valence]++; realized[name].push(valence); } else pulses[name].none++;
      context = { ...context, step: 'chosen', chosen: choice };
      const now = value(code); if (learns) observe(1);
      const pulse = valence === 'reward' ? 1.5 : valence === 'punish' ? 0 : TONIC;
      const f = valence ? predictionScale(now, valence === 'reward' ? 1 : -1, V0) : 0;
      log({ kind: 'trial', context, scores, choice, unknown, good, valence, now, scale: f, level: TONIC + (pulse - TONIC) * f,
        certificate: { criterion: 'assigned-action-association-v1', scope: 'arbitrary association only; no chess consequence', fen: items[j].fen, moves: items[j].moves, chosenMove: items[j].moves[choice], known: !unknown, goodMove: items[j].moves[good] } });
      context = { ...context, step: 'feedback' };
      trialLog[name].push({ unknown, code, valence });
      look(code, TONIC + (pulse - TONIC) * f, 1);
      gap(4);
      // A lesson is a trial with a pulse; unknown trials get no entry and no replay (design section 4.3).
      if (valence) {
        if (diary) {
          const li = ++lessonCount.n, receipt = { lessonIndex: li, block: name, trial, stimulusHash: hashStimulus(code), valence };
          const receiptHash = sha(JSON.stringify(receipt));
          lessonInfo[li] = { block: name };
          diary.admit({ stimulus: code, teaching: { kind: valence }, lessonIndex: li, receiptHash });
          log({ kind: 'lesson', receipt, receiptHash });
          // Replay delivers the diary's stored payload; lessonInfo only names the block, for the yoked arms' plans.
          const r = diary.nextReplay(li);
          events[name].push({ block: name, entry: r ? { block: lessonInfo[r.lessonIndex].block, code: r.stimulus, valence: r.teaching.kind } : null });
          pending = r ? { kind: 'replay', code: r.stimulus, valence: r.teaching.kind, lessonIndex: r.lessonIndex } : { kind: 'skip' };
        } else if (opts.plan) pending = opts.plan.now[bi][ev++];
      }
    }
  };
  for (let j = 0; j < ITEMS; j++) {
    block(`B${j}`, j, j, 0); test(`T${j}`, () => 0); flush();
    if (opts.plan) for (const act of opts.plan.afterTest[j]) replayStep(act); // moved timing: after this block's snapshot
  }
  const gainsBefore = gainsHash();
  // Delay: ongoing noise. Random 10% of visual-pool cells (those any image uses, plus none beyond) with DAN jitter, all arms that learn.
  const pool = [...new Set(images.flat().map(c => c.index))], noiseRng = delayRng;
  for (let s = 0; s < DELAY_STEPS; s++) {
    guard(); context = { phase: 'Delay', step: s };
    const code = pool.filter(() => noiseRng() < 0.1).map(index => ({ index, current: 0.9 + 0.6 * noiseRng() }));
    const dan = COMPARTMENTS.flatMap(([, d]) => { const e = 0.1 * (2 * noiseRng() - 1); return dans.get(d).map(index => ({ index, current: TONIC * (1 + e) })); });
    model.forward([0], [...dan, ...code]); if (learns) observe(4);
  }
  test('Delay', () => 0);
  if (opts.restore) {
    const saved = JSON.parse(JSON.stringify(memory.snapshot())), before = localHash(memory);
    w = makeWorld(seed); const freshValue = makeReadout(w, images); w.memory.restore(saved);
    ({ model, memory, tonic, rest } = w); value = freshValue;
    if (localHash(memory) !== before) throw Error('Fresh-model restore changed local state');
    log({ kind: 'fresh-restore', before, after: localHash(memory) });
  }
  block('REV', ITEMS, 0, 1); test('Rev', j => (j === 0 ? 1 : 0)); flush();
  const obs = readNeurons(model.h[8], { roster: neuronReaderCells, config: { ...model.config }, memoryIdentity: memory.identity });
  log({ kind: 'end', frames: frame, finalState: localHash(memory) });
  const fillerOverlap = FILLER.filter(f => images.some(c => c.some(x => x.index === f.index))).length;
  return { seed, arm, tests, pulses, realized, trialLog, events, fillerOverlap, cutEdges: opts.cut ? cutEdges.length : 0, initialGains, gainsBefore, frames: frame, finalLocalState: localHash(memory), finalState: stateHash(), readerZero: obs.zeroCount, readerCeiling: obs.ceilingCount, kcEdges: memory.edges.length, fixtures: items.map(x => ({ fen: x.fen, moves: x.moves })) };
}
if (a.probe) {
  const typeOf = new Map(); header = null;
  for await (const line of createInterface({ input: createReadStream('.cache/flywire-annotations-v2.1.0.tsv'), crlfDelay: Infinity })) { const f = line.split('	'); if (!header) { header = f; continue; } if (f[header.indexOf('cell_class')] === 'Kenyon_Cell') typeOf.set(indexOf.get(f[header.indexOf('root_id')]), f[header.indexOf('hemibrain_type')]); }
  const edgesTo = {}; for (const [t, cells] of Object.entries(reader)) { edgesTo[t] = new Map(); for (const j of cells) for (let e = graph.row[j]; e < graph.row[j + 1]; e++) if (graph.sign[e] === 1) edgesTo[t].set(graph.col[e], (edgesTo[t].get(graph.col[e]) ?? 0) + 1); }
  for (let seed = Number(a.first), end = seed + Number(a.seeds); seed < end; seed++) for (const [j, x] of buildItems(seed).entries()) for (const [k, code] of x.images.entries()) {
    const types = {}; for (const c of code) { const t = typeOf.get(c.index); types[t] = (types[t] ?? 0) + 1; }
    const reach = Object.fromEntries(Object.keys(reader).map(t => [t, code.filter(c => edgesTo[t].has(c.index)).length]));
    const other = x.images[1 - k], shared = code.filter(c => other.some(o => o.index === c.index)).length;
    console.log(seed, j, k, x.moves[k], 'n', code.length, 'shared', shared, JSON.stringify(types), JSON.stringify(reach));
  }
  atomic(`${a.out}/manifest.json`, { ...head, status: 'complete', purpose: 'probe only; no arms run', ended: new Date().toISOString() });
  process.exit(0);
}
const seeds = Array.from({ length: Number(a.seeds) }, (_, i) => Number(a.first) + i), rows = [], copied = [];
const publish = rec => { rows.push(rec); appendFileSync(`${a.out}/records.jsonl`, JSON.stringify(rec) + '\n'); atomic(`${a.out}/completed.json`, { seed: rec.seed, arm: rec.arm, records: rows.length, finalState: rec.finalLocalState }); };
// Seed commit (research-loop run hygiene): written atomically after a seed's last check, binding its records and every artifact file.
const artifactsOf = (dir, seed) => readdirSync(dir).filter(f => new RegExp(`^(frames|snapshot)-${seed}-`).test(f)).sort();
const commitSeed = seed => atomic(`${a.out}/seed-${seed}.json`, { seed, records: rows.filter(r => r.seed === seed), files: Object.fromEntries(artifactsOf(a.out, seed).map(f => [f, sha(readFileSync(`${a.out}/${f}`))])) });
// Resume: same pins, settings and Node; the old run must be dead; copy only committed seeds, verified before and after copying.
const done = new Set();
if (a['resume-from']) {
  const old = a['resume-from'], om = JSON.parse(readFileSync(`${old}/manifest.json`, 'utf8'));
  if (JSON.stringify(om.pins) !== JSON.stringify(pins) || JSON.stringify(om.settings) !== JSON.stringify(settings) || om.node !== process.version) throw Error('Resume refused: pins, settings or Node version differ');
  let alive = true; try { process.kill(om.pid, 0); } catch { alive = false; }
  if (alive) throw Error(`Resume refused: old run pid ${om.pid} is still alive`);
  for (const seed of seeds) {
    const file = `${old}/seed-${seed}.json`;
    if (!existsSync(file)) break; // seeds run in order; stop at the first uncommitted one
    const c = JSON.parse(readFileSync(file, 'utf8'));
    if (c.records.length !== ARMS_PER_SEED || new Set(c.records.map(r => r.arm)).size !== ARMS_PER_SEED) throw Error(`Commit ${seed} is incomplete`);
    if (JSON.stringify(artifactsOf(old, seed)) !== JSON.stringify(Object.keys(c.files).sort())) throw Error(`Commit ${seed} file set differs`);
    for (const [f, h] of Object.entries(c.files)) {
      if (sha(readFileSync(`${old}/${f}`)) !== h) throw Error(`Old file differs from its commit: ${f}`);
      copyFileSync(`${old}/${f}`, `${a.out}/${f}`);
      if (sha(readFileSync(`${a.out}/${f}`)) !== h) throw Error(`Copy differs: ${f}`);
      copied.push({ file: f, sha256: h });
    }
    for (const r of c.records) publish(r);
    commitSeed(seed);
    done.add(seed);
  }
  atomic(`${a.out}/resume.json`, { from: old, fromManifestSha256: sha(readFileSync(`${old}/manifest.json`)), seedsCopied: [...done], copied });
}
for (const seed of seeds) {
  if (done.has(seed)) continue;
  guard();
  const items = buildItems(seed), t0 = performance.now(), inf = runArm(seed, items, 'informative');
  const yoked = Object.fromEntries(Object.entries(inf.realized).map(([k, l], b) => { const x = [...l], r = mulberry32((seed ^ 0x77 ^ b) >>> 0); for (let i = x.length - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [x[i], x[j]] = [x[j], x[i]]; } return [k, x]; }));
  for (const name of ['informative', 'absent', 'shuffled', 'disabled']) {
    const rec = name === 'informative' ? inf : runArm(seed, items, name, yoked);
    publish(rec);
    console.log(JSON.stringify({ seed, arm: name, completedRecords: rows.length }));
  }
  // Diary arm makes its own choices; every added arm is yoked to its trials, and the replay arms to its replay log (design 7.2).
  const dia = runArm(seed, items, 'diary', null, { diary: true });
  publish(dia);
  const yoke = { trials: dia.trialLog }, blocks = [...items.map((_, j) => ({ name: `B${j}`, events: dia.events[`B${j}`] })), { name: 'REV', events: dia.events.REV }];
  publish(runArm(seed, items, 'nodiary', null, { yoke }));
  for (const name of ['nooldreplays', 'filler', 'nopulse', 'eventshuffle', 'moved']) {
    const stream = new Stream(seed, name === 'filler' ? 'filler' : 'shuffle');
    publish(runArm(seed, items, name, null, { yoke, plan: planArm(name, blocks, m => stream.uniformInt(m)) }));
  }
  publish(runArm(seed, items, 'feedbackcut', null, { yoke, plan: planArm('diary', blocks, () => { throw Error('diary plan draws nothing'); }), cut: true }));
  if (rows.filter(r => r.seed === seed).length !== ARMS_PER_SEED) throw Error('Arm count per seed changed');
  if (seed === seeds[0] && runArm(seed, items, 'informative', null, { restore: true }).finalState !== inf.finalState) throw Error('Saved and restored run differs from the uninterrupted run');
  commitSeed(seed);
  console.log(JSON.stringify({ seed, ms: Math.round(performance.now() - t0) }));
}
const med = xs => { const s = xs.filter(Number.isFinite).sort((p, q) => p - q); return s.length % 2 ? s[s.length >> 1] : (s[s.length / 2 - 1] + s[s.length / 2]) / 2; };
const arm = n => rows.filter(r => r.arm === n), I = arm('informative'), share = (r, t, js) => js.filter(j => r.tests[t][j].greedy).length / js.length;
const ALL = Array.from({ length: ITEMS }, (_, j) => j), OLD = ALL.slice(0, ITEMS / 2), LAST = `T${ITEMS - 1}`;
const ratio = (n, d) => (d > 0 ? n / d : 0);
const own = ALL.map(j => ({ m: med(I.map(r => r.tests[`T${j}`][j].mNorm)), g: I.filter(r => r.tests[`T${j}`][j].greedy).length / I.length }));
const marks = {
  R1: { pass: own.every(x => x.m >= 0.20 && x.g >= 0.9), observed: own },
  R2: { pass: med(I.map(r => share(r, LAST, OLD))) >= 0.9 && med(I.map(r => med(OLD.map(j => ratio(r.tests[LAST][j].mNorm, r.tests[`T${j}`][j].mNorm))))) >= 0.5, observed: { share: med(I.map(r => share(r, LAST, OLD))), ratio: med(I.map(r => med(OLD.map(j => ratio(r.tests[LAST][j].mNorm, r.tests[`T${j}`][j].mNorm))))) } },
  R3: { pass: med(I.map(r => r.tests.Rev[0].mNorm)) >= 0.15 && I.filter(r => r.tests.Rev[0].greedy).length / I.length >= 0.9 && med(I.map(r => med(ALL.slice(1).map(j => ratio(r.tests.Rev[j].mNorm, r.tests.Delay[j].mNorm))))) >= 0.8, observed: { item: med(I.map(r => r.tests.Rev[0].mNorm)), greedy: I.filter(r => r.tests.Rev[0].greedy).length / I.length, others: med(I.map(r => med(ALL.slice(1).map(j => ratio(r.tests.Rev[j].mNorm, r.tests.Delay[j].mNorm))))) } },
  R4: { pass: med(I.map(r => share(r, 'Delay', ALL))) >= 0.9 && med(I.map(r => med(ALL.map(j => ratio(r.tests.Delay[j].mNorm, r.tests[LAST][j].mNorm))))) >= 0.7, observed: { share: med(I.map(r => share(r, 'Delay', ALL))), ratio: med(I.map(r => med(ALL.map(j => ratio(r.tests.Delay[j].mNorm, r.tests[LAST][j].mNorm))))) } },
  R5: { pass: arm('disabled').every(r => r.gainsBefore === r.initialGains) && med(arm('shuffled').map(r => share(r, LAST, ALL))) < 0.75 && med(I.map(r => share(r, LAST, ALL))) >= med(arm('shuffled').map(r => share(r, LAST, ALL))) + 0.25,
    observed: { disabledUnchanged: arm('disabled').every(r => r.gainsBefore === r.initialGains), absentUnchanged: arm('absent').every(r => r.gainsBefore === r.initialGains), shuffled: med(arm('shuffled').map(r => share(r, LAST, ALL))), informative: med(I.map(r => share(r, LAST, ALL))), absentShare: med(arm('absent').map(r => share(r, LAST, ALL))) } },
};
// The original marks for the task's informative arm only; the stage 1 verdict is applied by score-replay-diary-stage1-v1.mjs.
for (const [p, expected] of Object.entries(pins)) if (sha(readFileSync(p)) !== expected) throw Error(`Input/source changed during run: ${p}`);
guard();
const summary = { schema: 'replay-diary-cubic-v1', seeds, settings, originalMarksInformative: marks, resumedSeeds: [...done], invocationWall: (performance.now() - started) / 1000, invocationMaxRssMiB: process.resourceUsage().maxRSS / 1024, eyes: eyes.identity };
writeFileSync(`${a.out}/summary.json`, JSON.stringify(summary, null, 1) + '\n');
atomic(`${a.out}/manifest.json`, { ...head, status: 'complete', ended: new Date().toISOString(), summary: sha(readFileSync(`${a.out}/summary.json`)), invocationWall: summary.invocationWall, invocationMaxRssMiB: summary.invocationMaxRssMiB });
console.log(JSON.stringify({ status: 'complete', records: rows.length }));
