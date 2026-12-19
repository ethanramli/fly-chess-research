// Gaze view for Phase A (decided 2026-12-19): 8 by 8 window with the landing square at seat (3,3). Copied from the unseen-board probe dump_gaze_eyes.mjs.
import { Chess } from 'chess.js';
import { createEyesV2 } from './eyes-v2.mjs';

const MOVER = 1, OPPONENT = 0.5, MARK = 0.5, CAPTURED = 0.25; // same constants as eyes-v1 and eyes-v2

// Mover's view: rank flipped when Black moves, files not mirrored.
function gazeFrame(fen, uci) {
  const board = new Chess(fen);
  const move = board.moves({ verbose: true }).find(m => m.from + m.to + (m.promotion ?? '') === uci);
  if (!move) throw Error('Illegal eye action');
  const mover = board.turn();
  const after = new Chess(fen);
  after.move(move);
  const viewOf = sq => ({ f: 'abcdefgh'.indexOf(sq[0]), r: mover === 'w' ? Number(sq[1]) - 1 : 8 - Number(sq[1]) });
  const boardOf = (f, r) => 'abcdefgh'[f] + (mover === 'w' ? r + 1 : 8 - r);
  const L = viewOf(move.to);
  // Square shown at seat s; null when it falls off the board.
  const squareOfSeat = s => {
    const f = L.f + (s % 8) - 3;
    const r = L.r + Math.floor(s / 8) - 3;
    if (f < 0 || f > 7 || r < 0 || r > 7) return null;
    return boardOf(f, r);
  };
  return { move, mover, after, squareOfSeat };
}

// The 64 board squares shown at seats 0..63 (seat s = file s % 8, rank floor(s / 8) of the view).
export function windowSquares(fen, uci) {
  const { squareOfSeat } = gazeFrame(fen, uci);
  return Array.from({ length: 64 }, (_, s) => squareOfSeat(s));
}

export function createEyesGaze(retina) {
  const { retina_idx, retina_square } = retina;
  const n = retina_idx.length;
  const inkOf = createEyesV2(retina).pictureInk;

  function encode(fen, uci) {
    const { move, mover, after, squareOfSeat } = gazeFrame(fen, uci);
    const squares = Array.from({ length: n }, (_, k) => squareOfSeat(retina_square[k]));
    const current = new Map();
    if (move.captured) {
      // The captured piece is drawn where it stood; for en passant that is not the landing square.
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

  return Object.freeze({ encode });
}
