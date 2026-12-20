// Writes the eye input (photoreceptor currents, no simulation) for every row of a board folder, in keys.json order.
// The view is the landing-square gaze unless --view v2.
// Used by the raw-input learner, a Phase A comparator (documentation/design/research-goals/phase-a-comparators.md).
// Usage (repo root): node .codebase/scripts/reasoning/dump_gaze_eyes.mjs --from BOARDS_DIR --out FILE.f32 [--view gaze|v2]
// BOARDS_DIR holds keys.json plus positions.jsonl (training boards) or boards.jsonl (twin boards). Row 0 ("blank") is all zeros.
// FILE.f32 is float32, one row per key, columns in the order of FILE.f32.index.json (sorted photoreceptor cell indices).
import { existsSync, openSync, readFileSync, writeFileSync, writeSync, closeSync } from 'node:fs';
import { parseArgs } from 'node:util';
import { createEyesV2, loadRetina } from '../../src/chess-input/eyes-v2.mjs';
import { createEyesGaze } from '../../src/chess-input/eyes-gaze-v1.mjs';

const { values: a } = parseArgs({ options: { from: { type: 'string' }, out: { type: 'string' }, view: { type: 'string', default: 'gaze' } } });
if (!a.from || !a.out) throw Error('Required: --from BOARDS_DIR --out FILE.f32');
if (existsSync(a.out)) throw Error(`Refusing: ${a.out} exists`);
const keys = JSON.parse(readFileSync(`${a.from}/keys.json`, 'utf8')).rows;
const fenOf = new Map();
const lines = f => readFileSync(`${a.from}/${f}`, 'utf8').split('\n').filter(l => l.trim()).map(l => JSON.parse(l));
if (existsSync(`${a.from}/positions.jsonl`)) for (const p of lines('positions.jsonl')) fenOf.set(`${p.gameId}:${p.ply}`, p.fen);
else for (const b of lines('boards.jsonl')) fenOf.set(b.id, b.fen);

const retina = loadRetina('.cache/full.npz');
const eyes = a.view === 'gaze' ? createEyesGaze(retina) : a.view === 'v2' ? createEyesV2(retina) : (() => { throw Error(`Unknown view ${a.view}`); })();
const cells = [...new Set(retina.retina_idx)].sort((x, y) => x - y);
const column = new Map(cells.map((c, k) => [c, k]));
const fd = openSync(a.out, 'w');
for (const [r, key] of keys.entries()) {
  const row = new Float32Array(cells.length);
  if (r > 0) {
    const [id, uci] = key.split('|');
    const fen = fenOf.get(id);
    if (!fen) throw Error(`No board for ${id}`);
    for (const { index, current } of eyes.encode(fen, uci).stimulation) row[column.get(index)] += current;
  }
  writeSync(fd, Buffer.from(row.buffer));
}
closeSync(fd);
writeFileSync(`${a.out}.index.json`, JSON.stringify(cells) + '\n');
console.log(`wrote ${keys.length} rows of ${cells.length} cells`);
