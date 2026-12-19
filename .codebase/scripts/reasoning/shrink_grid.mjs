// Kenyon-shrink grid (rules: research/reports/kenyon-shrink/README.md).
// For one twin pair per game, run the good and bad boards through the gaze view and the Kenyon-cell pass
// under each simulation setting, and write one float32 file of Kenyon rows per setting (good, bad, good, bad, ...).
//
// Usage: node shrink_grid.mjs --pairs PAIRS.jsonl --out DIR [--games 60] [--control none|eyes-to-kenyon|shuffled]
// A control runs only the pinned setting, on a rewired graph (src/runtime/graph-controls.mjs, seed 1).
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

const FULL = '.cache/full.npz';
const ANNOTATIONS = '.cache/flywire-annotations-v2.1.0.tsv';
export const SETTINGS = [
  ...[8, 16, 32].flatMap(steps => [0.25, 1, 4].map(scale => ({ steps, scale, normalization: 'row' }))),
  { steps: 8, scale: 1, normalization: 'global' },
];
export const PINNED = { steps: 8, scale: 1, normalization: 'row' };
export const settingName = s => `s${s.steps}-x${s.scale}-${s.normalization}`;

export function onePairPerGame(lines, games) {
  const seen = new Set(), out = [];
  for (const line of lines) {
    if (!line.trim()) continue;
    const p = JSON.parse(line);
    if (seen.has(p.gameId)) continue;
    seen.add(p.gameId);
    out.push(p);
    if (out.length === games) break;
  }
  return out;
}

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

async function main() {
  const { values: a } = parseArgs({ options: { pairs: { type: 'string' }, out: { type: 'string' }, games: { type: 'string', default: '60' }, control: { type: 'string', default: 'none' } } });
  if (!a.pairs || !a.out) throw Error('Missing --pairs or --out');
  if (existsSync(a.out)) throw Error(`Refusing: ${a.out} exists`);
  const text = readFileSync(a.pairs, 'utf8');
  const pairs = onePairPerGame(text.split('\n'), Number(a.games));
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
  const settings = a.control === 'none' ? SETTINGS : [PINNED];
  mkdirSync(a.out, { recursive: true });
  const started = Date.now();
  for (const s of settings) {
    const model = new SparseTrainer(graph, { steps: s.steps, inputDim: 1, outputs: 1, seed: 47, normalization: s.normalization });
    const rows = new Float32Array(pairs.length * 2 * kc.length);
    pairs.forEach((p, n) => [p.good.fen, p.bad.fen].forEach((fen, r) => {
      if (os.freemem() < 2 ** 30) { console.error('RESOURCE GUARD: under 1 GiB free'); process.exit(2); }
      const stim = gaze.encode(fen, p.move).stimulation.map(({ index, current }) => ({ index, current: current * s.scale }));
      model.forward([0], stim);
      rows.set(Float32Array.from(kc, i => model.h[s.steps][i]), (2 * n + r) * kc.length);
    }));
    writeFileSync(`${a.out}/${settingName(s)}.f32`, Buffer.from(rows.buffer));
    console.log(`${settingName(s)} done ${((Date.now() - started) / 1000).toFixed(0)} s`);
  }
  writeFileSync(`${a.out}/meta.json`, JSON.stringify({
    pairs: a.pairs, pairsSha256: createHash('sha256').update(text).digest('hex'),
    scriptSha256: createHash('sha256').update(readFileSync(new URL(import.meta.url))).digest('hex'),
    control: a.control, settings: settings.map(settingName), games: pairs.map(p => p.gameId), fens: pairs.map(p => [p.good.fen, p.bad.fen]),
  }, null, 1) + '\n');
}

if (resolve(process.argv[1] ?? '') === fileURLToPath(import.meta.url)) main().catch(e => { console.error(e.message); process.exit(1); });
