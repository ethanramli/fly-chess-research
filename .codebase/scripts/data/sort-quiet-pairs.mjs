// Phase B: reads quiet-move twin pairs from generate-twin-pairs.mjs --task quiet, drops pairs with a pinned attacker
// (the protocol leaves pins to Phase C) and writes each remaining pair with its kind from quiet-kind-v1.mjs.
// Usage (repo root): node .codebase/scripts/data/sort-quiet-pairs.mjs --pairs PAIRS.jsonl --out SORTED.jsonl
import { existsSync, readFileSync, writeFileSync } from 'node:fs';
import { parseArgs } from 'node:util';
import { QUIET_KINDS, hasPinnedAttacker, quietKind } from '../../src/puzzle-learning/quiet-kind-v1.mjs';

const { values: a } = parseArgs({ options: { pairs: { type: 'string' }, out: { type: 'string' } } });
if (!a.pairs || !a.out) throw Error('Required: --pairs PAIRS.jsonl --out SORTED.jsonl');
if (existsSync(a.out)) throw Error(`Refusing: ${a.out} exists`);
const counts = Object.fromEntries([...QUIET_KINDS, 'pinned'].map(k => [k, 0]));
const kept = [];
for (const line of readFileSync(a.pairs, 'utf8').split('\n').filter(l => l.trim())) {
  const pair = JSON.parse(line);
  if (hasPinnedAttacker(pair)) { counts.pinned++; continue; }
  const quiet = quietKind(pair);
  counts[quiet]++;
  kept.push(JSON.stringify({ ...pair, quietKind: quiet }));
}
writeFileSync(a.out, kept.join('\n') + (kept.length ? '\n' : ''));
console.log(JSON.stringify(counts));
