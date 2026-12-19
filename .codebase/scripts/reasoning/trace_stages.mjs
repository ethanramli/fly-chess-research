// Stage trace: for each twin pair, run good, bad and (optionally) an irrelevant board through Eyes v2 and the gaze view, then through the Kenyon-cell pass.
// Usage: node .codebase/scripts/reasoning/trace_stages.mjs --pairs PAIRS.jsonl --out FRESH_DIR [--irrelevant] [--max-pairs N] [--seed 2026] [--control none|eyes-to-kenyon|shuffled]
// Run from the repository root. Refuses an existing --out directory.
import assert from 'node:assert/strict';
import { createHash } from 'node:crypto';
import { closeSync, createReadStream, existsSync, mkdirSync, openSync, readFileSync, writeFileSync, writeSync } from 'node:fs';
import { createInterface } from 'node:readline';
import { parseArgs } from 'node:util';
import os from 'node:os';
import { Chess } from 'chess.js';
import { loadGraph, readNpz } from '../../src/runtime/graph.mjs';
import { SparseTrainer } from '../../src/supervised-baselines/trainer.mjs';
import { createEyesV2, loadRetina } from '../../src/chess-input/eyes-v2.mjs';
import { createEyesGaze } from '../../src/chess-input/eyes-gaze-v1.mjs';
import { applyEdit } from '../../src/puzzle-learning/twin-pair-generator-v1.mjs';
import { eyesToKenyon, shuffleWiring } from '../../src/runtime/graph-controls.mjs';
import { certifyLandingSquare } from '../../src/search-and-feedback/landing-square-certificate.mjs';
import { certifyCaptureRetention } from '../../src/search-and-feedback/capture-retention-certificate.mjs';

const MiB = 2 ** 20;
const COLUMNS = 5177;
const FULL = '.cache/full.npz';
const ANNOTATIONS = '.cache/flywire-annotations-v2.1.0.tsv';
const ANSWER = Object.freeze({ success: 'good', failure: 'bad' });
const uciOf = move => move.from + move.to + (move.promotion ?? '');
const sha256 = buf => createHash('sha256').update(buf).digest('hex');
const SCRIPT_BYTES = readFileSync(new URL(import.meta.url));

function guard(tag) {
  const rss = process.memoryUsage().rss / MiB;
  const free = os.freemem() / MiB;
  if (rss > 2048 || free < 1024) {
    console.error(`RESOURCE GUARD at ${tag}: rss ${rss.toFixed(0)} MiB, free ${free.toFixed(0)} MiB`);
    process.exit(2);
  }
}

// Seeded RNG (mulberry32).
function mulberry32(seed) {
  let a = seed >>> 0;
  return () => {
    a = (a + 0x6d2b79f5) >>> 0;
    let t = a;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

function shuffle(list, rng) {
  const out = list.slice();
  for (let i = out.length - 1; i > 0; i--) {
    const j = Math.floor(rng() * (i + 1));
    [out[i], out[j]] = [out[j], out[i]];
  }
  return out;
}

const squareName = (f, r) => 'abcdefgh'[f] + (r + 1);
const fileOf = sq => sq.charCodeAt(0) - 97;
const rankOf = sq => sq.charCodeAt(1) - 49;
const chebyshev = (a, b) => Math.max(Math.abs(fileOf(a) - fileOf(b)), Math.abs(rankOf(a) - rankOf(b)));

// Every one-square edit of this board that could be relevant (not on from/to, not on a king).
function candidateEdits(fen, move) {
  const board = new Chess(fen);
  const out = [];
  for (let f = 0; f < 8; f++) for (let r = 0; r < 8; r++) {
    const sq = squareName(f, r);
    if (sq === move.slice(0, 2) || sq === move.slice(2, 4)) continue;
    const piece = board.get(sq);
    if (piece && piece.type === 'k') continue;
    if (piece) out.push({ kind: 'recapture', square: sq, piece: null });
    for (const color of ['w', 'b']) for (const type of ['p', 'n', 'b', 'r', 'q']) {
      if (type === 'p' && (r === 0 || r === 7)) continue;
      out.push({ kind: 'recapture', square: sq, piece: { type, color } });
    }
  }
  return out;
}

// Same answer on the candidate board as on the good board: legal move, capture, same retention status, same landing facts.
function keepsAnswer(goodFen, move, edit, good) {
  let fen;
  try { fen = applyEdit(goodFen, edit); } catch { return false; }
  if (!new Chess(fen).moves({ verbose: true }).some(m => uciOf(m) === move)) return false;
  let landing;
  try { landing = certifyLandingSquare(new Chess(fen), move); } catch { return false; }
  if (landing.status === 'unknown' || !landing.certificate.capture) return false;
  let retention;
  try { retention = certifyCaptureRetention(new Chess(fen), move); } catch { return false; }
  if (retention.status === 'unknown' || retention.status !== good.retentionStatus) return false;
  const a = landing.certificate, b = good.landing.certificate;
  return JSON.stringify([a.attackers, a.pinnedAttackers, a.moverValue, a.capturedValue])
    === JSON.stringify([b.attackers, b.pinnedAttackers, b.moverValue, b.capturedValue]);
}

// Picks one edit. Tiers are ordered by distance from the relevant edit square; each tier is shuffled with the seeded RNG.
function pickIrrelevant(goodFen, move, relevantSquare, good, rng) {
  const all = candidateEdits(goodFen, move);
  const byDistance = new Map();
  for (const edit of all) {
    const d = chebyshev(edit.square, move.slice(2, 4));
    if (!byDistance.has(d)) byDistance.set(d, []);
    byDistance.get(d).push(edit);
  }
  const want = chebyshev(relevantSquare, move.slice(2, 4));
  const tiers = [...byDistance.keys()].sort((x, y) => Math.abs(x - want) - Math.abs(y - want) || x - y);
  for (const d of tiers) {
    for (const edit of shuffle(byDistance.get(d), rng)) {
      if (keepsAnswer(goodFen, move, edit, good)) return { edit, distance: d };
    }
  }
  return null;
}

async function main() {
  const { values: args } = parseArgs({
    options: {
      pairs: { type: 'string' }, out: { type: 'string' }, irrelevant: { type: 'boolean', default: false },
      'max-pairs': { type: 'string' }, seed: { type: 'string', default: '2026' },
      control: { type: 'string', default: 'none' },
    },
  });
  if (!args.pairs || !args.out) throw Error('Missing --pairs or --out');
  if (existsSync(args.out)) throw Error(`Refusing: ${args.out} exists`);
  const seed = Number(args.seed);
  const maxPairs = args['max-pairs'] === undefined ? Infinity : Number(args['max-pairs']);
  const started = Date.now();

  // Lines are read with their physical line number (1-based) so the seed is stable.
  const pairsText = readFileSync(args.pairs, 'utf8');
  const pairs = [];
  pairsText.split('\n').forEach((line, i) => { if (line.trim()) pairs.push({ lineNo: i + 1, pair: JSON.parse(line) }); });
  const selected = pairs.slice(0, maxPairs);

  // Same graph, roots, KC indices and trainer as build-chess-boards.mjs.
  guard('load');
  const graph = loadGraph(FULL);
  const roots = readNpz(FULL, ['root_ids']).root_ids;
  const indices = new Map(Array.from(roots, (root, i) => [root.toString(), i]));
  const kcs = [];
  let header;
  for await (const line of createInterface({ input: createReadStream(ANNOTATIONS), crlfDelay: Infinity })) {
    const fields = line.split('\t');
    if (!header) { header = fields; continue; }
    const index = indices.get(fields[header.indexOf('root_id')]);
    if (index !== undefined && fields[header.indexOf('cell_class')] === 'Kenyon_Cell') kcs.push(index);
  }
  const kcIndices = [...new Set(kcs)].sort((a, b) => a - b);
  assert.equal(kcIndices.length, COLUMNS, 'Expected 5177 Kenyon cells');
  const retina = loadRetina(FULL);
  // Phase A control wirings (seed 1), used by the control-wiring readout; 'none' is the real graph.
  const eyeCells = [...new Set(retina.retina_idx)].sort((a, b) => a - b);
  const wiring = args.control === 'none' ? graph
    : args.control === 'eyes-to-kenyon' ? eyesToKenyon(graph, kcIndices, eyeCells, 1).graph
    : args.control === 'shuffled' ? shuffleWiring(graph, 1).graph
    : (() => { throw Error(`Unknown control ${args.control}`); })();
  const model = new SparseTrainer(wiring, { steps: 8, inputDim: 1, outputs: 1, seed: 47 });
  const kcPass = stimulation => {
    guard('kc');
    model.forward([0], stimulation);
    return Float32Array.from(kcIndices, i => model.h[model.steps][i]);
  };

  const eyeV2 = createEyesV2(retina);
  const gaze = createEyesGaze(retina);
  const neuronIndex = [...new Set(retina.retina_idx)].sort((a, b) => a - b);
  const position = new Map(neuronIndex.map((n, k) => [n, k]));
  const dense = stimulation => {
    const row = new Float32Array(neuronIndex.length);
    for (const { index, current } of stimulation) row[position.get(index)] += current;
    return row;
  };

  mkdirSync(args.out, { recursive: true });
  const fd = {
    rows: openSync(`${args.out}/rows.jsonl`, 'w'),
    eyeV2: openSync(`${args.out}/eye-v2.f32`, 'w'),
    eyeGaze: openSync(`${args.out}/eye-gaze.f32`, 'w'),
    kcV2: openSync(`${args.out}/kc-v2.f32`, 'w'),
    kcGaze: openSync(`${args.out}/kc-gaze.f32`, 'w'),
  };
  writeFileSync(`${args.out}/eye-index.json`, JSON.stringify(neuronIndex) + '\n');
  const counts = { pairs: selected.length, boards: 0, written: 0, missingIrrelevant: 0, byRole: {} };
  let rowNo = 0; // count of boards that wrote .f32 rows

  const writeBoard = (entry, fen, role, editInfo) => {
    const eyeV2Stim = eyeV2.encode(fen, entry.move).stimulation;
    const gazeStim = gaze.encode(fen, entry.move).stimulation;
    const kcV2 = kcPass(eyeV2Stim);
    const kcGaze = kcPass(gazeStim);
    const pairRecord = {
      pair: entry.lineNo, gameId: entry.pair.gameId, role, fen, move: entry.pair.move,
      edit: editInfo?.edit ?? null, editDistance: editInfo?.distance ?? null,
      relevantEditDistance: entry.relevantDistance, missing: false, row: rowNo,
    };
    writeSync(fd.rows, JSON.stringify(pairRecord) + '\n');
    writeSync(fd.eyeV2, Buffer.from(dense(eyeV2Stim).buffer));
    writeSync(fd.eyeGaze, Buffer.from(dense(gazeStim).buffer));
    writeSync(fd.kcV2, Buffer.from(kcV2.buffer));
    writeSync(fd.kcGaze, Buffer.from(kcGaze.buffer));
    rowNo++;
    counts.written++;
    counts.byRole[role] = (counts.byRole[role] ?? 0) + 1;
  };

  let boards = 0;
  const progress = () => {
    boards++;
    counts.boards = boards;
    if (boards % 50 === 0) console.log(`${boards} boards, ${((Date.now() - started) / 1000).toFixed(1)} s`);
  };

  for (const entry of selected) {
    const p = entry.pair;
    const move = p.move;
    entry.relevantDistance = chebyshev(p.edit.square, move.slice(2, 4));
    entry.move = move;
    const relevantSquare = p.edit.square;
    writeBoard(entry, p.good.fen, 'good', null);
    progress();
    writeBoard(entry, p.bad.fen, 'bad', null);
    progress();
    if (args.irrelevant) {
      const landing = certifyLandingSquare(new Chess(p.good.fen), move);
      const good = { landing, retentionStatus: certifyCaptureRetention(new Chess(p.good.fen), move).status };
      const rng = mulberry32((seed + entry.lineNo) >>> 0);
      const picked = pickIrrelevant(p.good.fen, move, relevantSquare, good, rng);
      if (picked) {
        const fen = applyEdit(p.good.fen, picked.edit);
        writeBoard(entry, fen, 'irrelevant', { edit: picked.edit, distance: picked.distance });
      } else {
        counts.missingIrrelevant++;
        writeSync(fd.rows, JSON.stringify({ pair: entry.lineNo, gameId: p.gameId, role: 'irrelevant',
          fen: null, move, edit: null, editDistance: null, relevantEditDistance: entry.relevantDistance,
          missing: true, row: null }) + '\n');
      }
      progress();
    }
  }
  for (const f of Object.values(fd)) closeSync(f);

  const seconds = (Date.now() - started) / 1000;
  counts.seconds = seconds;
  counts.secondsPerBoard = counts.boards ? seconds / counts.boards : 0;
  writeFileSync(`${args.out}/meta.json`, JSON.stringify({
    inputSha256: sha256(readFileSync(args.pairs)),
    scriptSha256: sha256(SCRIPT_BYTES),
    arguments: { pairs: args.pairs, out: args.out, irrelevant: args.irrelevant, maxPairs: args['max-pairs'] ?? null, seed, control: args.control },
    neuronCount: neuronIndex.length, kenyonCells: COLUMNS, counts,
  }, null, 2) + '\n');
  console.log(JSON.stringify(counts));
}

main().catch(error => { console.error(error.message); process.exit(1); });
