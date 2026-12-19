"""Replay the first lessons of stageB86.run(seed) exactly and record every teaching draw.

Usage: python replay_record.py --out DIR --seed 37 --lessons 2 [--no-record] [--reverse]
       [--snap 0,4000] [--compare-original PATH]
"""
import os
import sys
import json
import time
import hashlib
import argparse
from pathlib import Path

# Before numpy loads: BLAS thread count can change float sums.
for _k in ('OMP_NUM_THREADS', 'MKL_NUM_THREADS', 'OPENBLAS_NUM_THREADS'):
    os.environ[_k] = '1'

import numpy as np

REPO = Path(__file__).resolve().parents[3]
REF = REPO / 'runs' / 'sparse-consolidating-memory-2026-11-28' / 'reviews' / 'problem-solving-v18'
REF_SHA = '78cf0835305ff6c831f8966eea859cfd721ab322881cc45a20d375e7ea1940c5'
FIELDS = ['lesson', 'pass', 'board', 'j', 'row', 'top', 's_j', 's_top', 'p_j', 'o_true', 'o_used', 'skipped', 'uci']
sb = None  # reference module; loaded by load_ref() after the output dir check


def sha_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):  # 1 MB chunks: kc-cache is 575 MB
            h.update(chunk)
    return h.hexdigest()


def sha_arr(a):
    return hashlib.sha256(np.ascontiguousarray(a).tobytes()).hexdigest()


def load_ref():
    global sb
    # Env must be set before stageB86 import: it reads env at module level.
    if sha_file(REF / 'stageB86.py') != REF_SHA:
        sys.exit('stageB86.py hash differs from the retest code')
    env = json.load(open(REF / 'retest86b-manifest.json', encoding='utf-8-sig'))['env']
    for k, v in env.items():
        os.environ.setdefault(k, v)
    sys.path.insert(0, str(REF))
    import stageB86
    sb = stageB86


def rng_state(r):
    st = r.bit_generator.state
    return {'bit_generator': st['bit_generator'],
            'state': {'state': str(st['state']['state']), 'inc': str(st['state']['inc'])},
            'has_uint32': int(st['has_uint32']), 'uinteger': int(st['uinteger'])}


def fit_stats():
    # Same arithmetic as stageB86.build_codes_fit, but returns mu and sd for the D snapshots.
    fit = [bb for bb in sb.boards if sb.fam[bb] != 'test']
    n, s1 = 0, np.zeros(sb.smc.KC_N)
    for bb in fit:
        s1 += sb.smc.centred(sb.X, [i for i, _ in sb.boards[bb]]).sum(0)
        n += len(sb.boards[bb])
    mu = s1 / n
    ss = np.zeros(sb.smc.KC_N)
    for bb in fit:
        ss += ((sb.smc.centred(sb.X, [i for i, _ in sb.boards[bb]]) - mu) ** 2).sum(0)
    return mu, np.sqrt(ss / n) + 1e-9


def snap_D(b, mu, sd):
    D = (sb.smc.centred(sb.X, [i for i, _ in sb.boards[b]]) - mu) / sd
    srt = np.sort(D, axis=1)[:, ::-1]
    return D, srt[:, 255] - srt[:, 256]


def run_lessons(seed, n_lessons, out, record=True, reverse=False, snap=frozenset()):
    K, T, ETA, v, Mk, idx = sb.K, sb.T, sb.ETA, sb.v, sb.Mk, sb.idx
    r = np.random.default_rng(seed)
    np.random.default_rng(5000 + seed)  # stageB86 creates this too; it is unused
    Ws = r.normal(0, 0.1 / np.sqrt(K), Mk.shape).astype(np.float32) * Mk * sb.INITS
    bpos = {bb: i for i, bb in enumerate(sb.fl)}
    mu = sd = None
    if record and snap:
        mu, sd = fit_stats()
    ev_f = open(out / 'events.jsonl', 'w', encoding='utf8') if record else None
    ev_i, labs, lesson_end = 0, [], []
    for L in range(n_lessons):
        Lb = sb.lessons[L]
        if record:
            np.savez(out / f'lesson-{L}-start.npz', Ws=Ws, rng=json.dumps(rng_state(r)))
        ws_sha = sha_arr(Ws) if record else None  # Ws does not change during teaching
        Wf = np.zeros_like(Ws)
        for ps_ in range(sb.PASSES):
            for t_pos, t in enumerate(r.permutation(len(Lb))):
                b = Lb[t]
                W = Ws + Wf
                H = sb.hm(W, b)
                if reverse:
                    H_rev = np.tanh(W[idx[b][::-1]].sum(1))[::-1]
                    rev_same = bool(np.array_equal(H, H_rev))
                    # v2: a fresh copy, because float32 H @ v on a reversed view sums in another order (up to 2.4e-6 apart in v1).
                    H = np.ascontiguousarray(H_rev)
                s = H @ v
                p = np.exp((s - s.max()) / T)
                p /= p.sum()
                rng_before = rng_state(r) if record else None  # read before the draw; draws nothing
                j = int(r.choice(len(s), p=p))
                cat = sb.cats[b][j]
                ot = sb.outcome(cat)
                sk = ot is None
                wf_sha = sha_arr(Wf) if record else None
                snap_before = Wf.copy() if record and ev_i in snap else None
                if not sk:
                    a = idx[b][j]
                    hh = H[j]
                    sb.bounded(Wf, a, ETA / K * (ot - np.tanh(hh @ v)) * v * sb.post(hh) * sb.gain(hh) * Mk[a])
                if record:
                    o_true = 0 if sb.outcome(cat) is None else int(sb.outcome(cat))
                    row = {'ev': ev_i, 'lesson': L, 'pass': ps_, 't': t_pos, 'board': b, 'board_pos': bpos[b],
                           'j': j, 'uci': sb.boards[b][j][1], 'row': int(sb.boards[b][j][0]),
                           'top': int(np.argmax(s)), 'top_set': np.nonzero(s == s.max())[0].tolist(),
                           's': [float(x) for x in s], 'p': [float(x) for x in p],
                           'rng_before': rng_before, 'ws_sha': ws_sha, 'wf_sha': wf_sha,
                           'o_true': o_true, 'o_used': 0 if sk else int(ot), 'skipped': int(sk),
                           'wf_after_sha': sha_arr(Wf) if not sk else wf_sha}
                    if reverse:
                        row['rev_same'] = rev_same
                    ev_f.write(json.dumps(row) + '\n')
                if snap_before is not None:
                    D, gap = snap_D(b, mu, sd)
                    np.savez(out / f'snap-{ev_i}.npz', Ws=Ws, Wf_before=snap_before, Wf_after=Wf,
                             H=np.ascontiguousarray(H, dtype=np.float32), s=s, p=p, D=D, gap=gap)
                ev_i += 1
        # Rest phase: copied from stageB86.run for L + 1 < NL1 (the NL1 branch is not replayed).
        Wn = Ws + Wf
        topn = {bb: int(np.argmax(sb.hm(Wn, bb) @ v)) for bb in Lb}
        Rr = sb.CC * L + sb.NN
        for i in range(Rr):
            st = sb.ETA_R * (1 - i / Rr) + 0.02 * sb.ETA_R
            if L == 0 or r.random() < sb.NN / Rr:
                jj = L
            else:
                jj = int(r.integers(L))
            if jj < L:
                bb = sb.lessons[jj][int(r.integers(len(sb.lessons[jj])))]
                lab = labs[jj][bb]
            else:
                bb = Lb[int(r.integers(len(Lb)))]
                lab = topn[bb]
            sb.apply(Ws, bb, sb.pairs_for(r, bb, lab, Ws), st)
        Ws *= sb.SHRINK
        labs.append({bb: int(np.argmax(sb.hm(Ws, bb) @ v)) for bb in Lb})
        lesson_end.append({'lesson': L, 'ws_sha': sha_arr(Ws), 'rng_state': rng_state(r)})
    if ev_f:
        ev_f.close()
    return {'Ws': Ws, 'lesson_end': lesson_end, 'n_events': ev_i}


def write_meta(out, seed, n_lessons):
    d = sb.smc.DATA
    matrices = REPO / '.cache' / 'sparse-memory-matrices.npz'
    meta = {
        'seed': seed, 'n_lessons': n_lessons,
        'settings': {k: getattr(sb, k) for k in ('K', 'ETA', 'T', 'CC', 'NN', 'ETA_R', 'SHRINK', 'FB', 'DOP',
                                                 'RULE', 'PASSES', 'BPL', 'NL1', 'NL2', 'TEST_N', 'NEG')},
        'pins': {'stageB86': sha_file(REF / 'stageB86.py'), 'kc_cache': sha_file(d / 'kc-cache.f32'),
                 'keys': sha_file(d / 'keys.json'), 'certificates': sha_file(d / 'certificates.jsonl'),
                 'positions': sha_file(d / 'positions.jsonl'), 'matrices': sha_file(matrices),
                 'exclude': sha_file(os.environ['CHESS_EXCLUDE'])},
        'data_dir': str(d), 'matrices_path': str(matrices), 'exclude_path': os.environ['CHESS_EXCLUDE'],
        'fit_boards': [bb for bb in sb.walk if sb.fam[bb] != 'test'],
        'lessons': sb.lessons[:n_lessons], 'fl': sb.fl,
        'split': {'seed': sb.smc.SPLIT_SEED, 'tune_min': sb.smc.TUNE_MIN, 'test_min': sb.TEST_N},
        'keep_types': [str(t) for t in sb.z['types'][sb.keep]],
    }
    with open(out / 'meta.json', 'w', encoding='utf8') as f:
        json.dump(meta, f, indent=1)


def write_boards(out, n_lessons):
    need = {}
    with open(sb.smc.DATA / 'positions.jsonl', encoding='utf8') as f:
        for line in f:
            o = json.loads(line)
            need[f"{o['gameId']}:{o['ply']}"] = o
    (out / 'boards').mkdir()
    for bb in dict.fromkeys(bb for L in sb.lessons[:n_lessons] for bb in L):
        o = need.get(bb)
        mv = sb.boards[bb]
        rec = {'board': bb, 'fen': o['fen'] if o else None, 'history': o['history'] if o else None,
               'moves': [u for _, u in mv], 'rows': [int(i) for i, _ in mv],
               'cells': [sorted(int(c) for c in sb.idx[bb][m]) for m in range(len(mv))],
               'categories': sb.cats[bb],
               'certificate_sha256': [(sb.cert.get((bb, u)) or (None, None))[1] for _, u in mv]}
        with open(out / 'boards' / (bb.replace(':', '_') + '.json'), 'w', encoding='utf8') as f:
            json.dump(rec, f)


def compare_original(out, events_npz, n_lessons):
    z = np.load(events_npz)
    keep = np.nonzero(z['lesson'] < n_lessons)[0]
    recs = [json.loads(line) for line in open(out / 'events.jsonl', encoding='utf8')]
    counts = {k: 0 for k in FIELDS}
    first = []
    if len(keep) != len(recs):
        counts['length'] = abs(len(keep) - len(recs))
    for i, (k, r) in enumerate(zip(keep, recs)):
        o = {'lesson': int(z['lesson'][k]), 'pass': int(z['pass_idx'][k]), 'board': int(z['board'][k]),
             'j': int(z['j'][k]), 'row': int(z['row'][k]), 'top': int(z['top'][k]),
             's_j': np.float32(z['s_j'][k]), 's_top': np.float32(z['s_top'][k]), 'p_j': np.float32(z['p_j'][k]),
             'o_true': int(z['o_true'][k]), 'o_used': int(z['o_used'][k]), 'skipped': int(z['skipped'][k]),
             'uci': str(z['uci'][k])}
        q = {'lesson': r['lesson'], 'pass': r['pass'], 'board': r['board_pos'], 'j': r['j'], 'row': r['row'],
             'top': r['top'], 's_j': np.float32(r['s'][r['j']]), 's_top': np.float32(max(r['s'])),
             'p_j': np.float32(r['p'][r['j']]), 'o_true': r['o_true'], 'o_used': r['o_used'],
             'skipped': r['skipped'], 'uci': r['uci']}
        for f in FIELDS:
            if o[f] != q[f]:
                counts[f] += 1
                if len(first) < 20:
                    first.append({'index': i, 'field': f, 'original': str(o[f]), 'recorded': str(q[f])})
    total = sum(counts.values())
    res = {'n_original': int(len(keep)), 'n_recorded': len(recs), 'mismatch_counts': counts,
           'first_mismatches': first}
    with open(out / 'compare.json', 'w', encoding='utf8') as f:
        json.dump(res, f, indent=1)
    verdict = 'PASS' if total == 0 else 'FAIL'
    print(f'COMPARE {verdict}: {total} mismatches over {len(recs)} recorded vs {len(keep)} original events')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', required=True)
    ap.add_argument('--seed', type=int, required=True)
    ap.add_argument('--lessons', type=int, required=True)
    ap.add_argument('--no-record', action='store_true')
    ap.add_argument('--reverse', action='store_true')
    ap.add_argument('--snap', default='')
    ap.add_argument('--compare-original')
    a = ap.parse_args()
    out = Path(a.out)
    if out.exists() and any(out.iterdir()):
        sys.exit(f'refusing to write into non-empty {out}')
    if a.compare_original and a.no_record:
        sys.exit('--compare-original needs the recording')
    out.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    load_ref()
    if not 0 < a.lessons <= sb.NL1:
        sys.exit(f'--lessons must be 1..{sb.NL1} (teaching-only replay)')
    record = not a.no_record
    snap = {int(x) for x in a.snap.split(',') if x}
    write_meta(out, a.seed, a.lessons)
    if record:
        write_boards(out, a.lessons)
    res = run_lessons(a.seed, a.lessons, out, record, a.reverse, snap)
    wall = time.time() - t0
    if a.compare_original:
        compare_original(out, a.compare_original, a.lessons)
    try:
        import psutil
        mi = psutil.Process().memory_info()
        peak = round(getattr(mi, 'peak_wset', mi.rss) / 2 ** 20, 1)  # Windows peak working set
    except ImportError:
        peak = None
    bytes_written = sum(f.stat().st_size for f in out.rglob('*') if f.is_file())
    summary = {'lesson_end': res['lesson_end'], 'n_events': res['n_events'], 'wall_s': round(wall, 1),
               'peak_rss_mb': peak, 'bytes_written': bytes_written, 'record': record, 'reverse': a.reverse}
    with open(out / 'summary.json', 'w', encoding='utf8') as f:
        json.dump(summary, f, indent=1)
    print(f'done: {res["n_events"]} events, wall {wall:.0f}s, peak {peak} MB, {bytes_written} bytes')


if __name__ == '__main__':
    main()
