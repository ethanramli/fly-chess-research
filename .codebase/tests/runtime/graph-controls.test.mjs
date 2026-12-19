import { test } from 'node:test';
import assert from 'node:assert/strict';
import { validateGraph } from '../../src/runtime/graph.mjs';
import { eyesToKenyon, shuffleWiring } from '../../src/runtime/graph-controls.mjs';

// 12 cells: 0-3 eye inputs (3 inhibitory), 4-9 Kenyon cells, 10-11 outputs. Rows are receivers, columns senders.
function fixture() {
  const rows = [[], [], [], [], [0, 1], [1, 2, 3], [0, 2], [1, 3], [0, 1, 2], [2], [4, 5, 6, 7], [3, 6, 7, 8, 9]];
  const sign = c => (c === 3 ? -1 : 1);
  const row = [0]; const col = [], sg = [], initial = [];
  rows.forEach((r, j) => { r.forEach(c => { col.push(c); sg.push(sign(c)); initial.push(1 + ((c * 7 + j) % 5)); }); row.push(col.length); });
  return validateGraph({ row: Int32Array.from(row), col: Int32Array.from(col), sign: Int8Array.from(sg), initial: Float32Array.from(initial),
    input: Int32Array.from([0, 1, 2, 3]), output: Int32Array.from([10, 11]) });
}
const inDegree = g => Array.from({ length: g.row.length - 1 }, (_, j) => g.row[j + 1] - g.row[j]);
const outDegree = g => { const d = new Array(g.row.length - 1).fill(0); for (const c of g.col) d[c]++; return d; };
const signOf = g => { const s = {}; g.col.forEach((c, k) => { s[c] = g.sign[k]; }); return s; };

test('shuffleWiring keeps degrees, signs and synapse totals, and changes the wiring', () => {
  const g = fixture();
  const { graph } = shuffleWiring(g, 1);
  assert.deepEqual(inDegree(graph), inDegree(g));
  assert.deepEqual(outDegree(graph), outDegree(g));
  assert.deepEqual(signOf(graph), signOf(g));
  assert.equal(graph.initial.reduce((a, b) => a + b), g.initial.reduce((a, b) => a + b));
  assert.notDeepEqual(Array.from(graph.col), Array.from(g.col));
  assert.deepEqual(Array.from(shuffleWiring(g, 1).graph.col), Array.from(graph.col), 'same seed, same graph');
});

test('eyesToKenyon feeds each Kenyon cell from excitatory eye cells only and keeps everything else', () => {
  const g = fixture();
  const { graph, eyeCells } = eyesToKenyon(g, [4, 5, 6, 7, 8, 9], [0, 1, 2, 3], 2);
  assert.equal(eyeCells, 3);
  assert.deepEqual(inDegree(graph), inDegree(g));
  for (let j = 4; j <= 9; j++) for (let k = graph.row[j]; k < graph.row[j + 1]; k++) {
    assert.ok([0, 1, 2].includes(graph.col[k])); assert.equal(graph.sign[k], 1);
  }
  for (const j of [10, 11]) assert.deepEqual(Array.from(graph.col.slice(graph.row[j], graph.row[j + 1])), Array.from(g.col.slice(g.row[j], g.row[j + 1])));
});
