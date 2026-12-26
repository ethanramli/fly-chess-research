// Re-verifies a board folder's chess certificates from their stored proofs. It certifies nothing.
// Run from the repository root:
//   node .codebase/scripts/neural-learning/replay-chess-certificates.mjs --folder DIR [--limit N]
import { createHash } from 'node:crypto';
import { createReadStream, readFileSync, writeFileSync } from 'node:fs';
import { createInterface } from 'node:readline';
import { parseArgs } from 'node:util';
import { fileURLToPath } from 'node:url';
import { MAX_REPLIES, TASK, positionId, replayPosition } from '../../src/neural-learning/engineered-memory-v4-ledger.mjs';
import { checkCaptureRetentionAction } from '../../src/search-and-feedback/capture-retention-action-domain.mjs';

const uciOf = move => move.from + move.to + (move.promotion ?? '');
const sha256 = buf => createHash('sha256').update(buf).digest('hex');

async function main() {
  const started = Date.now();
  const { values } = parseArgs({ options: { folder: { type: 'string' }, limit: { type: 'string' } } });
  if (!values.folder) throw Error('Usage: --folder DIR [--limit N]');
  const limit = values.limit === undefined ? null : Number(values.limit);
  if (limit !== null && !(Number.isInteger(limit) && limit > 0)) throw Error('--limit must be a positive integer');
  const dir = values.folder;

  const positionsBuf = readFileSync(`${dir}/positions.jsonl`);
  const positions = positionsBuf.toString('utf8').split('\n').filter(Boolean).map(l => JSON.parse(l));
  const selected = limit === null ? positions : positions.slice(0, limit);
  const byId = new Map(selected.map(p => [positionId(p), p]));

  // Per-position replay cache: board, verbose legal moves, and the legal UCI set.
  const replayed = new Map();
  const contextFor = id => {
    if (!replayed.has(id)) {
      const { board } = replayPosition(byId.get(id));
      replayed.set(id, { board, fen: board.fen(), moves: board.moves({ verbose: true }) });
    }
    return replayed.get(id);
  };

  const failures = [];
  const fail = (id, uci, reason) => failures.push({ id, uci, reason });
  const counts = { positions: selected.length, lines: 0, checked: 0, passed: 0, failed: 0, unknown: 0, byCategory: { safe: 0, unsafe: 0, quiet: 0, unknown: 0 } };
  const seen = new Map(); // id -> Set of uci seen in certificates.jsonl

  // Hash and parse certificates.jsonl in one pass.
  const certStream = createReadStream(`${dir}/certificates.jsonl`);
  const certHash = createHash('sha256');
  certStream.on('data', chunk => certHash.update(chunk));
  const rl = createInterface({ input: certStream, crlfDelay: Infinity });
  for await (const raw of rl) {
    if (!raw.trim()) continue;
    const line = JSON.parse(raw);
    if (line.kind === 'verifier') continue;
    counts.lines++;
    if (!byId.has(line.id)) {
      if (limit === null) fail(line.id, line.uci, 'certificate line for a position not in positions.jsonl');
      continue;
    }
    const ids = seen.get(line.id) ?? new Set();
    seen.set(line.id, ids);
    if (ids.has(line.uci)) { fail(line.id, line.uci, 'duplicate certificate line'); continue; }
    ids.add(line.uci);

    const ctx = contextFor(line.id);
    const move = ctx.moves.find(m => uciOf(m) === line.uci);
    if (!move) { fail(line.id, line.uci, 'move is not legal in the replayed position'); continue; }
    if (line.category in counts.byCategory) counts.byCategory[line.category]++;

    const proof = line.proof ?? null;
    if (proof === null) {
      counts.unknown++;
      if (!(move.piece === 'k' && move.captured)) fail(line.id, line.uci, 'no proof but not a king capture');
      else if (line.category !== 'unknown') fail(line.id, line.uci, `no proof but category is ${line.category}`);
      else counts.passed++;
      continue;
    }
    if (proof.status === 'unknown') {
      counts.unknown++;
      if (line.category !== 'unknown') fail(line.id, line.uci, `unknown proof but category is ${line.category}`);
      else counts.passed++;
      continue;
    }

    counts.checked++;
    let result;
    try {
      result = checkCaptureRetentionAction(ctx.board, line.uci, TASK, proof, { maxReplies: MAX_REPLIES });
    } catch (e) {
      fail(line.id, line.uci, `check threw: ${e.message}`);
      counts.failed++;
      continue;
    }
    if (ctx.board.fen() !== ctx.fen) { fail(line.id, line.uci, 'check changed the board'); counts.failed++; continue; }
    const want = proof.status === 'success' ? 'safe' : proof.status === 'failure' ? (move.captured ? 'unsafe' : 'quiet') : null;
    const problems = [];
    if (want === null) problems.push(`unexpected proof status ${proof.status}`);
    if (result.verified !== true) problems.push('check not verified');
    if (result.status !== proof.status) problems.push(`check status ${result.status} differs from proof status ${proof.status}`);
    if (line.status !== proof.status) problems.push(`stored status ${line.status} differs from proof status ${proof.status}`);
    if (proof.certificateSha256 !== line.certificateSha256) problems.push('stored certificateSha256 differs from proof');
    if (line.category !== want) problems.push(`category ${line.category} should be ${want}`);
    if (problems.length) { fail(line.id, line.uci, problems.join('; ')); counts.failed++; }
    else counts.passed++;
  }

  // Coverage: every legal move of every selected position has exactly one certificate line, and no extras.
  for (const [id, p] of byId) {
    const { legal } = replayPosition(p);
    const fileUcis = p.moves.map(m => m.uci).sort();
    if (fileUcis.length !== legal.length || fileUcis.some((u, i) => u !== legal[i])) {
      fail(id, null, 'positions.jsonl legal move set differs from replay');
    }
    const ids = seen.get(id) ?? new Set();
    for (const uci of legal) if (!ids.has(uci)) fail(id, uci, 'legal move has no certificate line');
    for (const uci of ids) if (!legal.includes(uci)) fail(id, uci, 'certificate line for an illegal move');
  }
  counts.failed = failures.length;

  const report = {
    counts,
    firstFailures: failures.slice(0, 10),
    scriptSha256: sha256(readFileSync(fileURLToPath(import.meta.url))),
    certificatesSha256: certHash.digest('hex'),
    positionsSha256: sha256(positionsBuf),
  };
  writeFileSync(`${dir}/certificate-replay.json`, JSON.stringify(report, null, 2) + '\n');
  console.log(JSON.stringify(counts));
  for (const f of report.firstFailures) console.log(`FAIL ${f.id} ${f.uci ?? '-'}: ${f.reason}`);
  console.log(`scriptSha256 ${report.scriptSha256}`);
  console.log(`seconds ${((Date.now() - started) / 1000).toFixed(1)}`);
  process.exitCode = failures.length > 0 ? 1 : 0;
}

await main();
