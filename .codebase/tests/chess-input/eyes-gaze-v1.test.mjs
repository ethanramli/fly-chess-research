import test from 'node:test';
import assert from 'node:assert/strict';
import { existsSync, readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { Chess } from 'chess.js';
import { createEyesGaze, windowSquares } from '../../src/chess-input/eyes-gaze-v1.mjs';
import { createEyesV2, loadRetina } from '../../src/chess-input/eyes-v2.mjs';

const realRetina = fileURLToPath(new URL('../../../.cache/full.npz', import.meta.url));
const POSITIONS = fileURLToPath(new URL('../../../runs/restart-data-2026-12-09/boards-train-1201-1600/positions.jsonl', import.meta.url));
const START = new Chess().fen();
const MIDDLEGAME = 'r2q1rk1/1b1nnpb1/pppp4/5Pp1/P1PP4/2NB1N2/1P2Q1PP/4RRK1 w - - 0 16';

// Copy of encodeGaze from research/reports/unseen-board-reading/probes/dump_gaze_eyes.mjs (that file runs top-level code on import).
function probeEncodeGaze(retina, fen, uci) {
  const { retina_idx, retina_square } = retina;
  const n = retina_idx.length;
  const v1 = createEyesV2(retina);
  const MOVER = 1, OPPONENT = 0.5, MARK = 0.5, CAPTURED = 0.25;
  const inkOf = type => v1.pictureInk(type);
  const board = new Chess(fen);
  const move = board.moves({ verbose: true }).find(m => m.from + m.to + (m.promotion ?? '') === uci);
  if (!move) throw Error('Illegal eye action');
  const mover = board.turn();
  const after = new Chess(fen);
  after.move(move);
  const viewOf = sq => ({ f: 'abcdefgh'.indexOf(sq[0]), r: mover === 'w' ? Number(sq[1]) - 1 : 8 - Number(sq[1]) });
  const boardOf = (f, r) => 'abcdefgh'[f] + (mover === 'w' ? r + 1 : 8 - r);
  const L = viewOf(move.to);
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

// Real FENs from the restart data when present, otherwise the start position and one middlegame position.
function testFens() {
  if (!existsSync(POSITIONS)) return [START, MIDDLEGAME];
  return readFileSync(POSITIONS, 'utf8').split('\n').filter(l => l.trim()).slice(0, 2)
    .map(l => JSON.parse(l).fen);
}

const realReady = { skip: !existsSync(realRetina) && 'needs laptop-only .cache/full.npz' };

test('gaze stimulation equals the probe encoder for legal moves', realReady, () => {
  const retina = loadRetina(realRetina);
  const gaze = createEyesGaze(retina);
  for (const fen of testFens()) {
    const moves = new Chess(fen).moves({ verbose: true }).slice(0, 3);
    assert.equal(moves.length, 3);
    for (const m of moves) {
      const uci = m.from + m.to + (m.promotion ?? '');
      assert.deepEqual(gaze.encode(fen, uci), probeEncodeGaze(retina, fen, uci), `${fen} ${uci}`);
    }
  }
});

test('the landing square sits at seat 27 = (3,3) of the window', realReady, () => {
  const squares = windowSquares(START, 'e2e4');
  assert.equal(squares.length, 64);
  assert.equal(squares[27], 'e4');
  assert.equal(squares[3 + 3 * 8], 'e4');
});

test('a Black move flips ranks: the landing square still sits at seat 27', realReady, () => {
  const after = new Chess();
  after.move('e4');
  const squares = windowSquares(after.fen(), 'e7e5');
  assert.equal(squares[27], 'e5');
  assert.equal(squares[27 - 8], 'e6'); // Black's view: one row toward the mover's back rank is rank 6
  assert.equal(squares[27 + 8], 'e4');
});

test('an illegal move throws', realReady, () => {
  const retina = loadRetina(realRetina);
  assert.throws(() => createEyesGaze(retina).encode(START, 'e2e5'), /Illegal eye action/);
  assert.throws(() => windowSquares(START, 'e2e5'), /Illegal eye action/);
});
