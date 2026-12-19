// Builds a board folder for twin pairs: one good and one bad board per pair, every legal move certified,
// and a Kenyon-cell cache with one row per board/move (view v2 or gaze). The output folder is read by sparse_memory_chess.py load_data().
// Usage (repo root): node .codebase/scripts/neural-learning/build-twin-boards.mjs --pairs PAIRS.jsonl --view v2|gaze --out FRESH_DIR [--max-pairs N] [--shard i/n | --merge n]
// --shard i/n writes kc-cache.shard-i.f32 (non-blank rows j with j % n == i, in increasing j); --merge n interleaves the shards into kc-cache.f32.
import assert from 'node:assert/strict';
import { createHash } from 'node:crypto';
import { closeSync, createReadStream, fstatSync, mkdirSync, openSync, readFileSync, readSync, writeFileSync, writeSync } from 'node:fs';
import { createInterface } from 'node:readline';
import { parseArgs } from 'node:util';
import { pathToFileURL } from 'node:url';
import os from 'node:os';
import { Chess } from 'chess.js';
import { loadGraph, readNpz } from '../../src/runtime/graph.mjs';
import { SparseTrainer } from '../../src/supervised-baselines/trainer.mjs';
import { createEyesV2, loadRetina } from '../../src/chess-input/eyes-v2.mjs';
import { createEyesGaze } from '../../src/chess-input/eyes-gaze-v1.mjs';
import { certifyMove, MAX_REPLIES, TASK } from '../../src/neural-learning/engineered-memory-v4-ledger.mjs';

const COLUMNS = 5177;
const VIEWS = { v2: () => createEyesV2(loadRetina('.cache/full.npz')), gaze: () => createEyesGaze(loadRetina('.cache/full.npz')) };
const sha = buf => createHash('sha256').update(buf).digest('hex');
const t0 = performance.now();
const elapsed = () => ((performance.now() - t0) / 1000).toFixed(0);
const uciOf = m => m.from + m.to + (m.promotion ?? '');
const guard = tag => {
  const rss = process.memoryUsage().rss / 2 ** 20, free = os.freemem() / 2 ** 20;
  if (rss > 2048 || free < 1024) { console.error(`RESOURCE GUARD at ${tag}: rss ${rss.toFixed(0)} MiB, free ${free.toFixed(0)} MiB`); process.exit(2); }
};

// Board-level build. lines: non-blank pair lines in file order. Pair index k counts every line, skipped ones included.
export function buildBoards(lines) {
  const boards = [], certLines = [], keys = ['blank'], pairsIndex = [], skipped = [], shaMismatches = [];
  const rowOf = new Map(), fenOf = new Map();
  lines.forEach((line, k) => {
    const p = JSON.parse(line);
    const reason = ['good', 'bad'].map(side => {
      try {
        const legal = new Chess(p[side].fen).moves({ verbose: true }).map(uciOf);
        return legal.includes(p.move) ? null : `${side}: pair move ${p.move} is not legal`;
      } catch (e) { return `${side}: bad fen (${e.message})`; }
    }).find(Boolean);
    if (reason) { skipped.push({ pair: k, reason }); return; }
    const made = {};
    for (const side of ['good', 'bad']) {
      const id = `${p.gameId}:${p.ply}-${k}-${side}`;
      assert.equal(id.split(':').length, 2, `id has more than one colon: ${id}`);
      const board = new Chess(p[side].fen);
      const ucis = board.moves({ verbose: true }).map(uciOf).sort();
      const certs = new Map();
      for (const uci of ucis) certs.set(uci, certifyMove(board, uci));
      made[side] = { id, certs };
      boards.push({ id, pair: k, side, gameId: p.gameId, ply: p.ply, fen: p[side].fen, move: p.move, kind: p.kind });
      fenOf.set(id, p[side].fen);
      for (const uci of ucis) {
        const c = certs.get(uci);
        rowOf.set(`${id}|${uci}`, keys.length);
        keys.push(`${id}|${uci}`);
        certLines.push({ id, uci, category: c.category, value: c.value, status: c.status, certificateSha256: c.certificateSha256 });
      }
    }
    const good = made.good.certs.get(p.move), bad = made.bad.certs.get(p.move);
    assert.equal(good.value, 1, `pair ${k}: good board value of ${p.move} is ${good.value}`);
    assert.equal(bad.value, -1, `pair ${k}: bad board value of ${p.move} is ${bad.value}`);
    for (const [side, c] of [['good', good], ['bad', bad]]) {
      if (c.certificateSha256 !== p[side].certificateSha256) shaMismatches.push({ pair: k, side, expected: p[side].certificateSha256, actual: c.certificateSha256 });
    }
    pairsIndex.push({ pair: k, game: p.gameId, move: p.move, kind: p.kind, good: made.good.id, bad: made.bad.id,
      goodRow: rowOf.get(`${made.good.id}|${p.move}`), badRow: rowOf.get(`${made.bad.id}|${p.move}`) });
  });
  return { boards, certLines, keys, pairsIndex, skipped, shaMismatches, fenOf };
}

function writeBoardFiles(out, built, meta) {
  const cert = [{ kind: 'verifier', task: TASK, maxReplies: MAX_REPLIES }, ...built.certLines];
  writeFileSync(`${out}/boards.jsonl`, built.boards.map(b => JSON.stringify(b)).join('\n') + '\n');
  writeFileSync(`${out}/certificates.jsonl`, cert.map(c => JSON.stringify(c)).join('\n') + '\n');
  writeFileSync(`${out}/keys.json`, JSON.stringify({ rows: built.keys }) + '\n');
  writeFileSync(`${out}/pairs-index.json`, JSON.stringify(built.pairsIndex, null, 1) + '\n');
  writeFileSync(`${out}/cache-schema.json`, JSON.stringify({ columns: COLUMNS, view: meta.view, kcIndices: meta.kcIndices, rows: built.keys.length }) + '\n');
  return { boards: built.boards.length, rows: built.keys.length };
}

async function loadKcIndices() {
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
  return kcIndices;
}

// Same brain pass as build-gaze-cache.mjs: 8 steps, input dim 1, seed 47, read at the last step.
async function makePass(view, fenOf) {
  const graph = loadGraph('.cache/full.npz');
  const kcIndices = await loadKcIndices();
  const model = new SparseTrainer(graph, { steps: 8, inputDim: 1, outputs: 1, seed: 47 });
  const pass = stimulation => { model.forward([0], stimulation); return Float32Array.from(kcIndices, i => model.h[model.steps][i]); };
  const eyes = VIEWS[view]();
  const rowFor = key => {
    if (key === 'blank') return pass([]);
    const [id, uci] = key.split('|');
    return pass(eyes.encode(fenOf.get(id), uci).stimulation);
  };
  return { kcIndices, rowFor };
}

const asBytes = row => Buffer.from(row.buffer, row.byteOffset, row.byteLength);

async function main() {
  const { values: a } = parseArgs({ options: { pairs: { type: 'string' }, view: { type: 'string' }, out: { type: 'string' },
    'max-pairs': { type: 'string' }, shard: { type: 'string' }, merge: { type: 'string' } } });
  if (!a.pairs || !a.out || !VIEWS[a.view]) throw Error('Required: --pairs PAIRS.jsonl --view v2|gaze --out DIR');
  mkdirSync(a.out, { recursive: true });
  const pairsRaw = readFileSync(a.pairs);
  const lines = pairsRaw.toString('utf8').split('\n').filter(l => l.trim());
  const used = a['max-pairs'] ? lines.slice(0, Number(a['max-pairs'])) : lines;
  const built = buildBoards(used);
  const { kcIndices, rowFor } = await makePass(a.view, built.fenOf);
  const kcMeta = { view: a.view, kcIndices };
  const counts = writeBoardFiles(a.out, built, kcMeta);
  const N = built.keys.length, M = N - 1; // non-blank rows
  const manifest = (extra) => ({ view: a.view, pairsPath: a.pairs, pairsSha256: sha(pairsRaw), scriptSha256: sha(readFileSync(new URL(import.meta.url))),
    maxPairs: used.length, pairs: built.pairsIndex.length, boards: counts.boards, rows: N, skipped: built.skipped,
    shaMismatches: { count: built.shaMismatches.length, first: built.shaMismatches.slice(0, 5) }, maxReplies: MAX_REPLIES, ...extra });

  if (a.merge) {
    const n = Number(a.merge);
    const shards = Array.from({ length: n }, (_, i) => openSync(`${a.out}/kc-cache.shard-${i}.f32`, 'r'));
    for (let i = 0; i < n; i++) assert.equal(fstatSync(shards[i]).size, Math.max(0, Math.ceil((M - i) / n)) * COLUMNS * 4, `shard ${i} size`);
    const out = openSync(`${a.out}/kc-cache.f32`, 'w');
    writeSync(out, asBytes(rowFor('blank')));
    const buf = Buffer.alloc(COLUMNS * 4);
    for (let j = 0; j < M; j++) {
      readSync(shards[j % n], buf, 0, buf.length, Math.floor(j / n) * buf.length);
      writeSync(out, buf);
    }
    closeSync(out);
    shards.forEach(closeSync);
    const kcSha = sha(readFileSync(`${a.out}/kc-cache.f32`));
    writeFileSync(`${a.out}/manifest.json`, JSON.stringify(manifest({ status: 'complete', mode: `merge ${n}`, kcCacheSha256: kcSha, endedAt: new Date().toISOString() }), null, 1) + '\n');
    console.log(`merged ${N} rows, sha ${kcSha}, ${elapsed()}s`);
    return;
  }

  if (a.shard) {
    const [i, n] = a.shard.split('/').map(Number);
    const fd = openSync(`${a.out}/kc-cache.shard-${i}.f32`, 'w');
    let done = 0;
    for (let j = i; j < M; j += n) {
      guard(`row ${j}`);
      writeSync(fd, asBytes(rowFor(built.keys[j + 1])));
      if (++done % 500 === 0) console.log(`shard ${i}: rows ${done} elapsed ${elapsed()}s`);
    }
    closeSync(fd);
    writeFileSync(`${a.out}/manifest.json`, JSON.stringify(manifest({ status: `shard ${i}/${n}`, endedAt: new Date().toISOString() }), null, 1) + '\n');
    console.log(`shard ${i}/${n} done: ${done} rows in ${elapsed()}s`);
    return;
  }

  const fd = openSync(`${a.out}/kc-cache.f32`, 'w');
  for (let j = 0; j < N; j++) {
    guard(`row ${j}`);
    writeSync(fd, asBytes(rowFor(built.keys[j])));
    if (j > 0 && j % 500 === 0) console.log(`rows ${j} elapsed ${elapsed()}s`);
  }
  closeSync(fd);
  const kcSha = sha(readFileSync(`${a.out}/kc-cache.f32`));
  writeFileSync(`${a.out}/manifest.json`, JSON.stringify(manifest({ status: 'complete', mode: 'single', kcCacheSha256: kcSha, endedAt: new Date().toISOString() }), null, 1) + '\n');
  console.log(`single run: ${N} rows, sha ${kcSha}, ${elapsed()}s`);
}

if (import.meta.url === pathToFileURL(process.argv[1]).href) {
  main().catch(e => { console.error(e.message); process.exit(1); });
}
