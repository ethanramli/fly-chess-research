import { test } from 'node:test';
import assert from 'node:assert/strict';
import { existsSync, mkdtempSync, readFileSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { spawnSync } from 'node:child_process';

const SCRIPT = '.codebase/scripts/neural-learning/replay-chess-certificates.mjs';
// Laptop-only fixture: skipped when absent (for example on GitHub).
const SOURCE = 'C:/Users/ethan/AppData/Local/Temp/claude/s/114230917329/scratchpad/boards-dry2';
const SKIP = existsSync(`${SOURCE}/positions.jsonl`) ? false : 'laptop-only fixture folder is absent';

// Builds a one-position folder: the first position and its certificate lines plus the verifier header.
function makeFixture(tamper) {
  const dir = mkdtempSync(join(tmpdir(), 'replay-certs-'));
  const position = readFileSync(`${SOURCE}/positions.jsonl`, 'utf8').split('\n').find(Boolean);
  const { gameId, ply } = JSON.parse(position);
  const id = `${gameId}:${ply}`;
  const lines = readFileSync(`${SOURCE}/certificates.jsonl`, 'utf8').split('\n').filter(Boolean);
  const kept = lines.filter(l => JSON.parse(l).kind === 'verifier' || JSON.parse(l).id === id);
  if (tamper) {
    const i = kept.findIndex(l => JSON.parse(l).id === id);
    const line = JSON.parse(kept[i]);
    line.certificateSha256 = '0'.repeat(64);
    kept[i] = JSON.stringify(line);
  }
  writeFileSync(join(dir, 'positions.jsonl'), position + '\n');
  writeFileSync(join(dir, 'certificates.jsonl'), kept.join('\n') + '\n');
  return dir;
}

function run(dir) {
  return spawnSync(process.execPath, [SCRIPT, '--folder', dir], { encoding: 'utf8' });
}

test('replay passes on an untampered one-position folder and writes the report', { skip: SKIP }, () => {
  const dir = makeFixture(false);
  const result = run(dir);
  assert.equal(result.status, 0, result.stdout + result.stderr);
  const report = JSON.parse(readFileSync(join(dir, 'certificate-replay.json'), 'utf8'));
  assert.equal(report.counts.failed, 0);
  assert.equal(report.counts.positions, 1);
});

test('replay fails when a stored certificate hash is tampered', { skip: SKIP }, () => {
  const dir = makeFixture(true);
  const result = run(dir);
  assert.equal(result.status, 1);
  assert.match(result.stdout, /stored certificateSha256 differs from proof/);
});
