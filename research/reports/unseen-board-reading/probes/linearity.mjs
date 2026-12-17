// Gaze KC rows: runs gaze stimulation (SP/gaze_eyes.json) through the same sparse pass as build-chess-boards.mjs.
// Run from the repository root: node <this file>.
import assert from 'node:assert/strict';
import { closeSync, createReadStream, createWriteStream, openSync, readFileSync, readSync, writeFileSync } from 'node:fs';
import { createInterface } from 'node:readline';
import { pathToFileURL } from 'node:url';
import os from 'node:os';
import path from 'node:path';
const repo = 'C:/Users/ethan/Documents/fly-chess-research';
const SP = path.dirname(new URL(import.meta.url).pathname.replace(/^\/([A-Za-z]:)/, '$1'));
const DATA = `${repo}/runs/restart-data-2026-12-09/boards-train-1201-1600`;
const COLUMNS = 5177;
const { loadGraph, readNpz } = await import(pathToFileURL(`${repo}/.codebase/src/runtime/graph.mjs`).href);
const { SparseTrainer } = await import(pathToFileURL(`${repo}/.codebase/src/supervised-baselines/trainer.mjs`).href);
const { createEyesV2, loadRetina } = await import(pathToFileURL(`${repo}/.codebase/src/chess-input/eyes-v2.mjs`).href);

const MiB = 2 ** 20;
function guard(tag) {
  const rss = process.memoryUsage().rss / MiB;
  const free = os.freemem() / MiB;
  if (rss > 2048 || free < 1024) {
    console.error(`RESOURCE GUARD at ${tag}: rss ${rss.toFixed(0)} MiB, free ${free.toFixed(0)} MiB`);
    process.exit(2);
  }
}

// Same graph, roots, KC indices and trainer as build-chess-boards.mjs.
const graph = loadGraph(`${repo}/.cache/full.npz`);
const roots = readNpz(`${repo}/.cache/full.npz`, ['root_ids']).root_ids;
const indices = new Map(Array.from(roots, (root, i) => [root.toString(), i]));
const kcs = [];
let header;
for await (const line of createInterface({ input: createReadStream(`${repo}/.cache/flywire-annotations-v2.1.0.tsv`), crlfDelay: Infinity })) {
  const fields = line.split('\t');
  if (!header) { header = fields; continue; }
  const index = indices.get(fields[header.indexOf('root_id')]);
  if (index !== undefined && fields[header.indexOf('cell_class')] === 'Kenyon_Cell') kcs.push(index);
}
const kcIndices = [...new Set(kcs)].sort((a, b) => a - b);
assert.equal(kcIndices.length, COLUMNS, 'Expected 5177 Kenyon cells');
const model = new SparseTrainer(graph, { steps: 8, inputDim: 1, outputs: 1, seed: 47 });
const pass = stimulation => {
  model.forward([0], stimulation);
  return Float32Array.from(kcIndices, i => model.h[model.steps][i]);
};

// v8-style cache keys from the DATA folder (row 0 is blank).

const eyes = createEyesV2(loadRetina(`${repo}/.cache/full.npz`));
const pos = readFileSync(`${DATA}/positions.jsonl`, 'utf8').split('\n').filter(l => l.trim()).map(l => JSON.parse(l));
const items = [];
for (const p of pos) for (const m of p.moves) if (m.outcome === 'safe' || m.outcome === 'unsafe') items.push({ fen: p.fen, uci: m.uci });
const blank = pass([]);
const sub = (a, b) => a.map((v, j) => v - b[j]);
const norm = a => Math.sqrt(a.reduce((s, v) => s + v * v, 0));
const scale = (st, k) => st.map(({ index, current }) => ({ index, current: current * k }));
const merge = (a, b) => { const m = new Map(); for (const { index, current } of [...a, ...b]) m.set(index, (m.get(index) ?? 0) + current); return [...m].map(([index, current]) => ({ index, current })); };
const relErr = (got, want) => norm(sub(got, want)) / norm(want);
let out = [];
for (let t = 0; t < 10; t++) {
  const A = items[t * 97], B = items[t * 97 + 41];
  const sa = eyes.encode(A.fen, A.uci).stimulation, sb = eyes.encode(B.fen, B.uci).stimulation;
  const da = sub(pass(sa), blank), db = sub(pass(sb), blank);
  const d2 = sub(pass(scale(sa, 2)), blank), d10 = sub(pass(scale(sa, 10)), blank);
  const dab = sub(pass(merge(sa, sb)), blank);
  const active = v => v.filter(x => Math.abs(x) > 1e-6).length;
  out.push({ doubleErr: relErr(d2, da.map(v => 2 * v)), tenErr: relErr(d10, da.map(v => 10 * v)),
    sumErr: relErr(dab, da.map((v, j) => v + db[j])), changedKC: active(da), negKC: da.filter(x => x < -1e-6).length,
    deltaOverBlank: norm(da) / norm(blank), kcAtZero: Array.from(pass(sa)).filter(x => x === 0).length });
}
console.table(out);
