// Finds twin pairs of the new kinds (enpassant, promotion-only, king-only, revealed, blocked) from a PGN games file for one restart bucket.
// Targeted single-square edits only. Every candidate goes through makeTwinPair and is kept only if twinKind gives a new kind. Writes only a fresh output folder.
import { createHash } from 'node:crypto';
import { appendFileSync, existsSync, mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import { parseArgs } from 'node:util';
import { Chess } from 'chess.js';
import { eligibleRestartGame, makeTwinPair, replayGame, restartSplit } from '../../src/puzzle-learning/twin-pair-generator-v1.mjs';
import { findTwinPairs } from '../../src/puzzle-learning/twin-pair-search-v1.mjs';
import { NEW_KINDS, between, twinKind } from '../../src/puzzle-learning/twin-kind-v1.mjs';

const sha256 = bytes => createHash('sha256').update(bytes).digest('hex');
const uciOf = move => move.from + move.to + (move.promotion ?? '');
const FILES = 'abcdefgh';
const SQUARES = [...FILES].flatMap(f => [1, 2, 3, 4, 5, 6, 7, 8].map(r => f + r));
const SLIDERS = ['b', 'r', 'q'];
const fileIdx = s => s.charCodeAt(0) - 97;
const rankIdx = s => s.charCodeAt(1) - 49;
const inBoard = (x, y) => x >= 0 && x < 8 && y >= 0 && y < 8;
const squareOf = (x, y) => String.fromCharCode(97 + x) + (y + 1);
const noPawnOn = s => s[1] === '1' || s[1] === '8';

// Does a piece of this type and colour on s attack t, given the occupancy of board?
function attacks(type, color, s, t, board) {
  const dx = fileIdx(t) - fileIdx(s), dy = rankIdx(t) - rankIdx(s);
  if (type === 'n') return Math.abs(dx * dy) === 2;
  if (type === 'p') return Math.abs(dx) === 1 && dy === (color === 'w' ? 1 : -1);
  const line = between(type, s, t);
  return line !== null && line.every(x => !board.get(x));
}

// Targeted edits for one capture. Each edit adds or removes one piece; makeTwinPair decides which are real pairs.
export function targetedEdits(fen, move) {
  const board = new Chess(fen);
  const played = board.moves({ verbose: true }).find(m => uciOf(m) === move);
  const from = move.slice(0, 2), to = move.slice(2, 4);
  const mover = board.turn(), opp = mover === 'w' ? 'b' : 'w';
  const after = new Chess(fen);
  after.move({ from, to, promotion: played.promotion });
  const edits = [];
  const add = (square, piece) => edits.push({ kind: 'recapture', square, piece });
  const empty = s => !board.get(s);
  const oppAttackers = after.attackers(to, opp).filter(s => after.get(s).type !== 'k');
  const oppKing = SQUARES.find(s => board.get(s)?.type === 'k' && board.get(s).color === opp);

  // Revealed: empty squares on the ray from the landing square through the origin, beyond the origin, up to the first occupied square.
  const dx = Math.sign(fileIdx(from) - fileIdx(to)), dy = Math.sign(rankIdx(from) - rankIdx(to));
  const rayTypes = dx === 0 || dy === 0 ? ['r', 'q'] : ['b', 'q'];
  for (let x = fileIdx(from) + dx, y = rankIdx(from) + dy; inBoard(x, y); x += dx, y += dy) {
    const s = squareOf(x, y);
    if (!empty(s)) break;
    for (const type of rayTypes) add(s, { type, color: opp });
  }

  // Blocked: put a blocker between an opponent slider and the landing square, or remove the only piece between them.
  for (const q of SQUARES) {
    const piece = board.get(q);
    if (!piece || piece.color !== opp || !SLIDERS.includes(piece.type)) continue;
    const line = between(piece.type, q, to);
    if (!line) continue;
    for (const s of line) {
      if (!empty(s)) continue;
      add(s, { type: 'n', color: 'w' });
      add(s, { type: 'n', color: 'b' });
      if (!noPawnOn(s)) {
        add(s, { type: 'p', color: 'w' });
        add(s, { type: 'p', color: 'b' });
      }
    }
    const between1 = line.filter(s => board.get(s));
    if (between1.length === 1 && between1[0] !== from && board.get(between1[0]).type !== 'k') add(between1[0], null);
  }

  // King-only: the opponent king is next to the landing square. Remove other attackers, or put an attacker on an empty square.
  if (oppKing && Math.max(Math.abs(fileIdx(oppKing) - fileIdx(to)), Math.abs(rankIdx(oppKing) - rankIdx(to))) === 1) {
    for (const s of oppAttackers) add(s, null);
    for (const s of SQUARES) {
      if (!empty(s) || s === from) continue;
      for (const type of ['n', 'b', 'r', 'q', 'p']) {
        if (type === 'p' && noPawnOn(s)) continue;
        if (attacks(type, opp, s, to, after)) add(s, { type, color: opp });
      }
    }
  }

  // Promotion-only: the landing square is on the opponent's promotion rank. Put an opponent pawn that captures there, or remove other attackers.
  if (to[1] === (mover === 'w' ? '1' : '8')) {
    const sourceRank = String.fromCharCode(to.charCodeAt(1) + (opp === 'b' ? 1 : -1));
    for (const x of [fileIdx(to) - 1, fileIdx(to) + 1]) {
      if (!inBoard(x, 0)) continue;
      const s = String.fromCharCode(97 + x) + sourceRank;
      if (empty(s) && s !== from) add(s, { type: 'p', color: opp });
    }
    for (const s of oppAttackers) add(s, null);
  }
  return edits;
}

function gameIdOf(pgn) {
  const site = pgn.match(/^\[Site "([^"]*)"\]/m)?.[1]?.replace(/#.*$/, '');
  return site?.split('/').filter(Boolean).pop() ?? '';
}

function main() {
  const { values: args } = parseArgs({ options: {
    games: { type: 'string' }, bucket: { type: 'string' }, out: { type: 'string' },
    'old-train-ids': { type: 'string' },
    'max-games': { type: 'string', default: '100' }, 'max-seconds': { type: 'string', default: '3600' },
    'max-pairs-per-game': { type: 'string', default: '2' },
  } });
  const refuse = message => { console.error(message); process.exitCode = 2; };
  if (!['train', 'development'].includes(args.bucket)) {
    return refuse('Locked test sets are not generated by this command; they need a separately approved sealed-generation step.');
  }
  if (!args.games || !args.out) return refuse('Required: --games FILE --bucket train|development --out FRESH_DIR');
  const outPath = resolve(args.out);
  if (existsSync(outPath)) return refuse(`Output already exists; use a fresh directory: ${outPath}`);
  const maxGames = Number(args['max-games']), maxSeconds = Number(args['max-seconds']), maxPerGame = Number(args['max-pairs-per-game']);
  if (!(maxGames > 0 && maxSeconds > 0 && maxPerGame > 0)) return refuse('--max-games, --max-seconds and --max-pairs-per-game must be positive numbers');

  const gamesBytes = readFileSync(resolve(args.games));
  const oldTrainIds = new Set(args['old-train-ids']
    ? readFileSync(resolve(args['old-train-ids']), 'utf8').split(/\r?\n/).map(s => s.trim()).filter(Boolean)
    : []);
  const games = gamesBytes.toString('utf8').split(/\r?\n\r?\n(?=\[Event )/).filter(chunk => chunk.trim());
  mkdirSync(outPath, { recursive: true });
  const pairsPath = join(outPath, 'pairs.jsonl');
  const manifestPath = join(outPath, 'manifest.json');
  writeFileSync(pairsPath, '');

  const started = performance.now();
  const startedAt = new Date().toISOString();
  const counts = Object.fromEntries(NEW_KINDS.map(kind => [kind, 0]));
  const skipped = { noSite: 0, ineligible: 0, otherBucket: 0, unreadable: 0 };
  const scriptBytes = readFileSync(fileURLToPath(import.meta.url));
  const manifest = {
    schema: 'new-kind-twin-pairs-v1', status: 'running', startedAt, args, bucket: args.bucket,
    scriptSha256: sha256(scriptBytes), inputSha256: sha256(gamesBytes),
    generatorSha256: sha256(readFileSync(new URL('../../src/puzzle-learning/twin-pair-generator-v1.mjs', import.meta.url))),
    searchSha256: sha256(readFileSync(new URL('../../src/puzzle-learning/twin-pair-search-v1.mjs', import.meta.url))),
    kindSha256: sha256(readFileSync(new URL('../../src/puzzle-learning/twin-kind-v1.mjs', import.meta.url))),
  };
  const writeManifest = extra => writeFileSync(manifestPath, JSON.stringify({ ...manifest, ...extra }, null, 2) + '\n');
  writeManifest({});

  let gamesRead = 0, gamesKept = 0, pairCount = 0, stoppedBy = 'end-of-file';
  for (const pgn of games) {
    if (gamesKept >= maxGames) { stoppedBy = 'max-games'; break; }
    if ((performance.now() - started) / 1000 >= maxSeconds) { stoppedBy = 'max-seconds'; break; }
    gamesRead++;
    const id = gameIdOf(pgn);
    if (!id) { skipped.noSite++; continue; }
    if (!eligibleRestartGame(id, oldTrainIds)) { skipped.ineligible++; continue; }
    if (restartSplit(id) !== args.bucket) { skipped.otherBucket++; continue; }
    let entries;
    try {
      entries = replayGame(pgn);
    } catch {
      skipped.unreadable++;
      continue;
    }
    gamesKept++;
    const seen = new Set();
    let gamePairs = 0;
    for (const [index, entry] of entries.entries()) {
      if (gamePairs >= maxPerGame) break;
      const board = new Chess(entry.fen);
      const played = board.moves({ verbose: true }).find(m => uciOf(m) === entry.uci);
      if (!played || played.captured === undefined) continue;
      const candidates = [];
      if (played.flags.includes('e')) {
        candidates.push(...findTwinPairs({ fen: entry.fen, move: entry.uci, task: 'capture', kinds: ['recapture'], limitPerKind: 3 }).pairs);
      }
      for (const edit of targetedEdits(entry.fen, entry.uci)) {
        const pair = makeTwinPair({ fen: entry.fen, move: entry.uci, edit, task: 'capture' });
        if (pair.accepted) candidates.push({ ...pair, edit });
      }
      for (const pair of candidates) {
        if (gamePairs >= maxPerGame) break;
        const kind = twinKind(pair);
        if (!NEW_KINDS.includes(kind) || seen.has(kind)) continue;
        seen.add(kind);
        gamePairs++;
        counts[kind]++;
        pairCount++;
        const record = {
          gameId: id, bucket: args.bucket, ply: entry.ply, history: entries.slice(0, index).map(e => e.uci),
          move: entry.uci, kind, edit: pair.edit, good: pair.good, bad: pair.bad, editKind: 'recapture',
        };
        appendFileSync(pairsPath, JSON.stringify(record) + '\n');
      }
    }
    if (gamesKept % 20 === 0) {
      console.log(`games ${gamesKept} pairs ${pairCount} ${JSON.stringify(counts)} ${((performance.now() - started) / 1000).toFixed(1)}s`);
    }
  }

  writeManifest({
    status: 'done', endedAt: new Date().toISOString(), gamesRead, gamesKept, skipped, pairs: pairCount, counts,
    stoppedBy, maxPairsPerGame: maxPerGame, elapsedSeconds: Number(((performance.now() - started) / 1000).toFixed(3)),
  });
  console.log(`done games ${gamesKept} pairs ${pairCount} ${JSON.stringify(counts)}`);
}

// Run only as a command, so the sealing step can import targetedEdits.
if (resolve(process.argv[1] ?? '') === fileURLToPath(import.meta.url)) main();
