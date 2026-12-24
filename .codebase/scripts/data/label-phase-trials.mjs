// Labels every legal move of a taught-board folder for the Phase B, C1 and C2 training sets.
// Rules: documentation/design/research-goals/transfer-and-combination-protocol-2026-11-03.md. The audited checker gives every answer; the fly never sees this file.
//   node label-phase-trials.mjs --boards DIR --out FILE.jsonl
// Each line: { row, game, id, uci, sets: { quiet|idea-1|idea-2|idea-3: true|false } }, where row is the line in the brain-activity cache and true means a good move.
import { readFileSync, writeFileSync } from 'node:fs';
import { join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import { Chess } from 'chess.js';
import { certifyLandingSquare, combinedAnswer } from '../../src/search-and-feedback/landing-square-certificate.mjs';
import { losesEnPassant } from '../../src/puzzle-learning/phase-pairs-v1.mjs';
import { quietKind } from '../../src/puzzle-learning/quiet-kind-v1.mjs';

// The training sets a certified move belongs to. A move that mixes two ideas belongs to none of them.
export function trainingSets(c, enPassantLoss = false) {
  const sets = {}, safe = c.recaptures.length === 0, pinned = c.pinnedAttackers.length > 0;
  if (!c.capture) {
    if (enPassantLoss) return sets;
    // The five new kinds of the Phase B test stay untaught: only safe moves nobody attacks and unsafe moves of the ordinary kind.
    if (safe ? c.attackers.length === 0 : !pinned && quietKind({ move: c.move, bad: { fen: c.rootFen } }) === 'ordinary') sets.quiet = safe;
    // In check, an attacker can be unable to capture without being pinned, so those boards teach something else.
    if (c.attackers.length === 1 && !c.inCheckAfter && safe === pinned) sets['idea-2'] = safe;
    return sets;
  }
  if (pinned) return sets;
  if (c.capturedValue < c.moverValue && !(safe && c.inCheckAfter && c.attackers.length)) sets['idea-1'] = safe;
  if (!safe) sets['idea-3'] = combinedAnswer(c) === 'good';
  return sets;
}

function main(argv) {
  const arg = name => argv[argv.indexOf(name) + 1], dir = arg('--boards');
  const rows = JSON.parse(readFileSync(join(dir, 'keys.json'), 'utf8')).rows, lines = [], count = {};
  const boards = new Map(readFileSync(join(dir, 'positions.jsonl'), 'utf8').trim().split('\n').map(JSON.parse).map(p => [`${p.gameId}:${p.ply}`, p.fen]));
  rows.forEach((key, row) => {
    if (key === 'blank') return;
    const [id, uci] = key.split('|'), fen = boards.get(id), board = new Chess(fen);
    if (board.get(uci.slice(0, 2)).type === 'k') return;
    const { certificate } = certifyLandingSquare(board, uci);
    if (!certificate) return;
    const sets = trainingSets(certificate, !certificate.capture && losesEnPassant(fen, uci));
    if (!Object.keys(sets).length) return;
    lines.push(JSON.stringify({ row, game: id.split(':')[0], id, uci, sets }));
    for (const [set, good] of Object.entries(sets)) {
      const c = count[set] ??= { good: 0, bad: 0, boards: new Map() };
      c[good ? 'good' : 'bad'] += 1; c.boards.set(id, (c.boards.get(id) ?? 0) | (good ? 1 : 2));
    }
  });
  writeFileSync(arg('--out'), lines.join('\n') + '\n');
  for (const [set, c] of Object.entries(count)) console.log(set, `good ${c.good}, bad ${c.bad}, boards ${c.boards.size}, boards with both ${[...c.boards.values()].filter(v => v === 3).length}`);
}

if (process.argv[1] && resolve(process.argv[1]) === fileURLToPath(import.meta.url)) main(process.argv.slice(2));
