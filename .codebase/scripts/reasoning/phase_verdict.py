#!/usr/bin/env python3
"""Verdicts for Phases B, C1 and C2 from the grader and the checks (rules: research/reports/phases-b-to-c2/README.md).

usage: phase_verdict.py --gate gate.json --scores SCORES_DIR [--checks CHECKS_DIR] [--more TIMES10_DIR] --out OUT.json
"""
import argparse, json
from pathlib import Path
import numpy as np

MAIN = 'whiten0.01'
DEV = {'dev-b': 'quiet', 'dev-idea-1': 'idea-1', 'dev-idea-2': 'idea-2', 'dev-idea-3': 'idea-3'}


def verdict(runs, replay='agrees'):
    """runs: grader rows of one phase, wiring and memory. A pass score is one of the grader's five rules."""
    good = {'agrees': 'meets the cutoffs', 'differs': 'inconclusive'}.get(replay, 'waiting for the replay')
    if len(runs) < 3: return 'unfinished'
    passed = sum(r['pass'] for r in runs)
    if len(runs) >= 5: return good if passed * 2 > len(runs) else 'does not meet them'
    if passed == len(runs): return good
    return 'does not meet them' if any(not any(r['rules'][k] for r in runs) for k in runs[0]['rules']) else 'inconclusive'


def drives(group):
    """A cell type drives the choice when its swap reverses most answers, and more than any random group of its size."""
    return (group['reversed'] or 0) > max(.5, group['random_max'])


def learned(score):
    """Share of development pairs right for each practised idea at the snapshot; 48 pairs each."""
    full = score['arms']['full']; return {DEV[k]: n / 48 for k, n in full['dev'][full['checkpoint'] // 96 - 1].items()}


def lead(full, arm, games, draws=10000):
    """Pairs the fly is ahead of one arm, with a 95% bootstrap range by game. Reported only; the grader's own lower limit decides."""
    _, g = np.unique(games, return_inverse=True); d = np.bincount(g, np.array(full, float) - np.array(arm, float))
    s = d[np.random.default_rng(20261103).integers(len(d), size=(draws, len(d)))].sum(1)
    return [int(d.sum()), *np.percentile(s, [2.5, 97.5]).round(1).tolist()]


def main():
    ap = argparse.ArgumentParser(); [ap.add_argument(k, required=k in ('--gate', '--scores', '--out')) for k in ('--gate', '--scores', '--checks', '--more', '--out')]; a = ap.parse_args()
    load = lambda d, n: json.loads(p.read_text()) if d and (p := Path(d, n)).exists() else None
    G, out = json.loads(Path(a.gate).read_text()), {}
    for ph, w, m in sorted({(g['phase'], g['wiring'], g['memory']) for g in G}):
        R = [g for g in G if (g['phase'], g['wiring'], g['memory']) == (ph, w, m)]; rows = []; ok = True
        for r in R:
            n = f"{ph}-{w}-{m}-s{r['seed']}.json"; s, c, t = load(a.scores, n), load(a.checks, n), load(a.more, n)
            row = dict(seed=r['seed'], correct=r['correct'], groups=r['groups'], failed=[k for k, v in r['rules'].items() if not v], best_arm=min(r['comparators'].items(), key=lambda x: x[1]['margin'])[0],
                       arms={k: sum(x['right']) for k, x in s['arms'].items()}, learned=learned(s),
                       leads={k: lead(s['arms']['full']['right'], x['right'], s['games']) for k, x in s['arms'].items() if k != 'full'})
            if c:
                ok &= c['replay']['wrong_feedback'] == c['replay']['answers_changed'] == c['replay']['test_rows_in_practice'] == 0
                row |= dict(reader={k: c['reader'][k]['right'] for k in ('kenyon', 'eyes')}, swap_all=c['swap']['all cells'], drivers={k: v['reversed'] for k, v in c['swap']['groups'].items() if drives(v)})
            if t: row['ten_times'] = sum(t['arms']['full']['right'])
            rows.append(row)
        replay = 'differs' if not ok else 'agrees' if all('reader' in x for x in rows) else 'not run for every seed'
        out[f'{ph} {w} {m}'] = dict(verdict=verdict(R, replay), main=w == 'fly' and m == MAIN, replay=replay, runs=rows)
    Path(a.out).write_text(json.dumps(out, indent=1))
    for k, v in out.items(): print(k, '|', v['verdict'], '| replay', v['replay'], '|', [(x['seed'], x['correct'], x['failed']) for x in v['runs']])


if __name__ == '__main__': main()
