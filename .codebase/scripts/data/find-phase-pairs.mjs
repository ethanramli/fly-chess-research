// Builds train or development twin pairs for Phases B, C1 and C2 from a PGN file. Refuses locked buckets and an existing output folder.
// Usage: node find-phase-pairs.mjs --games PGN --set quiet|idea-1|idea-2|idea-3|c-pin|c-recapture|c-value --bucket train|development
//   --out DIR [--pairs 60] [--per-game 1] [--per-kind N|kind:N,kind:N] [--skip-games FILE.jsonl]... [--seed 20261224]
// --per-kind caps each quiet kind, all alike or kind by kind (a kind left out gets none). --skip-games leaves out games already used in another pairs file.
import { createHash } from 'node:crypto';
import { existsSync, mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join, resolve } from 'node:path';
import { parseArgs } from 'node:util';
import { Chess } from 'chess.js';
import { QUIET_KINDS } from '../../src/puzzle-learning/quiet-kind-v1.mjs';
import { SETS, findPair } from '../../src/puzzle-learning/phase-pairs-v1.mjs';
import { eligibleRestartGame, replayGame, restartSplit } from '../../src/puzzle-learning/twin-pair-generator-v1.mjs';

const { values: a } = parseArgs({ options: { games: { type: 'string', multiple: true }, set: { type: 'string' }, bucket: { type: 'string' },
  out: { type: 'string' }, pairs: { type: 'string', default: '60' }, 'per-game': { type: 'string', default: '1' }, 'per-kind': { type: 'string' },
  'skip-games': { type: 'string', multiple: true, default: [] }, seed: { type: 'string', default: '20261224' } } });
if (!a.games || !a.out || !SETS[a.set]) throw Error('Required: --games, --out and a known --set');
if (!['train', 'development'].includes(a.bucket)) throw Error('Locked sets need the sealing step');
if (existsSync(a.out)) throw Error(`Refusing: ${a.out} exists`);
const hash = text => createHash('sha256').update(`${a.seed}:${text}`).digest();
const used = new Set(a['skip-games'].flatMap(f => readFileSync(f, 'utf8').split('\n').filter(Boolean).map(l => JSON.parse(l).gameId)));
const wanted = Number(a.pairs), perGame = Number(a['per-game']);
const quota = a['per-kind']?.includes(':') ? Object.fromEntries(a['per-kind'].split(',').map(x => x.split(':'))) : null;
const perKind = kind => (quota ? Number(quota[kind] ?? 0) : Number(a['per-kind'] ?? Infinity));
const open = kind => (kinds[kind] ?? 0) < perKind(kind);
const onlyAttacked = () => a.set === 'quiet' && !QUIET_KINDS.some(k => open(k) && !['ordinary', 'king-only'].includes(k));
const tally = [0, 0, 0, 0], kinds = {}, pairs = [], started = performance.now();
let games = 0, movesTried = 0;
const all = a.games.flatMap(f => readFileSync(f, 'utf8').split(/\r?\n\r?\n(?=\[Event )/).filter(t => t.trim()));
for (const pgn of all) {
  if (pairs.length >= wanted) break;
  const id = pgn.match(/^\[Site "[^"]*\/(\w{8})/m)?.[1];
  if (!id || used.has(id) || !eligibleRestartGame(id, new Set()) || restartSplit(id) !== a.bucket) continue;
  let entries; try { entries = replayGame(pgn); } catch { continue; }
  games += 1;
  let n = 0; const seen = new Set();
  let counter = 0; const random = () => hash(`${id}:tie:${counter++}`).readUInt32BE(0) / 2 ** 32;
  const candidates = entries.flatMap((e, i) => new Chess(e.fen).moves({ verbose: true })
    .filter(m => m.piece !== 'k' && Boolean(m.captured) === SETS[a.set].capture)
    .map(m => ({ i, fen: e.fen, move: m.from + m.to + (m.promotion ?? '') })));
  candidates.sort((x, y) => Buffer.compare(hash(`${id}:${x.i}:${x.move}`), hash(`${id}:${y.i}:${y.move}`)));
  for (const { i, fen, move } of candidates) {
    if (n >= perGame || pairs.length >= wanted) break;
    if (seen.has(fen)) continue; // one move per board
    movesTried += 1;
    const pair = findPair({ fen, move, set: a.set, random, tally, attacked: onlyAttacked(), wants: a.set === 'quiet' ? open : null });
    if (!pair) continue;
    const kind = pair.quietKind ?? a.set;
    if (!open(kind)) continue;
    kinds[kind] = (kinds[kind] ?? 0) + 1; n += 1; seen.add(fen);
    pair.delta.forEach((d, k) => { tally[k] += d; });
    console.error(JSON.stringify({ pairs: pairs.length + 1, games, movesTried, kinds, tally: tally.map(x => +x.toFixed(1)), seconds: Math.round((performance.now() - started) / 1000) }));
    pairs.push({ gameId: id, bucket: a.bucket, ply: entries[i].ply, history: entries.slice(0, i).map(e => e.uci), set: a.set, ...pair });
  }
}
mkdirSync(a.out, { recursive: true });
const text = pairs.map(p => JSON.stringify(p) + '\n').join('');
writeFileSync(join(a.out, 'pairs.jsonl'), text);
const manifest = { schema: 'phase-pairs-v1', set: a.set, bucket: a.bucket, seed: a.seed, sources: a.games.map(f => resolve(f)), games, movesTried,
  pairs: pairs.length, kinds, balance: { ownCount: tally[0], opponentCount: tally[1], ownMaterial: 3 * tally[2], opponentMaterial: 3 * tally[3] },
  pairsSha256: createHash('sha256').update(text).digest('hex'), seconds: Math.round((performance.now() - started) / 1000) };
writeFileSync(join(a.out, 'manifest.json'), JSON.stringify(manifest, null, 1) + '\n');
console.log(JSON.stringify({ set: a.set, games, movesTried, pairs: pairs.length, kinds, balance: manifest.balance, seconds: manifest.seconds }));
