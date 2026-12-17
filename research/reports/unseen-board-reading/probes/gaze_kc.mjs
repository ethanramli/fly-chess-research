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
const keysJson = JSON.parse(readFileSync(`${DATA}/keys.json`, 'utf8')).rows;
const keyRow = new Map(keysJson.map((k, i) => [k, i]));
const fd = openSync(`${DATA}/kc-cache.f32`, 'r');
const readCacheRow = i => {
  const buf = Buffer.alloc(COLUMNS * 4);
  readSync(fd, buf, 0, buf.length, i * COLUMNS * 4);
  return Float32Array.from({ length: COLUMNS }, (_, j) => buf.readFloatLE(j * 4));
};

// Blank row first.
const blank = pass([]);
writeFileSync(`${SP}/gaze_kc_blank.f32`, Buffer.from(blank.buffer));
let blankDiff = 0;
{ const ref = readCacheRow(0); for (let j = 0; j < COLUMNS; j++) blankDiff = Math.max(blankDiff, Math.abs(ref[j] - blank[j])); }
console.log(`blank row computed; max abs diff vs DATA row 0 ${blankDiff.toExponential(3)}`);

// Verification: real eyes-v2 encoder on the first 3 safe/unsafe items, compared with DATA kc-cache rows.
const eyes = createEyesV2(loadRetina(`${repo}/.cache/full.npz`));
const pos = readFileSync(`${DATA}/positions.jsonl`, 'utf8').split('\n').filter(l => l.trim()).map(l => JSON.parse(l));
const posItems = [];
for (const p of pos) for (const m of p.moves) if (m.outcome === 'safe' || m.outcome === 'unsafe') posItems.push({ fen: p.fen, key: `${p.gameId}:${p.ply}|${m.uci}`, uci: m.uci });
let verifyMax = 0;
for (const it of posItems.slice(0, 3)) {
  const row = keyRow.get(it.key);
  assert(row !== undefined, `key not in DATA keys: ${it.key}`);
  const got = pass(eyes.encode(it.fen, it.uci).stimulation);
  const ref = readCacheRow(row);
  let d = 0;
  for (let j = 0; j < COLUMNS; j++) d = Math.max(d, Math.abs(ref[j] - got[j]));
  verifyMax = Math.max(verifyMax, d);
  console.log(`verify ${it.key} row ${row}: max abs diff ${d.toExponential(3)}`);
}
closeSync(fd);
if (!(verifyMax < 1e-4)) { console.error(`VERIFY FAILED: max abs diff ${verifyMax}`); process.exit(3); }
console.log(`verification passed: max abs diff ${verifyMax.toExponential(3)} < 1e-4`);

// Main loop over the 2582 gaze items.
const gaze = JSON.parse(readFileSync(`${SP}/gaze_eyes.json`, 'utf8'));
const N = gaze.items.length;
const out = new Float32Array(N * COLUMNS);
const keys = [];
const t0 = Date.now();
for (let i = 0; i < N; i++) {
  guard(`item ${i}`);
  const it = gaze.items[i];
  const stimulation = it.stim.map(([index, current]) => ({ index, current }));
  out.set(pass(stimulation), i * COLUMNS);
  keys.push(`${it.board}|${it.uci}`);
  if ((i + 1) % 200 === 0) console.log(`progress ${i + 1}/${N} at ${((Date.now() - t0) / 1000).toFixed(0)} s`);
}
writeFileSync(`${SP}/gaze_kc.f32`, Buffer.from(out.buffer));
writeFileSync(`${SP}/gaze_kc_keys.json`, JSON.stringify({ columns: COLUMNS, blank: 'SP/gaze_kc_blank.f32', rows: keys }));
console.log(`wrote ${N} rows x ${COLUMNS} float32 in ${((Date.now() - t0) / 1000).toFixed(0)} s`);
