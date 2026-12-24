// Kenyon-cell cache of a board folder under a Phase A control wiring (rules: research/reports/control-wiring-transfer/README.md).
// Rows follow the folder's keys.json; the pinned simulation (steps 8, seed 47) is unchanged. The view is gaze unless --view v2.
// Usage (repo root):
//   node .codebase/scripts/reasoning/build_control_cache.mjs --from BOARDS_DIR --out DIR --control eyes-to-kenyon|shuffled|none --shard i/n [--graph-seed 1] [--view gaze|v2]
//   node .codebase/scripts/reasoning/build_control_cache.mjs --from BOARDS_DIR --out DIR --merge n
// BOARDS_DIR holds keys.json plus positions.jsonl (training boards) or boards.jsonl (twin boards).
import { createHash } from 'node:crypto';
import { closeSync, createReadStream, existsSync, fstatSync, mkdirSync, openSync, readFileSync, readSync, writeFileSync, writeSync } from 'node:fs';
import { createInterface } from 'node:readline';
import { parseArgs } from 'node:util';
import os from 'node:os';
import { loadGraph, readNpz } from '../../src/runtime/graph.mjs';
import { SparseTrainer } from '../../src/supervised-baselines/trainer.mjs';
import { createEyesV2, loadRetina } from '../../src/chess-input/eyes-v2.mjs';
import { createEyesGaze } from '../../src/chess-input/eyes-gaze-v1.mjs';
import { eyesToKenyon, shuffleWiring } from '../../src/runtime/graph-controls.mjs';

const COLUMNS = 5177, FULL = '.cache/full.npz';
const { values: a } = parseArgs({ options: { from: { type: 'string' }, out: { type: 'string' }, control: { type: 'string' },
  shard: { type: 'string', default: '0/1' }, merge: { type: 'string' }, 'graph-seed': { type: 'string', default: '1' }, view: { type: 'string', default: 'gaze' }, routes: { type: 'boolean', default: false } } });
const graphSeed = Number(a['graph-seed']);
if (!Number.isSafeInteger(graphSeed) || graphSeed < 1) throw Error('Invalid --graph-seed');
if (!a.from || !a.out) throw Error('Required: --from BOARDS_DIR --out DIR');
const keys = JSON.parse(readFileSync(`${a.from}/keys.json`, 'utf8')).rows;
mkdirSync(a.out, { recursive: true });
const shardFile = i => `${a.out}/kc-cache.shard-${i}.f32`;

if (a.merge) {
  const n = Number(a.merge), out = `${a.out}/kc-cache.f32`;
  if (existsSync(out)) throw Error(`exists: ${out}`);
  const shards = Array.from({ length: n }, (_, i) => openSync(shardFile(i), 'r'));
  shards.forEach((fd, i) => { if (fstatSync(fd).size !== Math.ceil((keys.length - i) / n) * COLUMNS * 4) throw Error(`shard ${i} size`); });
  const fd = openSync(out, 'w'), buf = Buffer.alloc(COLUMNS * 4);
  for (let r = 0; r < keys.length; r++) { readSync(shards[r % n], buf, 0, buf.length, Math.floor(r / n) * buf.length); writeSync(fd, buf); }
  closeSync(fd);
  writeFileSync(`${a.out}/manifest.json`, JSON.stringify({ status: 'complete', from: a.from, rows: keys.length,
    kcCacheSha256: createHash('sha256').update(readFileSync(out)).digest('hex'),
    builderSha256: createHash('sha256').update(readFileSync(new URL(import.meta.url))).digest('hex') }, null, 1) + '\n');
  console.log(`merged ${keys.length} rows`);
  process.exit(0);
}

const [shardI, shardN] = a.shard.split('/').map(Number);
if (existsSync(shardFile(shardI))) throw Error(`exists: ${shardFile(shardI)}`);
const fenOf = new Map();
const lines = f => readFileSync(`${a.from}/${f}`, 'utf8').split('\n').filter(l => l.trim()).map(l => JSON.parse(l));
if (existsSync(`${a.from}/positions.jsonl`)) for (const p of lines('positions.jsonl')) fenOf.set(`${p.gameId}:${p.ply}`, p.fen);
else for (const b of lines('boards.jsonl')) fenOf.set(b.id, b.fen);

const real = loadGraph(FULL);
const index = new Map(Array.from(readNpz(FULL, ['root_ids']).root_ids, (root, i) => [root.toString(), i]));
const kcSet = new Set();
const routes = []; // --routes: central complex, TuBu and visual projection cells, saved beside the Kenyon cells from the same pass
let header;
for await (const line of createInterface({ input: createReadStream('.cache/flywire-annotations-v2.1.0.tsv'), crlfDelay: Infinity })) {
  const f = line.split('\t');
  if (!header) { header = f; continue; }
  const i = index.get(f[header.indexOf('root_id')]);
  if (i === undefined) continue;
  const [superClass, cellClass, type] = ['super_class', 'cell_class', 'cell_type'].map(k => f[header.indexOf(k)]);
  if (cellClass === 'Kenyon_Cell') kcSet.add(i);
  if (['CX', 'TuBu'].includes(cellClass) || superClass === 'visual_projection') routes.push({ index: i, superClass, cellClass, type, hemibrain: f[header.indexOf('hemibrain_type')] });
}
const kc = [...kcSet].sort((x, y) => x - y);
if (kc.length !== COLUMNS) throw Error(`Expected ${COLUMNS} Kenyon cells`);
const retina = loadRetina(FULL);
const eyes = a.view === 'gaze' ? createEyesGaze(retina) : a.view === 'v2' ? createEyesV2(retina) : (() => { throw Error(`Unknown view ${a.view}`); })();
const eyeCells = [...new Set(retina.retina_idx)].sort((x, y) => x - y);
const graph = a.control === 'eyes-to-kenyon' ? eyesToKenyon(real, kc, eyeCells, graphSeed).graph
  : a.control === 'shuffled' ? shuffleWiring(real, graphSeed).graph
  : a.control === 'none' ? real
  : (() => { throw Error(`Unknown control ${a.control}`); })();
const model = new SparseTrainer(graph, { steps: 8, inputDim: 1, outputs: 1, seed: 47 });
const pass = stim => { model.forward([0], stim); return Float32Array.from(kc, i => model.h[model.steps][i]); };

if (a.routes && shardN !== 1) throw Error('--routes needs --shard 0/1');
const routesFd = a.routes ? openSync(`${a.out}/routes.f32`, 'w') : null;
if (a.routes) writeFileSync(`${a.out}/routes-index.json`, JSON.stringify(routes) + '\n');
const fd = openSync(shardFile(shardI), 'w');
const t0 = Date.now();
let done = 0;
for (let r = shardI; r < keys.length; r += shardN) {
  if (os.freemem() < 2 ** 30) { console.error('RESOURCE GUARD: under 1 GiB free'); process.exit(2); }
  const [id, uci] = keys[r].split('|');
  const row = keys[r] === 'blank' ? pass([]) : pass(eyes.encode(fenOf.get(id), uci).stimulation);
  writeSync(fd, Buffer.from(row.buffer));
  if (a.routes) writeSync(routesFd, Buffer.from(Float32Array.from(routes, c => model.h[model.steps][c.index]).buffer));
  if (++done % 1000 === 0) console.log(`shard ${shardI}: rows ${done} elapsed ${((Date.now() - t0) / 1000).toFixed(0)}s`);
}
closeSync(fd);
if (a.routes) closeSync(routesFd);
console.log(`shard ${shardI} done: ${done} rows`);
