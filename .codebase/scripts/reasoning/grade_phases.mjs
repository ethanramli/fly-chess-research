// Applies the protocol's pass scores to every phase_trainer.py output (rules: research/reports/phases-b-to-c2/README.md).
//   node grade_phases.mjs SCORES_DIR --out FILE.json
import { readFileSync, readdirSync, writeFileSync } from 'node:fs';
import { join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import { pairGate } from '../../src/neural-learning/transfer-evaluation-v1.mjs';

const count = xs => xs.filter(Boolean).length;

export function grade(r) {
  const arms = Object.fromEntries(Object.entries(r.arms).map(([k, a]) => [k, a.right]));
  const gate = pairGate({ arms, games: r.games, primary: 'full', comparators: Object.keys(arms).filter(k => k !== 'full'), minCorrect: 44, minMargin: 6 });
  const part = keep => count(arms.full.filter((_, i) => keep(i)));
  const groups = r.phase === 'B' ? { ordinary: part(i => r.kinds[i] === 'ordinary'), 'new kinds': part(i => r.kinds[i] !== 'ordinary') }
    : Object.fromEntries([...new Set(r.groups)].map(g => [g, part(i => r.groups[i] === g)]));
  const need = r.phase === 'B' ? { 'new kinds': 22 } : Object.fromEntries(Object.keys(groups).map(g => [g, r.phase === 'C1' ? 22 : 15]));
  const kept = r.phase === 'B' ? { 'Phase A pairs': r.arms.full.phase_a_pairs[1] / r.arms.full.phase_a_pairs[0] } : r.arms.full.retention;
  const rules = {
    overall: gate.correct >= 44,
    groups: Object.entries(need).every(([g, n]) => groups[g] >= n),
    margins: Object.values(gate.comparators).every(c => c.margin >= 6 && c.lower > 0),
    retention: Object.values(kept).every(x => x >= 0.9),
    inputs: r.twins_with_equal_input === 0 && r.arms['exact-recall'].repeated_inputs === 0,
  };
  return { phase: r.phase, wiring: r.wiring, memory: r.memory, seed: r.seed, correct: gate.correct, groups, kept, comparators: gate.comparators, rules, pass: Object.values(rules).every(Boolean) };
}

if (process.argv[1] && resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  const [dir, , out] = process.argv.slice(2);
  const all = readdirSync(dir).filter(f => f.endsWith('.json')).sort().map(f => grade(JSON.parse(readFileSync(join(dir, f), 'utf8'))));
  writeFileSync(out, JSON.stringify(all, null, 1));
  for (const g of all) console.log(g.phase, g.wiring, g.memory, g.seed, g.correct, g.pass ? 'PASS' : Object.entries(g.rules).filter(([, ok]) => !ok).map(([k]) => k).join(' '));
}
