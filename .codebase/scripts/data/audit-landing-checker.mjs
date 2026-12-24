// Audits the teacher's checker against two independent sources: Stockfish's legal moves and the separate board geometry in board-geometry.mjs.
// Usage: node audit-landing-checker.mjs --engine EXE --out DIR [--games PGN]... [--pairs JSONL]... [--moves 10000] [--seed 20261224]
// It reads train and development games only. It writes summary.json and mismatches.jsonl, and exits 1 on any mismatch.
import { createHash } from 'node:crypto';
import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join, resolve } from 'node:path';
import { pathToFileURL } from 'node:url';
import { parseArgs } from 'node:util';
import { Chess } from 'chess.js';
import { StockfishOpponent } from '../../src/evaluation-and-performance/stockfish-opponent.mjs';
import { geometry, parseBoard } from '../../src/search-and-feedback/board-geometry.mjs';
import { replayGame, restartSplit } from '../../src/puzzle-learning/twin-pair-generator-v1.mjs';
import { SETS } from '../../src/puzzle-learning/phase-pairs-v1.mjs';
import { certifyLandingSquare, combinedAnswer } from '../../src/search-and-feedback/landing-square-certificate.mjs';

const VALUE = { p: 1, n: 3, b: 3, r: 5, q: 9 };
const uciOf = m => m.from + m.to + (m.promotion ?? '');

async function engineView(engine, fen, move) {
  engine.send(`position fen ${fen} moves ${move}`);
  let after; const replies = [];
  await engine.command('d', line => { if (line.startsWith('Fen: ')) after = line.slice(5); return line.startsWith('Checkers:'); });
  await engine.command('go perft 1', line => {
    const reply = line.match(/^([a-h][1-8][a-h][1-8][qrbn]?): 1$/);
    if (reply) replies.push(reply[1]);
    return line.startsWith('Nodes searched');
  });
  return { after, replies: replies.sort() };
}

const same = (x, y) => JSON.stringify(x) === JSON.stringify(y);

export async function auditMove(engine, fen, move) {
  const board = new Chess(fen), { certificate: c } = certifyLandingSquare(board, move);
  const { after, replies } = await engineView(engine, fen, move);
  const target = move.slice(2, 4), g = geometry(after)(target), before = parseBoard(fen);
  const recaptures = replies.filter(r => r.slice(2, 4) === target);
  const mover = VALUE[before.get(move.slice(0, 2)).toLowerCase()];
  const enPassant = before.get(move.slice(0, 2)).toLowerCase() === 'p' && move[0] !== move[2] && !before.has(target);
  const captured = before.has(target) ? VALUE[before.get(target).toLowerCase()] : enPassant ? 1 : 0;
  const wrong = [];
  if (!same(c.replies, replies)) wrong.push('replies');
  if (!same(c.recaptures, recaptures)) wrong.push('recaptures');
  if (!same([...new Set(recaptures.map(r => r.slice(0, 2)))].sort(), g.capturers)) wrong.push('geometry against engine');
  if (!same(c.attackers, g.attackers)) wrong.push('attackers');
  if (!same(c.pinnedAttackers, g.pinned)) wrong.push('pinned attackers');
  if (c.inCheckAfter !== g.inCheck) wrong.push('check');
  if (c.moverValue !== mover || c.capturedValue !== captured || c.capture !== captured > 0) wrong.push('values');
  if ((combinedAnswer(c) === 'good') !== (!recaptures.length || (captured > 0 && captured >= mover))) wrong.push('combined answer');
  // A pawn that has just moved two squares can be lost en passant, away from its landing square.
  const file = move[0], step = Number(move[3]) - Number(move[1]);
  const passed = before.get(move.slice(0, 2)).toLowerCase() === 'p' && Math.abs(step) === 2;
  const middle = file + (Number(move[1]) + step / 2);
  const lostEnPassant = passed && replies.some(r => r.slice(2, 4) === middle && r[0] !== file
    && parseBoard(after).get(r.slice(0, 2)).toLowerCase() === 'p');
  const kept = !recaptures.length;
  return { wrong, lostEnPassant, c, answer: kept ? 'good' : 'bad', combined: kept || (captured > 0 && captured >= mover) ? 'good' : 'bad' };
}

async function main() {
  const { values: v } = parseArgs({ options: { engine: { type: 'string' }, out: { type: 'string' },
    games: { type: 'string', multiple: true, default: [] }, pairs: { type: 'string', multiple: true, default: [] },
    moves: { type: 'string', default: '10000' }, seed: { type: 'string', default: '20261224' } } });
  const order = text => createHash('sha256').update(`${v.seed}:${text}`).digest('hex');
  const items = [];
  for (const file of v.games) for (const pgn of readFileSync(file, 'utf8').split(/\r?\n\r?\n(?=\[Event )/)) {
    const id = pgn.match(/\[(?:Site "https:\/\/lichess\.org\/|GameId ")(\w{8})/)?.[1];
    if (!id) throw Error('Game without an ID');
    if (!['train', 'development'].includes(restartSplit(id))) throw Error('Locked game refused');
    for (const { ply, fen } of replayGame(pgn)) items.push({ source: 'game', fen, key: order(`${id}:${ply}`) });
  }
  // One random non-king move from each sampled position keeps the sample spread over many games.
  items.sort((x, y) => (x.key < y.key ? -1 : 1));
  const work = [];
  for (const item of items) {
    if (work.length >= Number(v.moves)) break;
    const moves = new Chess(item.fen).moves({ verbose: true }).filter(m => m.piece !== 'k').map(uciOf)
      .sort((x, y) => (order(item.key + x) < order(item.key + y) ? -1 : 1));
    if (moves.length) work.push({ ...item, move: moves[0] });
  }
  // En passant is too rare for a random sample, so every such capture in the games is added.
  for (const { fen } of items) for (const m of new Chess(fen).moves({ verbose: true }))
    if (m.isEnPassant()) work.push({ source: 'game', fen, move: uciOf(m) });
  for (const file of v.pairs) for (const line of readFileSync(file, 'utf8').split('\n').filter(Boolean)) {
    const p = JSON.parse(line);
    for (const side of ['good', 'bad']) work.push({ source: 'pair', fen: p[side].fen, move: p.move, label: side,
      rule: SETS[p.set]?.task === 'combined' ? 'combined' : 'answer' });
  }
  const engine = new StockfishOpponent(resolve(v.engine));
  const count = { moves: 0, fromGames: 0, fromPairs: 0, recapturable: 0, withPinnedAttacker: 0, opponentInCheck: 0,
    enPassantMoves: 0, promotions: 0, doublePushLostEnPassant: 0, pairLabelsWrong: 0, mismatches: 0 };
  const bad = [];
  try {
    await engine.initialize();
    for (const { source, fen, move, label, rule } of work) {
      const r = await auditMove(engine, fen, move)
        .catch(error => { throw Error(`Audit stopped at ${fen} ${move} (${source}): ${error.message}`); });
      if (label && label !== r[rule]) { count.pairLabelsWrong += 1; r.wrong.push('pair label'); }
      count.moves += 1; count[source === 'game' ? 'fromGames' : 'fromPairs'] += 1;
      count.recapturable += r.c.recaptures.length > 0; count.withPinnedAttacker += r.c.pinnedAttackers.length > 0;
      count.opponentInCheck += r.c.inCheckAfter; count.promotions += move.length === 5;
      count.enPassantMoves += r.c.capture && !parseBoard(fen).has(move.slice(2, 4));
      count.doublePushLostEnPassant += r.lostEnPassant;
      if (r.wrong.length) { count.mismatches += 1; bad.push({ fen, move, source, wrong: r.wrong }); }
    }
  } finally { engine.child.kill(); }
  mkdirSync(v.out, { recursive: true });
  writeFileSync(join(v.out, 'summary.json'), JSON.stringify({ engine: engine.name, seed: v.seed, games: v.games, pairs: v.pairs, ...count }, null, 1));
  writeFileSync(join(v.out, 'mismatches.jsonl'), bad.map(b => JSON.stringify(b) + '\n').join(''));
  console.log(JSON.stringify(count));
  process.exitCode = bad.length ? 1 : 0;
}

if (process.argv[1] && import.meta.url === pathToFileURL(resolve(process.argv[1])).href) await main();
