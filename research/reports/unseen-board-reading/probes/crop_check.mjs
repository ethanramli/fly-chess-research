// How often would an 8x8 landing-square window hide the opponent piece that can capture back?
// The window puts the landing square on the fourth file and rank (offsets -3..+4), as in the probes.
// Read-only: the 760 training boards and their certificates. Prints one JSON summary.
import { readFileSync } from 'node:fs';
import { Chess } from 'chess.js';

const dir = process.argv[2];
const lines = f => readFileSync(`${dir}/${f}`, 'utf8').split('\n').filter(Boolean).map(JSON.parse);
const fens = new Map(lines('positions.jsonl').map(p => [`${p.gameId}:${p.ply}`, p.fen]));
const inWin = d => d >= -3 && d <= 4;
const n = { captures: 0, unsafe: 0, allHidden: 0, someHidden: 0, safe: 0 };

for (const c of lines('certificates.jsonl')) {
  if (!c.uci || !['safe', 'unsafe'].includes(c.category)) continue;
  const game = new Chess(fens.get(c.id));
  const mv = game.move({ from: c.uci.slice(0, 2), to: c.uci.slice(2, 4), promotion: c.uci[4] });
  if (!mv.captured) continue;
  n.captures++;
  if (c.category === 'safe') { n.safe++; continue; }
  n.unsafe++;
  // Black's view flips ranks only, matching centred-board-v1.
  const rank = sq => (mv.color === 'b' ? 9 - Number(sq[1]) : Number(sq[1]));
  const backs = game.moves({ verbose: true }).filter(m => m.to === c.uci.slice(2, 4));
  const hidden = backs.map(m => !(inWin(m.from.charCodeAt(0) - c.uci.charCodeAt(2)) && inWin(rank(m.from) - rank(c.uci.slice(2, 4)))));
  if (hidden.some(Boolean)) n.someHidden++;
  if (hidden.length && hidden.every(Boolean)) n.allHidden++;
}
console.log(JSON.stringify(n));
