// Twin pairs for Phases B, C1 and C2, defined by documentation/design/research-goals/transfer-and-combination-protocol-2026-11-03.md.
// Each pair is one game board plus one edit: a piece added, removed or replaced on one square, or one piece moved (ordinary quiet pairs and pin practice). makeTwinPair and the teacher's checker certify every pair.
// Among valid edits it takes the one that keeps piece counts and material balanced between good and bad boards, so counting is no shortcut.
import { Chess } from 'chess.js';
import { factsOf, parseBoard } from '../search-and-feedback/board-geometry.mjs';
import { certifyLandingSquare, PIECE_VALUES } from '../search-and-feedback/landing-square-certificate.mjs';
import { hasPinnedAttacker, kindOfCapturers, quietKind } from './quiet-kind-v1.mjs';
import { applyEdit, makeTwinPair } from './twin-pair-generator-v1.mjs';

const uciOf = m => m.from + m.to + (m.promotion ?? '');
const lossy = c => c.capture && c.capturedValue < c.moverValue;
const noPins = (g, b) => !g.pinnedAttackers.length && !b.pinnedAttackers.length;
// An attacked piece that is safe only because the move gives check tests answering a check, which no practice set teaches.
const safeByCheck = g => g.inCheckAfter && g.attackers.length > 0;

// guard also allows edits that only protect the moved piece from the king (the king-only kind).
// relocate also allows moving one piece, which keeps the piece counts equal.
// task and edit go to makeTwinPair; natural screens the game board; pair checks both certificates.
export const SETS = Object.freeze({
  quiet: { task: 'landing', edit: 'recapture', guard: true, capture: false, natural: f => !f.pinned.length, pair: (g, b) => noPins(g, b) && !safeByCheck(g) },
  'idea-1': { task: 'capture', edit: 'recapture', capture: true, natural: (f, m) => !f.pinned.length && m.lossy,
    pair: (g, b) => noPins(g, b) && !safeByCheck(g) && lossy(g) && lossy(b) },
  'idea-2': { task: 'landing', edit: 'pin', relocate: true, capture: false, natural: f => f.attackers.length === 1,
    pair: g => g.attackers.length === 1 },
  'idea-3': { task: 'combined', edit: 'value', capture: true, natural: f => !f.pinned.length && f.capturers.length > 0,
    pair: (g, b) => noPins(g, b) && g.recaptures.length > 0 && b.recaptures.length > 0 },
  'c-pin': { task: 'combined', edit: 'pin', capture: true, natural: (f, m) => f.attackers.length === 1 && m.lossy,
    pair: (g, b) => g.attackers.length === 1 && g.pinnedAttackers.length === 1 && lossy(g) && lossy(b) },
  'c-recapture': { task: 'combined', edit: 'recapture', capture: true, natural: (f, m) => f.pinned.length > 0 && m.lossy,
    pair: (g, b) => g.pinnedAttackers.length > 0 && b.pinnedAttackers.length > 0 && lossy(g) && lossy(b) },
  'c-value': { task: 'combined', edit: 'value', capture: true, natural: f => f.pinned.length > 0 && f.capturers.length > 0,
    pair: (g, b) => g.pinnedAttackers.length > 0 && b.pinnedAttackers.length > 0 && g.recaptures.length > 0 && b.recaptures.length > 0 },
});

// Largest running good-minus-bad gap: 2 pieces, or 9 points of material (one queen, 3 in these units), for the mover's and the opponent's side.
// The value idea changes the captured piece itself, so the opponent's material cannot be balanced there.
const LIMITS = [2, 2, 3, 3];

// A pawn that moves two squares and can be taken en passant is lost away from its landing square, so both rules would disagree.
export function losesEnPassant(fen, move) {
  const board = new Chess(fen), played = board.moves({ verbose: true }).find(m => uciOf(m) === move);
  if (played?.piece !== 'p' || Math.abs(Number(move[3]) - Number(move[1])) !== 2) return false;
  board.move(played);
  return board.moves({ verbose: true }).some(m => m.isEnPassant());
}

// Every way to move one piece, except the kings and the moving piece, to an empty square.
function* relocations(board, move) {
  for (const [from, symbol] of board) {
    if (from === move.slice(0, 2) || symbol.toLowerCase() === 'k') continue;
    const type = symbol.toLowerCase(), piece = { type, color: symbol === type ? 'b' : 'w' };
    for (const file of 'abcdefgh') for (const rank of '12345678') {
      const square = file + rank;
      if (!board.has(square) && square !== move.slice(2, 4) && !(type === 'p' && (rank === '1' || rank === '8'))) yield { square, piece, from };
    }
  }
}

const balance = fen => {
  const white = fen.split(' ')[1] === 'w', sums = [0, 0, 0, 0];
  for (const piece of parseBoard(fen).values()) {
    const side = (piece === piece.toUpperCase()) === white ? 0 : 1, value = PIECE_VALUES[piece.toLowerCase()] ?? 0;
    sums[side] += 1; sums[side + 2] += value / 3;
  }
  return sums;
};
function* edits(board, move, value) {
  const from = move.slice(0, 2), to = move.slice(2, 4);
  for (const file of 'abcdefgh') for (const rank of '12345678') {
    const square = file + rank, current = board.get(square);
    if (square === from || current?.toLowerCase() === 'k' || value !== (square === to)) continue;
    const colors = value ? [current === current?.toUpperCase() ? 'w' : 'b'] : ['w', 'b'];
    if (value && !current) continue; // en passant: the captured pawn is not on the landing square
    if (!value && current) yield { square, piece: null };
    for (const color of colors) for (const type of ['p', 'n', 'b', 'r', 'q']) {
      if (type === 'p' && (rank === '1' || rank === '8')) continue;
      const symbol = color === 'w' ? type.toUpperCase() : type;
      if (symbol !== current) yield { square, piece: { type, color } };
    }
  }
}

// Returns one certified pair for this board and move, or null. random() orders ties; tally holds the running good-minus-bad balance.
// attacked: skip moves to a square nobody attacks. Those never give a king-only pair.
// wants: quiet set only, says which kinds are still needed, so no time goes into certifying a pair of a kind that is already full.
export function findPair({ fen, move, set, random, tally = [0, 0, 0, 0], maxChecks = 40, attacked = false, wants = null }) {
  const rule = SETS[set], game = new Chess(fen), played = game.moves({ verbose: true }).find(m => uciOf(m) === move);
  if (!rule || !played || played.piece === 'k' || Boolean(played.captured) !== rule.capture) return null;
  const facts = { lossy: Boolean(played.captured) && PIECE_VALUES[played.captured] < PIECE_VALUES[played.piece] };
  const before = parseBoard(fen); game.move(played);
  const after = parseBoard(game.fen()), white = game.turn() === 'w', to = played.to, natural = factsOf(after, white)(to);
  if (!rule.natural(natural, facts) || (attacked && !natural.attackers.length)) return null;
  const kindOf = (f, board) => kindOfCapturers(f.capturers.map(s => ({ piece: board.get(s).toLowerCase(), from: s })), move.slice(0, 2), to);
  if (wants && natural.capturers.length && !wants(kindOf(natural, after))) return null; // the game board is the bad one, so it fixes the kind
  if (!rule.capture && losesEnPassant(fen, move)) return null;
  const same = (x, y) => x.join() === y.join(), options = [];
  // An ordinary pair needs two capturers on the bad board and none on the good one. A single-square edit does that only by taking a piece
  // from the mover or giving one to the opponent, so piece counts would give the answer. Moving a piece keeps the counts equal.
  const moved = rule.relocate || (set === 'quiet' && (!wants || wants('ordinary'))) ? relocations(before, move) : [];
  for (const edit of [...edits(before, move, rule.edit === 'value'), ...moved]) {
    let kind = rule.edit;
    if (rule.edit !== 'value') {
      const next = new Map(after);
      if (edit.from) next.delete(edit.from);
      if (edit.piece) next.set(edit.square, edit.piece.color === 'w' ? edit.piece.type.toUpperCase() : edit.piece.type);
      else next.delete(edit.square);
      const f = factsOf(next, white)(to);
      if (!f.capturers.length === !natural.capturers.length) continue; // the answer must change
      if (rule.edit === 'pin' ? !same(f.attackers, natural.attackers) : !same(f.pinned, natural.pinned)) continue;
      if (set === 'quiet') {
        const quiet = f.capturers.length ? kindOf(f, next) : kindOf(natural, after);
        if ((quiet === 'ordinary') !== Boolean(edit.from) || (wants && !wants(quiet))) continue;
      }
      if (rule.guard && same(f.attackers, natural.attackers)) kind = 'guard';
    }
    let twin; try { twin = applyEdit(fen, edit); } catch { continue; }
    options.push({ edit: { kind, ...edit }, order: random(), twin });
  }
  // The first entry decides good or bad, so one certified option fixes the sign for all options of this move.
  const base = balance(fen), goodIsNatural = rule.edit === 'value' ? null : natural.capturers.length === 0;
  const naturalGood = goodIsNatural ?? !facts.lossy, sign = naturalGood ? 1 : -1;
  for (const o of options) {
    const other = balance(o.twin); o.delta = base.map((v, i) => sign * (v - other[i]));
    o.fits = o.delta.every((d, i) => (rule.edit === 'value' && i === 3) || Math.abs(tally[i] + d) <= Math.max(LIMITS[i], Math.abs(tally[i])));
    o.cost = o.delta.reduce((sum, d, i) => sum + Math.abs(tally[i] + d), 0);
  }
  const fitting = options.filter(o => o.fits).sort((x, y) => x.cost - y.cost || x.order - y.order);
  for (const { edit, delta } of fitting.slice(0, maxChecks)) {
    const result = makeTwinPair({ fen, move, edit, task: rule.task });
    if (!result.accepted) continue;
    const [good, bad] = ['good', 'bad'].map(side => certifyLandingSquare(new Chess(result[side].fen), move).certificate);
    if (!rule.pair(good, bad)) continue;
    const pair = { ...result, edit, delta };
    if (set === 'quiet') {
      if (hasPinnedAttacker(pair) || [good, bad].some(c => losesEnPassant(c.rootFen, move))) continue;
      pair.quietKind = quietKind(pair);
    } else if (!rule.capture && [good, bad].some(c => losesEnPassant(c.rootFen, move))) continue;
    return pair;
  }
  return null;
}
