import { createRequire } from 'node:module';
import { pathToFileURL } from 'node:url';
import { readFileSync, writeFileSync } from 'node:fs';
import path from 'node:path';

const repo = 'C:/Users/ethan/Documents/fly-chess-research';
const require = createRequire(pathToFileURL(`${repo}/package.json`).href);
const { Chess } = require('chess.js');

const SP = path.dirname(new URL(import.meta.url).pathname.replace(/^\/([A-Za-z]:)/, '$1'));
const DATA = `${repo}/runs/restart-data-2026-12-09/boards-train-1201-1600`;
const VAL = { p: 1, n: 3, b: 3, r: 5, q: 9, k: 100 };

const pos = readFileSync(`${DATA}/positions.jsonl`, 'utf8')
  .split('\n').filter(l => l.trim()).map(l => JSON.parse(l));

const items = [];
let nBoards = 0;
let nItems = 0;
const seen = new Set();

for (const p of pos) {
  nBoards++;
  for (const m of p.moves) {
    if (m.outcome !== 'safe' && m.outcome !== 'unsafe') continue;
    nItems++;
    const board = `${p.gameId}:${p.ply}`;
    const key = `${board}|${m.uci}`;
    if (seen.has(key)) throw new Error(`duplicate ${key}`);
    seen.add(key);

    const game = new Chess(p.fen);
    const mover = game.turn();
    const opp = mover === 'w' ? 'b' : 'w';
    const from = m.uci.slice(0, 2);
    const to = m.uci.slice(2, 4);
    const promo = m.uci.length === 5 ? m.uci[4] : undefined;

    // mover and captured values, read from the position before the move
    const pre = game.get(from);
    let moverValue = VAL[pre.type];
    if (promo) moverValue = VAL.p; // promotion: moving piece counted as pawn
    let capturedValue = 0;
    const target = game.get(to);
    if (target) capturedValue = VAL[target.type];
    else if (pre.type === 'p' && from[0] !== to[0]) capturedValue = VAL.p; // en passant

    const res = game.move({ from, to, promotion: promo });
    if (!res) throw new Error(`illegal move ${key} in ${p.fen}`);

    // opponent to move: legal captures landing on `to`
    const oppCaps = game.moves({ verbose: true }).filter(x => x.to === to && x.captured !== undefined);
    let attacked = oppCaps.length > 0;
    let cheapest = 0;
    let defended = null;
    if (attacked) {
      cheapest = Math.min(...oppCaps.map(x => VAL[x.piece]));
      const cheapMove = oppCaps.find(x => VAL[x.piece] === cheapest);
      game.move({ from: cheapMove.from, to: cheapMove.to, promotion: cheapMove.promotion });
      // mover to move: legal recapture on `to`
      defended = game.moves({ verbose: true }).some(x => x.to === to && x.captured !== undefined);
    } else {
      // not attacked: does the mover have another piece attacking `to`?
      defended = game.isAttacked(to, mover);
    }

    const gain = capturedValue - moverValue;
    items.push({ board, uci: m.uci, outcome: m.outcome, attacked, cheapest, defended, moverValue, capturedValue, gain });
  }
}

writeFileSync(`${SP}/concepts.json`, JSON.stringify({ items }));

const count = (f) => items.filter(f).length;
console.log(`boards ${nBoards}, safe/unsafe items ${nItems}`);
console.log(`outcome safe ${count(i => i.outcome === 'safe')}, unsafe ${count(i => i.outcome === 'unsafe')}`);
console.log(`attacked true ${count(i => i.attacked)}, false ${count(i => !i.attacked)}`);
console.log(`gain>=0 true ${count(i => i.gain >= 0)}, false ${count(i => i.gain < 0)}`);
console.log(`defended true ${count(i => i.defended === true)}, false ${count(i => i.defended === false)}, null ${count(i => i.defended === null)}`);
console.log('cross-tab outcome x attacked (safe/unsafe rows; attacked F/T cols):');
for (const o of ['safe', 'unsafe']) {
  console.log(`  ${o}: attacked=false ${count(i => i.outcome === o && !i.attacked)}, attacked=true ${count(i => i.outcome === o && i.attacked)}`);
}
console.log('cross-tab outcome x (gain>=0):');
for (const o of ['safe', 'unsafe']) {
  console.log(`  ${o}: gain<0 ${count(i => i.outcome === o && i.gain < 0)}, gain>=0 ${count(i => i.outcome === o && i.gain >= 0)}`);
}
