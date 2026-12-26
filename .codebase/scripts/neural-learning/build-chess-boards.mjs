// Builds certified chess boards and Kenyon-cell (KC) rows for new restart games, in the format of
// runs/engineered-memory-test-2026-11-07/engineered-memory-test-v8. Run from the repository root:
//   node --max-old-space-size=1024 .codebase/scripts/neural-learning/build-chess-boards.mjs --games <dir[,dir...]> --out <dir> [--limit N]
import assert from 'node:assert/strict';
import { createHash } from 'node:crypto';
import { closeSync, createReadStream, createWriteStream, existsSync, mkdirSync, openSync, readFileSync, readSync, renameSync, writeFileSync } from 'node:fs';
import { once } from 'node:events';
import { finished } from 'node:stream/promises';
import { pathToFileURL } from 'node:url';
import { createInterface } from 'node:readline';
import { parseArgs } from 'node:util';
import os from 'node:os';
import { loadGraph, readNpz } from '../../src/runtime/graph.mjs';
import { SparseTrainer } from '../../src/supervised-baselines/trainer.mjs';
import { createEyesV2, inputCollisions, loadRetina } from '../../src/chess-input/eyes-v2.mjs';
import { gameIdOf, positionsFromGame, splitPgn } from '../../src/puzzle-learning/capture-choice-positions-v1.mjs';
import { restartSplit } from '../../src/puzzle-learning/twin-pair-generator-v1.mjs';
import { COLUMNS, buildTestSet } from '../../src/neural-learning/memory-v6-data.mjs';
import { MAX_REPLIES, TASK, certifyPositions, classifyCollisions, positionId, replayPosition } from '../../src/neural-learning/engineered-memory-v4-ledger.mjs';

const SCRIPT = '.codebase/scripts/neural-learning/build-chess-boards.mjs';
const V8 = 'runs/engineered-memory-test-2026-11-07/engineered-memory-test-v8';
const VERIFIER_FILES = [
  '.codebase/src/neural-learning/engineered-memory-v4-ledger.mjs',
  '.codebase/src/search-and-feedback/capture-retention-action-domain.mjs',
  '.codebase/src/search-and-feedback/capture-retention-certificate.mjs',
  '.codebase/src/search-and-feedback/capture-retention-certificate-check.mjs',
  '.codebase/src/search-and-feedback/puzzle-search.mjs', // imported by the three search-and-feedback files (uci)
];
const SRC_FILES = [
  SCRIPT,
  '.codebase/src/runtime/graph.mjs',
  '.codebase/src/supervised-baselines/trainer.mjs',
  '.codebase/src/chess-input/eyes-v1.mjs',
  '.codebase/src/chess-input/eyes-v2.mjs',
  '.codebase/src/puzzle-learning/capture-choice-positions-v1.mjs',
  '.codebase/src/puzzle-learning/twin-pair-generator-v1.mjs',
  '.codebase/src/neural-learning/memory-v6-data.mjs',
  ...VERIFIER_FILES,
];
const PRIOR_SELECTIONS = [
  'runs/restart-data-2026-11-03/games-train',
  'runs/restart-data-2026-11-05/games-train-301-600',
  'runs/restart-data-2026-11-05/games-train-601-900',
  'runs/restart-data-2026-11-06/games-train-901-1200',
  'runs/restart-data-2026-11-08/games-development-1-300',
].map(dir => `${dir}/selection.json`);
const PRIOR_POSITIONS = [
  'runs/restart-data-2026-11-03/capture-choice-positions-v1/positions.jsonl',
  'runs/restart-data-2026-11-04/capture-choice-positions-max50-v1/positions.jsonl',
  'runs/restart-data-2026-11-05/capture-choice-positions-301-600-v1/positions.jsonl',
  'runs/restart-data-2026-11-05/capture-choice-positions-601-900-v1/positions.jsonl',
  'runs/restart-data-2026-11-06/capture-choice-positions-901-1200-v1/positions.jsonl',
  'runs/restart-data-2026-11-08/capture-choice-positions-development-1-300-v1/positions.jsonl',
];
const OUTPUTS = ['positions.jsonl', 'partition.json', 'certificates.jsonl', 'collisions.json', 'keys.json', 'kc-cache.f32', 'cache-schema.json'];

const sha = data => createHash('sha256').update(data).digest('hex');
async function fileHash(path) {
  const h = createHash('sha256');
  for await (const chunk of createReadStream(path)) h.update(chunk);
  return h.digest('hex');
}
const readJsonl = text => text.split(/\r?\n/).filter(line => line.trim()).map(line => JSON.parse(line));

// Pure helper: keeps the first position of each piece-placement board, drops later repeats.
export function dropRepeatBoards(positions) {
  const seen = new Set();
  const kept = [];
  const dropped = [];
  for (const p of positions) {
    const board = p.fen.split(' ')[0];
    if (seen.has(board)) dropped.push(p);
    else { seen.add(board); kept.push(p); }
  }
  return { kept, dropped };
}

// Pure helper: throws when any new game id already appears in a prior selection.
export function newGameCheck(gameIds, priorIds) {
  const prior = new Set(priorIds);
  const overlap = gameIds.filter(id => prior.has(id));
  if (overlap.length > 0) throw Error(`New games overlap prior selections: ${overlap.join(', ')}`);
  return true;
}

let peakRssMiB = 0;
// Resource guard, as in v8: rss <= 2048 MiB and free memory >= 256 MiB.
function guard() {
  const rss = process.memoryUsage().rss / 2 ** 20;
  peakRssMiB = Math.max(peakRssMiB, rss);
  assert(rss <= 2048 && os.freemem() / 2 ** 20 >= 256, 'Resource guard');
}

async function main() {
  const { values: args } = parseArgs({ options: { games: { type: 'string' }, out: { type: 'string' }, limit: { type: 'string' } } });
  assert(args.games && args.out, 'Missing --games or --out');
  const folders = args.games.split(',').map(f => f.trim()).filter(Boolean);
  assert(folders.length > 0, '--games needs at least one folder');
  assert(!existsSync(args.out), `Output exists: ${args.out}`);
  const partial = `${args.out}.partial`;
  assert(!existsSync(partial), `Partial output exists: ${partial}`);
  const limit = args.limit === undefined ? null : Number(args.limit);
  assert(limit === null || (Number.isSafeInteger(limit) && limit >= 1), 'limit must be a positive integer');
  mkdirSync(partial, { recursive: true });

  const started = performance.now();
  const elapsed = () => Number(((performance.now() - started) / 1000).toFixed(3));
  const pins = {};
  for (const f of SRC_FILES) pins[f] = await fileHash(f);
  pins['.cache/full.npz'] = await fileHash('.cache/full.npz');
  let manifest = { status: 'running', pid: process.pid, argv: process.argv, startedAt: new Date().toISOString(), volume: 2, chapter: 'To Learn; Evidence for Learning', pins };
  const writeManifest = patch => {
    manifest = { ...manifest, ...patch };
    writeFileSync(`${partial}/manifest.json`, JSON.stringify(manifest, null, 2) + '\n');
  };
  writeManifest({});

  try {
    // Step 2: games from each folder, in the order given. A game id may appear in only one folder.
    const games = [];
    const gameIds = [];
    for (const folder of folders) {
      const pgnPath = `${folder}/games.pgn`;
      const selPath = `${folder}/selection.json`;
      pins[pgnPath] = await fileHash(pgnPath);
      pins[selPath] = await fileHash(selPath);
      const selected = new Set(JSON.parse(readFileSync(selPath, 'utf8')).ids);
      const folderGames = splitPgn(readFileSync(pgnPath, 'utf8'));
      const folderIds = folderGames.map(gameIdOf);
      for (const id of folderIds) {
        assert(selected.has(id), `Game not in ${selPath}: ${id}`);
        assert.equal(restartSplit(id), 'train', `Game not in the train bucket: ${id}`);
      }
      newGameCheck(folderIds, gameIds);
      gameIds.push(...folderIds);
      games.push(...folderGames);
    }
    writeManifest({ pins });

    // Step 3: prior selections and prior positions.
    const priorIds = [];
    for (const f of PRIOR_SELECTIONS) {
      pins[f] = await fileHash(f);
      priorIds.push(...JSON.parse(readFileSync(f, 'utf8')).ids);
    }
    newGameCheck(gameIds, priorIds);
    const priorPositions = [];
    for (const f of PRIOR_POSITIONS) {
      pins[f] = await fileHash(f);
      priorPositions.push(...readJsonl(readFileSync(f, 'utf8')));
    }
    writeManifest({ pins, priorCounts: { priorSelectionIds: priorIds.length, priorPositions: priorPositions.length } });

    const newPositions = games.flatMap(g => positionsFromGame(g, { minPly: 10, maxPerGame: 2, minGap: 10 }));
    const { freshTest, excluded } = buildTestSet({
      newPositions,
      practiceBoards: [],
      earlierTestBoards: priorPositions.map(p => p.fen.split(' ')[0]),
    });
    const freshSet = new Set(freshTest);
    const fresh = newPositions.filter(p => freshSet.has(positionId(p)));
    const { kept: unique, dropped } = dropRepeatBoards(fresh);
    for (const p of dropped) excluded.push({ id: positionId(p), reason: 'repeat-new-board' });
    let kept = unique;
    if (limit !== null) kept = kept.slice(0, limit);
    const keptIds = kept.map(positionId);
    const counts = { gamePositions: newPositions.length, excluded: excluded.length, freshTest: freshTest.length, repeatNewBoard: dropped.length, kept: kept.length };
    writeFileSync(`${partial}/positions.jsonl`, kept.map(p => JSON.stringify(p)).join('\n') + '\n');
    writeFileSync(`${partial}/partition.json`, JSON.stringify({ kept: keptIds, excluded, counts }, null, 2) + '\n');
    assert(kept.length > 0, 'No kept positions');
    console.log(`positions built: ${kept.length} kept of ${newPositions.length} game positions at ${elapsed()}s`);

    const certs = certifyPositions(kept);
    const sources = {};
    for (const f of VERIFIER_FILES) sources[f] = pins[f];
    const certLines = [JSON.stringify({ kind: 'verifier', task: TASK, maxReplies: MAX_REPLIES, sources })];
    const legalOf = new Map();
    for (const p of kept) {
      const id = positionId(p);
      const { legal } = replayPosition(p);
      assert.deepEqual([...legal].sort(), p.moves.map(m => m.uci).sort(), `Legal moves differ at ${id}`);
      legalOf.set(id, legal);
      for (const uci of legal) {
        const c = certs.get(id).get(uci);
        certLines.push(JSON.stringify({ id, uci, category: c.category, value: c.value, status: c.status, proof: c.proof, certificateSha256: c.certificateSha256 }));
      }
    }
    writeFileSync(`${partial}/certificates.jsonl`, certLines.join('\n') + '\n');
    console.log(`certificates written: ${certLines.length - 1} lines at ${elapsed()}s`);

    const eyes = createEyesV2(loadRetina('.cache/full.npz'));
    const items = [];
    for (const p of kept) {
      const id = positionId(p);
      for (const uci of legalOf.get(id)) items.push({ fen: p.fen, action: uci, answer: certs.get(id).get(uci).value ?? 'unknown' });
    }
    const collisions = classifyCollisions(inputCollisions(eyes, items), items);
    writeFileSync(`${partial}/collisions.json`, JSON.stringify(collisions, null, 2) + '\n');
    console.log(`collision check done: ${items.length} items, stop ${collisions.stop.length} at ${elapsed()}s`);
    if (collisions.stop.length > 0) {
      writeManifest({ status: 'input-validity failure', endedAt: new Date().toISOString(), counts });
      process.exitCode = 1;
      return;
    }

    guard();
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
    const kcIndices = [...new Set(kcs)].sort((a, b) => a - b);
    assert.equal(kcIndices.length, COLUMNS, 'Expected 5177 Kenyon cells');
    const kcRootIds = kcIndices.map(i => roots[i].toString());
    const model = new SparseTrainer(graph, { steps: 8, inputDim: 1, outputs: 1, seed: 47 });
    const magnitudes = () => { const m = model.params.magnitude; return sha(Buffer.from(m.buffer, m.byteOffset, m.byteLength)); };
    const magBefore = magnitudes();
    const pass = stimulation => {
      guard();
      model.forward([0], stimulation);
      return Float32Array.from(kcIndices, i => model.h[model.steps][i]);
    };
    const readV8Row = i => {
      const buf = Buffer.alloc(COLUMNS * 4);
      const fd = openSync(`${V8}/kc-cache.f32`, 'r');
      try { readSync(fd, buf, 0, buf.length, i * COLUMNS * 4); } finally { closeSync(fd); }
      return Float32Array.from({ length: COLUMNS }, (_, j) => buf.readFloatLE(j * 4));
    };
    // Encoding checks against the v8 folder before the main loop.
    const fenOf = new Map(priorPositions.map(p => [positionId(p), p.fen]));
    const v8Rows = JSON.parse(readFileSync(`${V8}/keys.json`, 'utf8')).rows;
    assert.deepEqual(pass([]), readV8Row(0), 'Blank row differs from v8 row 0');
    for (const i of [1, 2]) {
      const [id, uci] = v8Rows[i].split('|');
      const fen = fenOf.get(id);
      assert(fen, `v8 key ${v8Rows[i]} not found in the prior positions files`);
      assert.deepEqual(pass(eyes.encode(fen, uci).stimulation), readV8Row(i), `v8 row ${i} differs from the rebuilt row`);
    }
    console.log(`encoding checks passed (blank row, v8 rows 1 and 2) at ${elapsed()}s`);

    const keys = ['blank'];
    const cache = createWriteStream(`${partial}/kc-cache.f32`);
    const writeRow = async row => {
      if (!cache.write(Buffer.from(row.buffer, row.byteOffset, row.byteLength))) await once(cache, 'drain');
    };
    await writeRow(pass([]));
    const totalRows = 1 + items.length;
    let done = 0, firstRow = null;
    for (const p of kept) {
      const id = positionId(p);
      for (const uci of legalOf.get(id)) {
        keys.push(`${id}|${uci}`);
        const row = pass(eyes.encode(p.fen, uci).stimulation);
        if (firstRow === null) firstRow = row;
        await writeRow(row);
        done++;
        if (done % 500 === 0) console.log(`rows ${done}/${totalRows - 1} elapsed ${elapsed()}s`);
      }
    }
    assert.deepEqual(pass(eyes.encode(kept[0].fen, legalOf.get(positionId(kept[0]))[0]).stimulation), firstRow, 'Brain pass is not deterministic');
    cache.end();
    await finished(cache);
    assert.equal(magnitudes(), magBefore, 'Brain connections changed');
    console.log(`rows done ${done} of ${totalRows - 1} in ${elapsed()}s`);

    // Step 8: keys.json and cache-schema.json.
    writeFileSync(`${partial}/keys.json`, JSON.stringify({ rows: keys }) + '\n');
    writeFileSync(`${partial}/cache-schema.json`, JSON.stringify({
      rows: keys.length, columns: COLUMNS, dtype: 'float32', byteOrder: 'little',
      kcIndices, kcRootIds, fileSha256: await fileHash(`${partial}/kc-cache.f32`),
    }) + '\n');

    const outputSha256 = {};
    for (const f of OUTPUTS) outputSha256[f] = await fileHash(`${partial}/${f}`);
    writeManifest({
      status: 'complete', endedAt: new Date().toISOString(), counts: { ...counts, collisionsUnknownMixed: collisions.unknownMixed.length, rows: keys.length },
      peakRssMiB: Math.round(peakRssMiB), secondsTotal: elapsed(), outputSha256,
    });
    renameSync(partial, args.out);
    console.log(`complete: ${args.out}`);
  } catch (error) {
    writeManifest({ status: 'failed', endedAt: new Date().toISOString(), error: String(error?.stack ?? error) });
    process.exitCode = 1;
    console.error(error);
  }
}

if (import.meta.url === pathToFileURL(process.argv[1]).href) main();
