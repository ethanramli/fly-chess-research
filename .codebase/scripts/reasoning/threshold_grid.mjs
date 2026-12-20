// Threshold check (rules: research/reports/threshold-check/README.md).
// Same pairs and output layout as shrink_grid.mjs, at the pinned setting, with a changed constant drive (bias) on every cell.
// SparseTrainer gives every cell a constant drive of +0.01 (PINNED_BIAS). One wiring per call.
//   pinned: +0.01 on every cell, as in every earlier run. zero: no constant drive.
//   active-T: one drive for all cells in [-10, +0.01], found by bisection so that at most a share T of Kenyon cells is active
//   on the calibration boards.
//   adaptive-C: cell j's drive is +0.01 minus C times its mean final activity on the calibration boards at the pinned drive.
//
// Usage: node threshold_grid.mjs --pairs PAIRS.jsonl --out DIR [--games 60] [--calib 20] [--control none|eyes-to-kenyon|shuffled]
import { createReadStream, existsSync, mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { createInterface } from 'node:readline';
import { createHash } from 'node:crypto';
import { parseArgs } from 'node:util';
import os from 'node:os';
import { resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import { loadGraph, readNpz } from '../../src/runtime/graph.mjs';
import { SparseTrainer } from '../../src/supervised-baselines/trainer.mjs';
import { loadRetina } from '../../src/chess-input/eyes-v2.mjs';
import { createEyesGaze } from '../../src/chess-input/eyes-gaze-v1.mjs';
import { eyesToKenyon, shuffleWiring } from '../../src/runtime/graph-controls.mjs';
import { onePairPerGame } from './shrink_grid.mjs';

const FULL = '.cache/full.npz';
const ANNOTATIONS = '.cache/flywire-annotations-v2.1.0.tsv';
export const SETTINGS = ['pinned', 'zero', 'active-0.25', 'active-0.1', 'active-0.05', 'adaptive-0.5', 'adaptive-1', 'adaptive-2'];
export const PINNED_BIAS = 0.01;

async function kenyonIndices(roots) {
  const index = new Map(Array.from(roots, (root, i) => [root.toString(), i]));
  const kcs = new Set();
  let header;
  for await (const line of createInterface({ input: createReadStream(ANNOTATIONS), crlfDelay: Infinity })) {
    const f = line.split('\t');
    if (!header) { header = f; continue; }
    const i = index.get(f[header.indexOf('root_id')]);
    if (i !== undefined && f[header.indexOf('cell_class')] === 'Kenyon_Cell') kcs.add(i);
  }
  return [...kcs].sort((a, b) => a - b);
}

// Calibration pairs: the next games after the measured ones, so no measured board is used to set a threshold.
export function calibrationPairs(lines, games, calib) {
  return onePairPerGame(lines, games + calib).slice(games);
}

async function main() {
  const { values: a } = parseArgs({ options: { pairs: { type: 'string' }, out: { type: 'string' }, games: { type: 'string', default: '60' },
    calib: { type: 'string', default: '20' }, control: { type: 'string', default: 'none' } } });
  if (!a.pairs || !a.out) throw Error('Missing --pairs or --out');
  if (existsSync(a.out)) throw Error(`Refusing: ${a.out} exists`);
  const text = readFileSync(a.pairs, 'utf8'), lines = text.split('\n');
  const pairs = onePairPerGame(lines, Number(a.games));
  const calib = calibrationPairs(lines, Number(a.games), Number(a.calib));
  if (calib.length !== Number(a.calib)) throw Error('Not enough calibration games');
  const real = loadGraph(FULL);
  const kc = await kenyonIndices(readNpz(FULL, ['root_ids']).root_ids);
  if (kc.length !== 5177) throw Error(`Expected 5177 Kenyon cells, got ${kc.length}`);
  const retina = loadRetina(FULL);
  const gaze = createEyesGaze(retina);
  const eyeCells = [...new Set(retina.retina_idx)].sort((x, y) => x - y);
  const graph = a.control === 'none' ? real
    : a.control === 'eyes-to-kenyon' ? eyesToKenyon(real, kc, eyeCells, 1).graph
    : a.control === 'shuffled' ? shuffleWiring(real, 1).graph
    : (() => { throw Error(`Unknown control ${a.control}`); })();
  const model = new SparseTrainer(graph, { steps: 8, inputDim: 1, outputs: 1, seed: 47, normalization: 'row' });
  const n = model.n, bias = model.params.bias;
  const run = (fen, move) => {
    if (os.freemem() < 2 ** 30) { console.error('RESOURCE GUARD: under 1 GiB free'); process.exit(2); }
    model.forward([0], gaze.encode(fen, move).stimulation);
    return model.h[8];
  };
  const calibBoards = calib.map(p => [p.good.fen, p.move]);
  const kcActive = () => {
    let on = 0;
    for (const [fen, move] of calibBoards) { const h = run(fen, move); for (const i of kc) on += h[i] > 0; }
    return on / (calibBoards.length * kc.length);
  };
  // Mean final activity per cell at the pinned drive, for the adaptive settings.
  if (bias.some(v => Math.abs(v - PINNED_BIAS) > 1e-9)) throw Error('Unexpected starting bias');
  const mean = new Float64Array(n);
  for (const [fen, move] of calibBoards) { const h = run(fen, move); for (let j = 0; j < n; j++) mean[j] += h[j] / calibBoards.length; }
  mkdirSync(a.out, { recursive: true });
  const log = {}, started = Date.now();
  for (const s of SETTINGS) {
    const [kind, v] = s.split('-'), level = Number(v ?? 0);
    if (kind === 'pinned') bias.fill(PINNED_BIAS);
    else if (kind === 'zero') bias.fill(0);
    else if (kind === 'adaptive') for (let j = 0; j < n; j++) bias[j] = PINNED_BIAS - level * mean[j];
    else {
      // Bisection on one shared drive in [-10, +0.01]; more drive means more active Kenyon cells.
      const activeAt = b => { bias.fill(b); return kcActive(); };
      let lo = -10, hi = PINNED_BIAS;
      if (activeAt(lo) > level) throw Error(`${s}: target not reachable at drive ${lo}`);
      for (let it = 0; it < 40; it++) { const b = (lo + hi) / 2; if (activeAt(b) > level) hi = b; else lo = b; }
      bias.fill(lo);
      log[s] = { drive: lo };
    }
    log[s] = { ...(log[s] ?? {}), calibrationKcActive: kcActive() };
    const rows = new Float32Array(pairs.length * 2 * kc.length);
    pairs.forEach((p, i) => [p.good.fen, p.bad.fen].forEach((fen, r) => {
      const h = run(fen, p.move);
      rows.set(Float32Array.from(kc, k => h[k]), (2 * i + r) * kc.length);
    }));
    writeFileSync(`${a.out}/${s}.f32`, Buffer.from(rows.buffer));
    console.log(`${s} ${JSON.stringify(log[s])} ${((Date.now() - started) / 1000).toFixed(0)} s`);
  }
  writeFileSync(`${a.out}/meta.json`, JSON.stringify({
    pairs: a.pairs, pairsSha256: createHash('sha256').update(text).digest('hex'),
    scriptSha256: createHash('sha256').update(readFileSync(new URL(import.meta.url))).digest('hex'),
    control: a.control, settings: SETTINGS, log, games: pairs.map(p => p.gameId), calibrationGames: calib.map(p => p.gameId),
  }, null, 1) + '\n');
}

if (resolve(process.argv[1] ?? '') === fileURLToPath(import.meta.url)) main().catch(e => { console.error(e.message); process.exit(1); });
