// Wiring controls for Phase A (documentation/design/research-goals/phase-a-comparators.md). Both return { graph, ... } with a
// new graph that passes validateGraph; the input and output cell lists stay as they are, so caches keep the same columns.
import { validateGraph } from './graph.mjs';
import { random } from '../supervised-baselines/trainer.mjs';

// Rebuilds CSR rows (receiving cells) from per-row lists of [sender, sign, count], sorted by sender.
function fromRows(rows, g) {
  const row = new Int32Array(rows.length + 1);
  rows.forEach((r, j) => { row[j + 1] = row[j] + r.length; });
  const e = row[rows.length], col = new Int32Array(e), sign = new Int8Array(e), initial = new Float32Array(e);
  rows.forEach((r, j) => r.sort((a, b) => a[0] - b[0]).forEach(([c, s, w], k) => {
    col[row[j] + k] = c; sign[row[j] + k] = s; initial[row[j] + k] = w;
  }));
  return validateGraph({ row, col, sign, initial, input: g.input, output: g.output });
}

// Moves every connection (sender, sign, synapse count) to a random receiving slot. Each cell keeps its number of
// incoming and outgoing connections. A swap that would give a receiver the same sender twice, or a self-connection,
// is redrawn, so the result has neither.
export function shuffleWiring(g, seed) {
  const n = g.row.length - 1, e = g.col.length, rng = random(seed);
  const post = new Int32Array(e);
  for (let j = 0; j < n; j++) post.fill(j, g.row[j], g.row[j + 1]);
  const slot = Int32Array.from({ length: e }, (_, k) => k); // slot k (receiver post[k]) holds edge slot[k]
  for (let k = e - 1; k > 0; k--) { const m = Math.floor(rng() * (k + 1)); [slot[k], slot[m]] = [slot[m], slot[k]]; }
  const senders = Array.from({ length: n }, () => new Map()); // receiver -> sender -> count of slots
  const bump = (j, c, d) => { const m = senders[j]; const v = (m.get(c) ?? 0) + d; v ? m.set(c, v) : m.delete(c); };
  for (let k = 0; k < e; k++) bump(post[k], g.col[slot[k]], 1);
  const bad = k => g.col[slot[k]] === post[k] || senders[post[k]].get(g.col[slot[k]]) > 1;
  let repairs = 0;
  for (let k = 0; k < e; k++) {
    for (let tries = 0; bad(k); tries++) {
      if (tries > 1000) throw Error(`shuffleWiring: cannot repair slot ${k}`);
      const m = Math.floor(rng() * e), a = g.col[slot[k]], b = g.col[slot[m]];
      if (b === post[k] || a === post[m] || senders[post[k]].has(b) || senders[post[m]].has(a)) continue;
      bump(post[k], a, -1); bump(post[m], b, -1); bump(post[k], b, 1); bump(post[m], a, 1);
      [slot[k], slot[m]] = [slot[m], slot[k]]; repairs++;
    }
  }
  const rows = Array.from({ length: n }, () => []);
  for (let k = 0; k < e; k++) rows[post[k]].push([g.col[slot[k]], g.sign[slot[k]], g.initial[slot[k]]]);
  return { graph: fromRows(rows, g), repairs };
}

// Keeps every connection except those into Kenyon cells, then gives each Kenyon cell as many inputs as it had, drawn
// without repeats from the excitatory eye-input cells (24% of eye-cell outputs are inhibitory, and a cell keeps one
// sign), with synapse counts drawn from its own real input counts.
export function eyesToKenyon(g, kcIndices, eyeCells, seed) {
  const n = g.row.length - 1, rng = random(seed), kc = new Set(kcIndices), eye = new Set(eyeCells);
  const inhibitory = new Set();
  for (let k = 0; k < g.col.length; k++) if (g.sign[k] === -1 && eye.has(g.col[k])) inhibitory.add(g.col[k]);
  const excitatory = eyeCells.filter(c => !inhibitory.has(c));
  const rows = [];
  for (let j = 0; j < n; j++) {
    const real = Array.from({ length: g.row[j + 1] - g.row[j] }, (_, k) => [g.col[g.row[j] + k], g.sign[g.row[j] + k], g.initial[g.row[j] + k]]);
    if (!kc.has(j)) { rows.push(real); continue; }
    if (real.length > excitatory.length) throw Error('eyesToKenyon: more inputs than excitatory eye cells');
    const pool = excitatory.filter(c => c !== j);
    for (let k = 0; k < real.length; k++) { const m = k + Math.floor(rng() * (pool.length - k)); [pool[k], pool[m]] = [pool[m], pool[k]]; }
    rows.push(pool.slice(0, real.length).map(c => [c, 1, real[Math.floor(rng() * real.length)][2]]));
  }
  return { graph: fromRows(rows, g), eyeCells: excitatory.length };
}
