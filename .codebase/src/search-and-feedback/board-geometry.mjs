// Board geometry worked out from a FEN without chess.js, so it can check chess.js results and screen edits quickly.
const at = square => [square.charCodeAt(0) - 97, Number(square[1]) - 1];
const name = (x, y) => String.fromCharCode(97 + x) + (y + 1);

export function parseBoard(fen) {
  const board = new Map();
  fen.split(' ')[0].split('/').forEach((row, i) => {
    let x = 0;
    for (const c of row) if (/\d/.test(c)) x += Number(c); else board.set(name(x++, 7 - i), c);
  });
  return board;
}

// Every piece beyond the starting set must be a promoted pawn, so extra pieces cannot outnumber the missing pawns.
export function possibleMaterial(fen) {
  const placement = fen.split(' ')[0], count = symbol => placement.split(symbol).length - 1;
  return ['PNBRQ', 'pnbrq'].every(([p, n, b, r, q]) => {
    const extra = [[n, 2], [b, 2], [r, 2], [q, 1]].reduce((sum, [piece, start]) => sum + Math.max(0, count(piece) - start), 0);
    return extra <= 8 - count(p);
  });
}
const isWhite = piece => piece === piece.toUpperCase();

// Squares holding a piece of the given colour that hits the target.
export function hitters(board, target, white) {
  const [tx, ty] = at(target), out = [];
  for (const [square, piece] of board) {
    if (square === target || isWhite(piece) !== white) continue;
    const [x, y] = at(square), dx = tx - x, dy = ty - y, ax = Math.abs(dx), ay = Math.abs(dy), type = piece.toLowerCase();
    let hit = false;
    if (type === 'p') hit = ax === 1 && dy === (white ? 1 : -1);
    else if (type === 'n') hit = ax * ay === 2;
    else if (type === 'k') hit = Math.max(ax, ay) === 1;
    else if ((type !== 'r' && ax === ay) || (type !== 'b' && ax * ay === 0)) {
      hit = true;
      for (let s = 1; s < Math.max(ax, ay); s += 1)
        if (board.has(name(x + Math.sign(dx) * s, y + Math.sign(dy) * s))) hit = false;
    }
    if (hit) out.push(square);
  }
  return out.sort();
}

// The landing facts worked out from the board after the move, without chess.js.
export function geometry(fenAfter) {
  return factsOf(parseBoard(fenAfter), fenAfter.split(' ')[1] === 'w');
}

// Same facts from a board map and the colour to move.
export function factsOf(board, white) {
  const king = b => [...b].find(([, p]) => p === (white ? 'K' : 'k'))[0];
  const inCheck = hitters(board, king(board), !white).length > 0;
  return target => {
    const attackers = hitters(board, target, white), capturers = attackers.filter(from => {
      const next = new Map(board);
      next.set(target, next.get(from)); next.delete(from);
      return hitters(next, king(next), !white).length === 0;
    });
    return { attackers, capturers, inCheck,
      pinned: inCheck ? [] : attackers.filter(s => board.get(s).toLowerCase() !== 'k' && !capturers.includes(s)) };
  };
}
