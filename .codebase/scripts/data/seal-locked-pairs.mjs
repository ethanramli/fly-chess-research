// Builds one sealed locked set of twin pairs (restart plan: 60 pairs from 60 unrelated games, 30 familiar and 30 new kinds,
// 6 of each new kind). It prints only counts and a SHA256 code; it never prints a board, move or game id.
// Usage (repo root): node .codebase/scripts/data/seal-locked-pairs.mjs --games GAMES.pgn --bucket locked-a --out FRESH_DIR
// Games are read in file order; each game gives at most one pair: the first capture, in game order, with a pair whose kind
// still has room, new kinds tried before familiar. If any kind ends short, nothing is sealed (status "short").
import { createHash } from 'node:crypto';
import { chmodSync, existsSync, mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import { parseArgs } from 'node:util';
import { Chess } from 'chess.js';
import { makeTwinPair, replayGame, restartSplit } from '../../src/puzzle-learning/twin-pair-generator-v1.mjs';
import { findTwinPairs } from '../../src/puzzle-learning/twin-pair-search-v1.mjs';
import { NEW_KINDS, twinKind } from '../../src/puzzle-learning/twin-kind-v1.mjs';
import { targetedEdits } from './find-new-kind-pairs.mjs';

const sha256 = bytes => createHash('sha256').update(bytes).digest('hex');
const uciOf = move => move.from + move.to + (move.promotion ?? '');
const QUOTA = Object.freeze({ familiar: 30, ...Object.fromEntries(NEW_KINDS.map(kind => [kind, 6])) });
const gameIdOf = pgn => pgn.match(/^\[Site "([^"]*)"\]/m)?.[1]?.replace(/#.*$/, '').split('/').filter(Boolean).pop() ?? '';

// The pair this game gives, or null. Exported for the tests.
export function pairForGame(pgn, room) {
  if (![...NEW_KINDS, 'familiar'].some(room)) return null;
  const entries = replayGame(pgn);
  for (const [index, entry] of entries.entries()) {
    const played = new Chess(entry.fen).moves({ verbose: true }).find(m => uciOf(m) === entry.uci);
    if (!played?.captured) continue;
    const candidates = [];
    for (const edit of targetedEdits(entry.fen, entry.uci)) {
      const pair = makeTwinPair({ fen: entry.fen, move: entry.uci, edit, task: 'capture' });
      if (pair.accepted) candidates.push({ ...pair, edit });
    }
    // En passant and familiar pairs come from the general search; it runs only when one of them still has room.
    if (room('enpassant') || room('familiar')) candidates.push(...findTwinPairs({ fen: entry.fen, move: entry.uci, task: 'capture', kinds: ['recapture'], limitPerKind: 3 }).pairs);
    const kinds = candidates.map(pair => twinKind(pair));
    const kind = [...NEW_KINDS, 'familiar'].find(k => room(k) && kinds.includes(k));
    if (!kind) continue;
    const pick = kinds.indexOf(kind);
    const pair = candidates[pick];
    return { ply: entry.ply, history: entries.slice(0, index).map(e => e.uci), move: entry.uci, kind: kinds[pick],
             edit: pair.edit, good: pair.good, bad: pair.bad };
  }
  return null;
}

function main() {
  const { values: a } = parseArgs({ options: { games: { type: 'string' }, bucket: { type: 'string' }, out: { type: 'string' } } });
  if (!/^locked-(a|b|c1|c2)$/.test(a.bucket ?? '')) throw Error('--bucket must be a locked bucket');
  if (!a.games || !a.out) throw Error('Required: --games FILE --bucket locked-x --out FRESH_DIR');
  const out = resolve(a.out);
  if (existsSync(out)) throw Error('Output already exists; a locked set is built once');
  const bytes = readFileSync(resolve(a.games));
  const counts = Object.fromEntries(Object.keys(QUOTA).map(kind => [kind, 0]));
  const room = kind => counts[kind] < QUOTA[kind];
  const rows = [], skipped = { otherBucket: 0, unreadable: 0, noPair: 0 };
  for (const pgn of bytes.toString('utf8').split(/\r?\n\r?\n(?=\[Event )/).filter(c => c.trim())) {
    if (Object.keys(QUOTA).every(kind => !room(kind))) break;
    const gameId = gameIdOf(pgn);
    if (restartSplit(gameId) !== a.bucket) { skipped.otherBucket++; continue; }
    let pair;
    try { pair = pairForGame(pgn, room); } catch { skipped.unreadable++; continue; }
    if (!pair) { skipped.noPair++; continue; }
    counts[pair.kind]++;
    rows.push({ gameId, bucket: a.bucket, ...pair });
  }
  const complete = Object.keys(QUOTA).every(kind => !room(kind));
  mkdirSync(out, { recursive: true });
  const body = rows.map(r => JSON.stringify(r)).join('\n') + '\n';
  const summary = { schema: 'sealed-twin-pairs-v1', bucket: a.bucket, status: complete ? 'sealed' : 'short', counts, quota: QUOTA,
    games: rows.length, skipped, gamesSha256: sha256(bytes), scriptSha256: sha256(readFileSync(new URL(import.meta.url))),
    pairsSha256: complete ? sha256(body) : null, sealedAt: new Date().toISOString() };
  if (complete) {
    writeFileSync(join(out, 'pairs.jsonl'), body);
    chmodSync(join(out, 'pairs.jsonl'), 0o444);
  }
  writeFileSync(join(out, 'seal.json'), JSON.stringify(summary, null, 1) + '\n');
  console.log(JSON.stringify({ status: summary.status, counts, games: rows.length, pairsSha256: summary.pairsSha256 }));
}

if (resolve(process.argv[1] ?? '') === fileURLToPath(import.meta.url)) main();
