import { test } from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { existsSync, mkdtempSync, readFileSync, statSync, writeFileSync } from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = fileURLToPath(new URL('../../../', import.meta.url));
const SCRIPT = path.join(ROOT, '.codebase/scripts/neural-learning/build-twin-boards.mjs');
// Two development pairs from 2026-12-19, kept here so the test does not read a live run folder.
const TWO_PAIRS = [
  { gameId: '4XqgfMHt', bucket: 'development', ply: 6, history: [], move: 'f3d4', kind: 'recapture',
    edit: { kind: 'recapture', square: 'a4', piece: { type: 'r', color: 'b' } },
    good: { fen: 'rnbqkbnr/pp2pppp/3p4/8/3pP3/5N2/PPP2PPP/RNBQKB1R w KQkq - 0 4', certificateSha256: 'fcd78a6252694a3faf0fc9f0df9bc2c1e56c130cc181a34b0992a073ad40a113' },
    bad: { fen: 'rnbqkbnr/pp2pppp/3p4/8/r2pP3/5N2/PPP2PPP/RNBQKB1R w KQkq - 0 4', certificateSha256: 'd5ef071e019398b2235ee74f799768364ceed0d2dee14c08f0f4fc3a089b83bd' } },
  { gameId: '4XqgfMHt', bucket: 'development', ply: 34, history: [], move: 'e3d4', kind: 'recapture',
    edit: { kind: 'recapture', square: 'a1', piece: { type: 'b', color: 'b' } },
    good: { fen: '2r1k2r/1q1bppb1/p2p1np1/1p5p/3nPP2/1P2BB1P/P1PQ1NP1/2R1K1R1 w k - 0 18', certificateSha256: '3874dea9ec5e741315364b8a2f55c9dacd4079a171f8722dd4b3b7ab73023c53' },
    bad: { fen: '2r1k2r/1q1bppb1/p2p1np1/1p5p/3nPP2/1P2BB1P/P1PQ1NP1/b1R1K1R1 w k - 0 18', certificateSha256: '053fc4ed98e1868faf481e5a3bfa18a58420e44b607b4dd8b279455e4a3cc166' } },
];
const ready = existsSync(path.join(ROOT, '.cache/full.npz'));
const COLUMNS = 5177;

const dir = mkdtempSync(path.join(os.tmpdir(), 'twin-boards-'));
const pairsFile = path.join(dir, 'pairs.jsonl');
writeFileSync(pairsFile, TWO_PAIRS.map(p => JSON.stringify(p)).join('\n') + '\n');
const run = (...args) => execFileSync(process.execPath, [SCRIPT, ...args], { cwd: ROOT, stdio: 'pipe' }).toString();
const read = (out, f) => readFileSync(path.join(out, f));
const single = path.join(dir, 'single');
const sharded = path.join(dir, 'sharded');
const skip = !ready && 'needs .cache/full.npz';

test('twin board build: ids, key order, pair rows and values', { skip }, () => {
  run('--pairs', pairsFile, '--view', 'gaze', '--out', single);
  const boards = read(single, 'boards.jsonl').toString().trim().split('\n').map(JSON.parse);
  for (const b of boards) assert.equal(b.id.split(':').length, 2, b.id);
  for (const b of boards) assert.equal(b.id.split(':')[0], b.gameId);
  const keys = JSON.parse(read(single, 'keys.json')).rows;
  assert.equal(keys[0], 'blank');
  const certLines = read(single, 'certificates.jsonl').toString().trim().split('\n').map(JSON.parse);
  assert.equal(certLines[0].kind, 'verifier');
  const certs = certLines.slice(1);
  assert.deepEqual(keys.slice(1), certs.map(c => `${c.id}|${c.uci}`));
  const pairsIndex = JSON.parse(read(single, 'pairs-index.json'));
  assert.equal(pairsIndex.length, 2);
  for (const p of pairsIndex) {
    assert.equal(keys[p.goodRow], `${p.good}|${p.move}`);
    assert.equal(keys[p.badRow], `${p.bad}|${p.move}`);
    assert.equal(certs.find(c => c.id === p.good && c.uci === p.move).value, 1);
    assert.equal(certs.find(c => c.id === p.bad && c.uci === p.move).value, -1);
  }
  assert.equal(statSync(path.join(single, 'kc-cache.f32')).size, keys.length * COLUMNS * 4);
});

test('two shards merged give the same kc-cache as one process', { skip }, () => {
  run('--pairs', pairsFile, '--view', 'gaze', '--out', sharded, '--shard', '0/2');
  run('--pairs', pairsFile, '--view', 'gaze', '--out', sharded, '--shard', '1/2');
  run('--pairs', pairsFile, '--view', 'gaze', '--out', sharded, '--merge', '2');
  assert.ok(read(sharded, 'kc-cache.f32').equals(read(single, 'kc-cache.f32')), 'kc-cache differs');
});
