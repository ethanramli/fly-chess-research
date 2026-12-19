// Builds a copy of a chess board folder whose Kenyon-cell cache uses the gaze view (Phase A, decided 2026-12-19)
// instead of Eyes v2. Rows, keys, positions and certificates stay the same, so the memory scripts read it through CHESS_DATA.
// Usage (repo root): node .codebase/scripts/neural-learning/build-gaze-cache.mjs --from BOARDS_DIR --out FRESH_DIR [--shard i/n]
// With --shard i/n it writes only rows r with r % n == i to FRESH_DIR/kc-cache.shard-i.f32; run once more without --shard
// and with --merge n to join the shards in row order.
import assert from 'node:assert/strict';
import { createHash } from 'node:crypto';
import { copyFileSync, createReadStream, existsSync, mkdirSync, readFileSync, writeFileSync, openSync, writeSync, closeSync, readSync, fstatSync } from 'node:fs';
import { createInterface } from 'node:readline';
import { parseArgs } from 'node:util';
import os from 'node:os';
import { loadGraph, readNpz } from '../../src/runtime/graph.mjs';
import { SparseTrainer } from '../../src/supervised-baselines/trainer.mjs';
import { inputCollisions, loadRetina } from '../../src/chess-input/eyes-v2.mjs';
import { createEyesGaze } from '../../src/chess-input/eyes-gaze-v1.mjs';

const COLUMNS = 5177;
const COPY = ['keys.json', 'positions.jsonl', 'certificates.jsonl', 'partition.json'];
const sha = buf => createHash('sha256').update(buf).digest('hex');
const t0 = performance.now();
const elapsed = () => ((performance.now() - t0) / 1000).toFixed(0);
const guard = tag => {
  const rss = process.memoryUsage().rss / 2 ** 20, free = os.freemem() / 2 ** 20;
  if (rss > 2048 || free < 1024) { console.error(`RESOURCE GUARD at ${tag}: rss ${rss.toFixed(0)} MiB, free ${free.toFixed(0)} MiB`); process.exit(2); }
};

const { values: a } = parseArgs({ options: { from: { type: 'string' }, out: { type: 'string' }, shard: { type: 'string' }, merge: { type: 'string' } } });
if (!a.from || !a.out) throw Error('Required: --from BOARDS_DIR --out DIR');
const keys = JSON.parse(readFileSync(`${a.from}/keys.json`, 'utf8')).rows;
mkdirSync(a.out, { recursive: true });

if (a.merge) {
  const n = Number(a.merge);
  const shards = Array.from({ length: n }, (_, i) => openSync(`${a.out}/kc-cache.shard-${i}.f32`, 'r'));
  for (let i = 0; i < n; i++) assert.equal(fstatSync(shards[i]).size, Math.ceil((keys.length - i) / n) * COLUMNS * 4, `shard ${i} size`);
  const out = openSync(`${a.out}/kc-cache.f32`, 'w');
  const buf = Buffer.alloc(COLUMNS * 4);
  for (let r = 0; r < keys.length; r++) {
    readSync(shards[r % n], buf, 0, buf.length, Math.floor(r / n) * buf.length);
    writeSync(out, buf);
  }
  closeSync(out);
  shards.forEach(closeSync);
  // Gaze-view input collisions over every move, with certified answers. Reported, not fixed here.
  const fenOfM = new Map();
  for (const line of readFileSync(`${a.from}/positions.jsonl`, 'utf8').split('\n')) { if (line.trim()) { const p = JSON.parse(line); fenOfM.set(`${p.gameId}:${p.ply}`, p.fen); } }
  const answer = new Map();
  for (const line of readFileSync(`${a.from}/certificates.jsonl`, 'utf8').split('\n').slice(1)) {
    if (!line.trim()) continue;
    const c = JSON.parse(line);
    answer.set(`${c.id}|${c.uci}`, c.value ?? 'unknown');
  }
  const eyesM = createEyesGaze(loadRetina('.cache/full.npz'));
  const items = keys.slice(1).map(k => { const [id, uci] = k.split('|'); return { fen: fenOfM.get(id), action: uci, answer: answer.get(k) ?? 'unknown' }; });
  const groups = inputCollisions(eyesM, items);
  writeFileSync(`${a.out}/collisions-gaze.json`, JSON.stringify({ items: items.length, groups: groups.length,
    itemsInGroups: groups.reduce((s, g) => s + g.items.length, 0), examples: groups.slice(0, 20).map(g => ({ answers: g.answers, keys: g.items.map(i => keys[i + 1]) })) }, null, 1) + '\n');
  console.log(`collisions: ${groups.length} groups over ${items.length} items`);
  for (const f of COPY) copyFileSync(`${a.from}/${f}`, `${a.out}/${f}`);
  const fileSha256 = sha(readFileSync(`${a.out}/kc-cache.f32`));
  const schema = JSON.parse(readFileSync(`${a.from}/cache-schema.json`, 'utf8'));
  writeFileSync(`${a.out}/cache-schema.json`, JSON.stringify({ ...schema, fileSha256, view: 'gaze-v1' }) + '\n');
  writeFileSync(`${a.out}/manifest.json`, JSON.stringify({
    status: 'complete', view: 'gaze-v1 (8 by 8 window, landing square at seat 3,3)', from: a.from, rows: keys.length,
    builderSha256: sha(readFileSync(new URL(import.meta.url))),
    gazeSha256: sha(readFileSync(new URL('../../src/chess-input/eyes-gaze-v1.mjs', import.meta.url))),
    fromKeysSha256: sha(readFileSync(`${a.from}/keys.json`)), kcCacheSha256: fileSha256, mergedAt: new Date().toISOString(),
  }, null, 1) + '\n');
  console.log(`merged ${keys.length} rows, sha ${fileSha256}`);
  process.exit(0);
}

const [shardI, shardN] = a.shard ? a.shard.split('/').map(Number) : [0, 1];
const fenOf = new Map();
for (const line of readFileSync(`${a.from}/positions.jsonl`, 'utf8').split('\n')) {
  if (!line.trim()) continue;
  const p = JSON.parse(line);
  fenOf.set(`${p.gameId}:${p.ply}`, p.fen);
}

const graph = loadGraph('.cache/full.npz');
const roots = readNpz('.cache/full.npz', ['root_ids']).root_ids;
const indices = new Map(Array.from(roots, (root, i) => [root.toString(), i]));
const kcs = [];
let header;
for await (const line of createInterface({ input: createReadStream('.cache/flywire-annotations-v2.1.0.tsv'), crlfDelay: Infinity })) {
  const fields = line.split('\t');
  if (!header) { header = fields; continue; }
  const index = indices.get(fields[header.indexOf('root_id')]);
  if (index !== undefined && fields[header.indexOf('cell_class')] === 'Kenyon_Cell') kcs.push(index);
}
const kcIndices = [...new Set(kcs)].sort((x, y) => x - y);
assert.equal(kcIndices.length, COLUMNS, 'Expected 5177 Kenyon cells');
const schema = JSON.parse(readFileSync(`${a.from}/cache-schema.json`, 'utf8'));
assert.deepEqual(kcIndices, schema.kcIndices, 'Kenyon cell order differs from the source cache');
const model = new SparseTrainer(graph, { steps: 8, inputDim: 1, outputs: 1, seed: 47 });
const pass = stimulation => { model.forward([0], stimulation); return Float32Array.from(kcIndices, i => model.h[model.steps][i]); };

const retina = loadRetina('.cache/full.npz');
const eyes = createEyesGaze(retina);

// The blank row must equal the source blank row: the view changes nothing when there is no input.
if (shardI === 0) {
  const fd = openSync(`${a.from}/kc-cache.f32`, 'r');
  const buf = Buffer.alloc(COLUMNS * 4);
  readSync(fd, buf, 0, buf.length, 0);
  closeSync(fd);
  assert.deepEqual(pass([]), new Float32Array(buf.buffer, buf.byteOffset, COLUMNS), 'blank row differs from the source cache');
}

const shardPath = `${a.out}/kc-cache.shard-${shardI}.f32`;
if (existsSync(shardPath)) throw Error(`exists: ${shardPath}`);
const fd = openSync(shardPath, 'w');
let done = 0, first = null;
for (let r = shardI; r < keys.length; r += shardN) {
  guard(`row ${r}`);
  let row;
  if (keys[r] === 'blank') row = pass([]);
  else {
    const [id, uci] = keys[r].split('|');
    row = pass(eyes.encode(fenOf.get(id), uci).stimulation);
  }
  if (first === null && keys[r] !== 'blank') first = { r, row };
  writeSync(fd, Buffer.from(row.buffer, row.byteOffset, row.byteLength));
  if (++done % 500 === 0) console.log(`shard ${shardI}: rows ${done} elapsed ${elapsed()}s`);
}
closeSync(fd);
if (first) {
  const [id, uci] = keys[first.r].split('|');
  assert.deepEqual(pass(eyes.encode(fenOf.get(id), uci).stimulation), first.row, 'Brain pass is not deterministic');
}

console.log(`shard ${shardI}/${shardN} done: ${done} rows in ${elapsed()}s`);
