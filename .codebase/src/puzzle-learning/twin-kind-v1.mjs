// Classifies a twin pair (one capture move on a good and a bad board) into one of six kinds: familiar plus five new kinds.
// It uses only chess.js on the FENs given in the pair. Precedence: enpassant > promotion-only > king-only > revealed > blocked > familiar.
import { Chess } from 'chess.js';

export const KINDS = Object.freeze(['familiar', 'enpassant', 'promotion-only', 'king-only', 'revealed', 'blocked']);
export const NEW_KINDS = Object.freeze(KINDS.filter(kind => kind !== 'familiar'));

const uciOf = move => move.from + move.to + (move.promotion ?? '');
const fileOf = square => square.charCodeAt(0) - 97;
const rankOf = square => square.charCodeAt(1) - 49;
const squareAt = (file, rank) => String.fromCharCode(97 + file) + (rank + 1);

// Squares strictly between a and b for a piece of this type on their line, or null when the type cannot run that line.
export function between(type, a, b) {
  const df = fileOf(b) - fileOf(a), dr = rankOf(b) - rankOf(a);
  const diagonal = Math.abs(df) === Math.abs(dr) && df !== 0;
  const orthogonal = (df === 0) !== (dr === 0);
  if (!['b', 'r', 'q'].includes(type)) return null;
  if (type === 'b' && !diagonal) return null;
  if (type === 'r' && !orthogonal) return null;
  if (type === 'q' && !diagonal && !orthogonal) return null;
  const steps = Math.max(Math.abs(df), Math.abs(dr));
  const sf = Math.sign(df), sr = Math.sign(dr);
  const squares = [];
  for (let k = 1; k < steps; k++) squares.push(squareAt(fileOf(a) + sf * k, rankOf(a) + sr * k));
  return squares;
}

export function twinKind(pair) {
  const { move, good, bad } = pair;
  const from = move.slice(0, 2), to = move.slice(2, 4);
  const before = new Chess(bad.fen);
  const played = before.moves({ verbose: true }).find(m => uciOf(m) === move);
  if (!played) throw Error('move illegal on bad board');
  if (played.flags.includes('e')) return 'enpassant';

  const after = new Chess(bad.fen);
  after.move({ from, to, promotion: played.promotion });
  const captures = after.moves({ verbose: true }).filter(m => m.to === to && m.captured);
  if (captures.length && captures.every(m => m.promotion)) return 'promotion-only';
  if (captures.length && captures.every(m => m.piece === 'k')) return 'king-only';
  const revealed = captures.some(m => ['b', 'r', 'q'].includes(m.piece) && between(m.piece, m.from, to)?.includes(from));
  if (revealed) return 'revealed';

  // Blocked: the edit square sits between an opponent slider and the landing square on one board, and the line is clear on the other.
  const boards = [new Chess(good.fen), new Chess(bad.fen)];
  const edit = pair.edit.square;
  for (const [x, y] of [[boards[0], boards[1]], [boards[1], boards[0]]]) {
    for (const file of 'abcdefgh') for (let rank = 1; rank <= 8; rank++) {
      const q = file + rank;
      const piece = x.get(q);
      if (!piece || piece.color === played.color || !['b', 'r', 'q'].includes(piece.type)) continue;
      const line = between(piece.type, q, to);
      if (!line || !line.includes(edit)) continue;
      const other = y.get(q);
      if (!other || other.type !== piece.type || other.color !== piece.color) continue;
      const clear = line.every(s => s === from || !y.get(s));
      if (clear) return 'blocked';
    }
  }
  return 'familiar';
}
