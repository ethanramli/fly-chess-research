import { test } from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import { pairForGame } from '../../scripts/data/seal-locked-pairs.mjs';
import { KINDS } from '../../src/puzzle-learning/twin-kind-v1.mjs';

const SCRIPT = fileURLToPath(new URL('../../scripts/data/seal-locked-pairs.mjs', import.meta.url));
const PGN = '[Event "x"]\n[Site "https://lichess.org/abcdefgh"]\n\n1. e4 d5 2. exd5 *\n';

test('pairForGame returns the first capture with a pair whose kind has room', () => {
  const pair = pairForGame(PGN, () => true);
  assert.ok(pair, 'exd5 has a twin');
  assert.equal(pair.move, 'e4d5');
  assert.deepEqual(pair.history, ['e2e4', 'd7d5']);
  assert.ok(KINDS.includes(pair.kind));
  assert.notEqual(pair.good.fen, pair.bad.fen);
  const only = pairForGame(PGN, kind => kind !== pair.kind);
  assert.ok(only === null || only.kind !== pair.kind, 'a full kind is never picked');
  assert.equal(pairForGame(PGN, () => false), null);
});

test('the command refuses buckets that are not locked', () => {
  assert.throws(() => execFileSync(process.execPath, [SCRIPT, '--games', 'x.pgn', '--bucket', 'train', '--out', 'y'], { stdio: 'pipe' }));
});
