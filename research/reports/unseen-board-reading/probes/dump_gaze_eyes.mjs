// Gaze variant of eyes-v2: seat s shows the view square shifted so the landing square sits at seat (3,3).
// Run from the repository root: node <this file>. Writes gaze_eyes.json next to this file.
import { pathToFileURL } from 'node:url';
import { createRequire } from 'node:module';
import { writeFileSync, readFileSync } from 'node:fs';
import path from 'node:path';
const repo = 'C:/Users/ethan/Documents/fly-chess-research';
const require = createRequire(`${repo}/package.json`);
const { Chess } = require('chess.js');
const mod = await import(pathToFileURL(`${repo}/.codebase/src/chess-input/eyes-v2.mjs`).href);
const { loadRetina, createEyesV2 } = mod;
const SP = path.dirname(new URL(import.meta.url).pathname.replace(/^\/([A-Za-z]:)/, '$1'));
const DATA = `${repo}/runs/restart-data-2026-12-09/boards-train-1201-1600`;

const MOVER = 1, OPPONENT = 0.5, MARK = 0.5, CAPTURED = 0.25; // same constants as eyes-v1 and eyes-v2
const TYPES = 'pnbrqk';

// Reuse eyes-v1 through eyes-v2 for the retina, pictures and captured-piece ink (v1 is not re-implemented here).
const retina = loadRetina(`${repo}/.cache/full.npz`);
const v2 = createEyesV2(retina);
const v1 = v2; // v2.pictureInk is the v1 picture ink (same retina, same pictures)
const { retina_idx, retina_square } = retina;
const n = retina_idx.length;
const inkOf = type => v1.pictureInk(type);

// Gaze encoder. Mover's view: rank flipped when Black moves, files not mirrored (as eyes-v1).
function encodeGaze(fen, uci) {
  const board = new Chess(fen);
  const move = board.moves({ verbose: true }).find(m => m.from + m.to + (m.promotion ?? '') === uci);
  if (!move) throw Error('Illegal eye action');
  const mover = board.turn();
  const after = new Chess(fen);
  after.move(move);
  const viewOf = sq => ({ f: 'abcdefgh'.indexOf(sq[0]), r: mover === 'w' ? Number(sq[1]) - 1 : 8 - Number(sq[1]) });
  const boardOf = (f, r) => 'abcdefgh'[f] + (mover === 'w' ? r + 1 : 8 - r);
  const L = viewOf(move.to);
  // Gaze square of each seat: view (Lf + seatFile - 3, Lr + seatRank - 3); null when off the board.
  const squareOfK = k => {
    const s = retina_square[k];
    const f = L.f + (s % 8) - 3;
    const r = L.r + Math.floor(s / 8) - 3;
    if (f < 0 || f > 7 || r < 0 || r > 7) return null;
    return boardOf(f, r);
  };
  const squares = Array.from({ length: n }, (_, k) => squareOfK(k));
  const current = new Map();
  if (move.captured) {
    const removed = move.flags.includes('e') ? move.to[0] + move.from[1] : move.to;
    const ink = inkOf(move.captured);
    for (let k = 0; k < n; k++) {
      if (squares[k] === removed) current.set(retina_idx[k], (current.get(retina_idx[k]) ?? 0) + CAPTURED * ink[k]);
    }
  }
  const stimulation = [];
  for (let k = 0; k < n; k++) {
    const q = squares[k];
    if (q === null) continue;
    const piece = after.get(q);
    const ink = piece ? inkOf(piece.type) : null;
    const pieceInk = piece ? (piece.color === mover ? MOVER : OPPONENT) * ink[k] : 0;
    const c = (current.get(retina_idx[k]) ?? 0) + pieceInk + (q === move.from || q === move.to ? MARK : 0);
    if (c > 0) stimulation.push({ index: retina_idx[k], current: c });
  }
  return { stimulation };
}

const pos = readFileSync(`${DATA}/positions.jsonl`, 'utf8').split('\n').filter(l => l.trim()).map(l => JSON.parse(l));
const idx = new Set();
const items = [];
let nMoves = 0, nSafe = 0, nUnsafe = 0, activeSum = 0;
for (const p of pos) {
  for (const m of p.moves) {
    if (m.outcome !== 'safe' && m.outcome !== 'unsafe') continue;
    nMoves++;
    if (m.outcome === 'safe') nSafe++; else nUnsafe++;
    const { stimulation } = encodeGaze(p.fen, m.uci);
    const stim = stimulation.map(s => [s.index, s.current]);
    for (const [i] of stim) idx.add(i);
    activeSum += stim.length;
    items.push({ board: `${p.gameId}:${p.ply}`, uci: m.uci, outcome: m.outcome, stim });
  }
}
const indices = [...idx].sort((a, b) => a - b);
writeFileSync(`${SP}/gaze_eyes.json`, JSON.stringify({ indices, items }));
console.log(`boards ${pos.length}, scoreable moves ${nMoves} (safe ${nSafe}, unsafe ${nUnsafe}), unique indices ${indices.length}`);
console.log(`items ${items.length}, mean active photoreceptors per item ${(activeSum / items.length).toFixed(2)}`);
