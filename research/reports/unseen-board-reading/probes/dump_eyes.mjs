import { pathToFileURL } from 'node:url';
import { writeFileSync, readFileSync } from 'node:fs';
import path from 'node:path';
const repo = 'C:/Users/ethan/Documents/fly-chess-research';
const mod = await import(pathToFileURL(`${repo}/.codebase/src/chess-input/eyes-v2.mjs`).href);
const { createEyesV2, loadRetina } = mod;
const SP = path.dirname(new URL(import.meta.url).pathname.replace(/^\/([A-Za-z]:)/, '$1'));
const DATA = `${repo}/runs/restart-data-2026-12-09/boards-train-1201-1600`;
const eyes = createEyesV2(loadRetina('.cache/full.npz'));
const pos = readFileSync(`${DATA}/positions.jsonl`, 'utf8').split('\n').filter(l => l.trim()).map(l => JSON.parse(l));
const idx = new Set();
const items = [];
let nMoves = 0, nSafe = 0, nUnsafe = 0;
for (const p of pos) {
  for (const m of p.moves) {
    if (m.outcome !== 'safe' && m.outcome !== 'unsafe') continue;
    nMoves++;
    if (m.outcome === 'safe') nSafe++; else nUnsafe++;
    const { stimulation } = eyes.encode(p.fen, m.uci);
    const stim = stimulation.map(s => [s.index, s.current]);
    for (const [i] of stim) idx.add(i);
    items.push({ board: `${p.gameId}:${p.ply}`, uci: m.uci, outcome: m.outcome, stim });
  }
}
const indices = [...idx].sort((a, b) => a - b);
writeFileSync(`${SP}/eyes.json`, JSON.stringify({ indices, items }));
console.log(`boards ${pos.length}, scoreable moves ${nMoves} (safe ${nSafe}, unsafe ${nUnsafe}), unique indices ${indices.length}`);
