// The registration is checked before any connectome code is imported.
import assert from 'node:assert/strict';
import { createHash } from 'node:crypto';
import { createReadStream } from 'node:fs';
import { mkdir, readFile, rename, writeFile, appendFile } from 'node:fs/promises';
import os from 'node:os';
import { dirname, join, relative } from 'node:path';
import { createInterface } from 'node:readline';
import { parseArgs } from 'node:util';
import { measureInput, validateCutoffs } from './input-pattern-metrics.mjs';

const EXPECTED_PATHS = [
  '.codebase/scripts/chess-input/run-input-pattern-check.mjs',
  '.codebase/scripts/chess-input/input-pattern-metrics.mjs',
  '.codebase/src/runtime/graph.mjs',
  '.codebase/src/runtime/sparse-accumulator.mjs',
  '.codebase/src/supervised-baselines/trainer.mjs',
  '.codebase/src/chess-input/eyes-v1.mjs',
  '.codebase/src/chess-input/eyes-v1-pictures.json',
  '.codebase/src/chess-input/eyes-v2.mjs',
  '.codebase/src/neural-learning/fly-connections-packet-v1.mjs',
  '.codebase/src/neural-learning/memory-assay-fixture.mjs',
  '.codebase/src/search-and-feedback/puzzle-search.mjs',
  '.codebase/src/search-and-feedback/capture-retention-action-domain.mjs',
  '.codebase/src/puzzle-learning/capture-choice-positions-v1.mjs',
  '.codebase/src/puzzle-learning/twin-pair-generator-v1.mjs',
  '.codebase/src/search-and-feedback/capture-retention-certificate.mjs',
  '.codebase/src/search-and-feedback/capture-retention-certificate-check.mjs',
  '.codebase/src/search-and-feedback/landing-square-certificate.mjs',
  'package-lock.json',
];
const MODEL = Object.freeze({ steps: 8, inputDim: 1, outputs: 1, seed: 47, precision: 'float32',
  saturation: 1.5, recurrentScale: 0.9, normalization: 'row' });
const sha256 = bytes => createHash('sha256').update(bytes).digest('hex');
async function hashFile(path) {
  const digest = createHash('sha256');
  for await (const bytes of createReadStream(path)) digest.update(bytes);
  return digest.digest('hex');
}

async function main() {
  const { values: flags } = parseArgs({ options: {
    config: { type: 'string' }, 'cpu-duty': { type: 'string', default: '0.5' },
  } });
  assert(flags.config && flags['cpu-duty'] === '0.5', 'Supply the registration and use half CPU duty');
  const registrationBytes = await readFile(flags.config);
  const config = JSON.parse(registrationBytes.toString('utf8'));
  const command = ['node', ...process.execArgv, relative(process.cwd(), process.argv[1]).replaceAll('\\', '/'),
    ...process.argv.slice(2)].join(' ');
  assert(config.schema === 'input-pattern-check' && config.paused === false
    && config.approval?.exactCommand === command
    && typeof config.approval?.record === 'string' && config.approval.record,
  'Registration is paused or missing exact run approval');
  validateCutoffs(config.cutoffs);
  assert.deepEqual(config.model, MODEL, 'Use the registered untrained circuit');
  assert(config.cutoffs.activeRate < MODEL.saturation, 'The active rate must be below saturation');
  const { graph, annotations, packet, packetManifest, run } = config.paths;
  assert(typeof run === 'string' && /^runs\/input-pattern-check-[a-z0-9-]+$/.test(run), 'Use a fresh run path');
  assert(config.encoder === 'Eyes v2', 'Only the registered Eyes v2 input is supported');
  assert(config.boards === 16 && config.volume === 'Volume 2: The Classroom' && config.chapter === 'Chapter 3: To Learn',
    'Unexpected board count or research question');
  for (const path of [...new Set([...EXPECTED_PATHS, graph, annotations, packet, packetManifest])]) {
    const expected = config.pins?.[path];
    assert(typeof path === 'string' && /^[a-f0-9]{64}$/.test(expected ?? ''), 'Missing pin: ' + path);
    assert.equal(await hashFile(path), expected, 'Changed input: ' + path);
  }

  const packetInfo = JSON.parse(await readFile(packetManifest, 'utf8'));
  assert(packetInfo.purpose === 'development' && packetInfo.sealedScope?.sealed === false,
    'Use the registered development packet only');
  const { verifyPacketBoard, inputHash } = await import('../../src/neural-learning/fly-connections-packet-v1.mjs');
  const records = [], positions = new Set(), games = new Set();
  let packetRows = 0;
  for await (const line of createInterface({ input: createReadStream(packet), crlfDelay: Infinity })) {
    if (!line.trim()) continue;
    assert(++packetRows <= 128 && line.length <= 1048576, 'Packet exceeds its registered bounds');
    const entry = JSON.parse(line);
    if (!['A', 'B'].includes(entry.group)) continue;
    const { board, legal } = verifyPacketBoard(entry);
    const position = board.fen().split(' ')[0];
    assert(!positions.has(position) && !games.has(entry.gameId), 'A board or game occurs twice');
    positions.add(position);
    games.add(entry.gameId);
    const safe = legal.find(move => entry.proofs[move].status === 'success');
    const unsafe = legal.find(move => entry.proofs[move].status === 'failure');
    assert(safe && unsafe && entry.eyesIdentity === packetInfo.eyesIdentity, 'Missing certified capture or Eyes v2 binding');
    records.push({ id: entry.boardId, fen: entry.fen, position, family: entry.gameId,
      split: entry.group === 'A' ? 'fit' : 'test', safe, unsafe,
      certificate: { safe: entry.proofs[safe].certificateSha256, unsafe: entry.proofs[unsafe].certificateSha256 },
      inputHashes: entry.inputHashes });
  }
  assert(records.length === config.boards && records.filter(record => record.split === 'fit').length === config.boards / 2,
    'Expected eight fit and eight held-out development boards');
  const { Chess } = await import('chess.js');

  await mkdir(dirname(run), { recursive: true });
  await mkdir(run);
  const startedAt = new Date().toISOString();
  const start = performance.now(), cpu = process.cpuUsage();
  const idle = new Int32Array(new SharedArrayBuffer(4));
  const manifest = {
    status: 'running', pid: process.pid, argv: process.argv,
    pins: config.pins, registrationSha256: sha256(registrationBytes),
    volume: config.volume, chapter: config.chapter, encoder: config.encoder,
    startTime: startedAt, endTime: null,
  };
  async function publish(name, value) {
    const target = join(run, name);
    await writeFile(target + '.partial', JSON.stringify(value, null, 2) + '\n', { flag: 'wx' });
    await rename(target + '.partial', target);
  }
  function guard() {
    assert(process.memoryUsage().rss <= 2048 * 2 ** 20 && os.freemem() >= 256 * 2 ** 20
      && performance.now() - start <= 3600000, 'Resource guard');
  }
  await publish('manifest.json', manifest);
  try {
    guard();
    const { loadGraph, readNpz } = await import('../../src/runtime/graph.mjs');
    const { SparseTrainer } = await import('../../src/supervised-baselines/trainer.mjs');
    const { createEyesV2, loadRetina } = await import('../../src/chess-input/eyes-v2.mjs');
    const wiring = loadGraph(graph), roots = readNpz(graph, ['root_ids']).root_ids;
    const rootIndices = new Map(Array.from(roots, (root, index) => [String(root), index]));
    const kcs = new Set();
    let rootColumn, classColumn;
    for await (const line of createInterface({ input: createReadStream(annotations), crlfDelay: Infinity })) {
      if (!line) continue;
      const fields = line.split('\t');
      if (rootColumn === undefined) {
        rootColumn = fields.indexOf('root_id');
        classColumn = fields.indexOf('cell_class');
        assert(rootColumn >= 0 && classColumn >= 0, 'Missing annotation columns');
      } else if (fields[classColumn] === 'Kenyon_Cell' && rootIndices.has(fields[rootColumn])) {
        kcs.add(rootIndices.get(fields[rootColumn]));
      }
    }
    assert(kcs.size, 'No annotated Kenyon cells');
    const kcIndices = [...kcs].sort((a, b) => a - b);
    const retina = loadRetina(graph), eyes = createEyesV2(retina);
    const model = new SparseTrainer(wiring, config.model);
    const parameters = () => Object.fromEntries(Object.entries(model.params).map(([name, values]) =>
      [name, sha256(Buffer.from(values.buffer, values.byteOffset, values.byteLength))]));
    const before = parameters();
    const measured = [];
    for (const entry of records) {
      const pair = { id: entry.id, position: entry.position, family: entry.family, split: entry.split };
      for (const label of ['safe', 'unsafe']) {
        guard();
        const move = entry[label], board = new Chess(entry.fen);
        assert(eyes.identity === packetInfo.eyesIdentity && inputHash(eyes, entry.fen, move) === entry.inputHashes[move],
          'Rendered input changed for ' + entry.id + ' ' + move);
        const { stimulation } = eyes.encode(board, move);
        board.move({ from: move.slice(0, 2), to: move.slice(2, 4), promotion: move[4] });
        model.forward([0], stimulation);
        const endpoint = model.h[model.steps], currents = new Map(stimulation.map(item => [item.index, item.current]));
        pair[label] = { move, cells: kcIndices.map(index => endpoint[index]),
          raw: Array.from(retina.retina_idx, index => currents.get(index) ?? 0),
          pieces: board.board().flat().filter(Boolean).length };
        const elapsed = process.cpuUsage(cpu);
        let delay = 2 * (elapsed.user + elapsed.system) / 1000 - (performance.now() - start);
        while (delay > 0) {
          const pause = Math.min(100, delay);
          Atomics.wait(idle, 0, 0, pause);
          delay = 2 * (elapsed.user + elapsed.system) / 1000 - (performance.now() - start);
          guard();
        }
        guard();
      }
      await appendFile(join(run, 'records.jsonl'), JSON.stringify({ ...pair, certificate: entry.certificate }) + '\n');
      measured.push(pair);
    }
    assert.deepEqual(parameters(), before, 'Read-only run changed model parameters');
    const result = measureInput(measured, config.cutoffs);
    await publish('summary.json', { encoder: eyes.identity, model: model.config,
      kcIndices, retinaIndices: Array.from(retina.retina_idx), parameters: before,
      scope: 'External read-only probe on this development packet. No evidence of learning or transfer.',
      ...result });
    await publish('manifest.json', { ...manifest, status: 'complete', endTime: new Date().toISOString() });
  } catch (error) {
    await publish('manifest.json', { ...manifest, status: 'failed', endTime: new Date().toISOString(), error: error.message });
    throw error;
  }
}

main().catch(error => { console.error(error.message); process.exitCode = 1; });
