// Sorts a Phase B twin pair (one quiet move, safe on the good board and capturable on the bad board) into the ordinary kind
// or one of the five new kinds of the transfer protocol (documentation/design/research-goals/transfer-and-combination-protocol-2026-11-03.md):
// pawn-only, knight-only, open-line (one long-range attacker), unblocked (the moved piece was blocking the attacker's line)
// and king-only (the king is the only capturer; the safe twin protects the moved piece). Precedence: unblocked > king-only >
// pawn-only > knight-only > open-line > ordinary. Uses only chess.js on the FENs given in the pair.
import { Chess } from 'chess.js';
import { between } from './twin-kind-v1.mjs';
import { certifyLandingSquare } from '../search-and-feedback/landing-square-certificate.mjs';

export const QUIET_KINDS = Object.freeze(['ordinary', 'pawn-only', 'knight-only', 'open-line', 'unblocked', 'king-only']);
export const QUIET_NEW_KINDS = Object.freeze(QUIET_KINDS.filter(kind => kind !== 'ordinary'));
const uciOf = move => move.from + move.to + (move.promotion ?? '');
const SLIDERS = ['b', 'r', 'q'];

export function quietKind(pair) {
  const { move, bad } = pair;
  const from = move.slice(0, 2), to = move.slice(2, 4);
  const played = new Chess(bad.fen).moves({ verbose: true }).find(m => uciOf(m) === move);
  if (!played) throw Error('move illegal on bad board');
  if (played.captured || played.piece === 'k') throw Error('not a quiet non-king move');
  const after = new Chess(bad.fen);
  after.move({ from, to, promotion: played.promotion });
  const captures = after.moves({ verbose: true }).filter(m => m.to === to && m.captured);
  if (!captures.length) throw Error('bad board has no capture of the moved piece');
  return kindOfCapturers(captures, from, to);
}

// captures: every piece that may take the moved piece on the bad board, as { piece, from }. A move object works too.
export function kindOfCapturers(captures, from, to) {
  const attackers = [...new Set(captures.map(m => m.from))];
  if (captures.some(m => SLIDERS.includes(m.piece) && between(m.piece, m.from, to)?.includes(from))) return 'unblocked';
  if (captures.every(m => m.piece === 'k')) return 'king-only';
  if (attackers.length === 1) {
    const piece = captures[0].piece;
    if (piece === 'p') return 'pawn-only';
    if (piece === 'n') return 'knight-only';
    if (SLIDERS.includes(piece)) return 'open-line';
  }
  return 'ordinary';
}

// Phase B allows no pinned-piece cases: true when either board has a pinned opponent piece that attacks the landing square.
export function hasPinnedAttacker(pair) {
  return [pair.good.fen, pair.bad.fen].some(fen => certifyLandingSquare(new Chess(fen), pair.move).certificate.pinnedAttackers.length > 0);
}
