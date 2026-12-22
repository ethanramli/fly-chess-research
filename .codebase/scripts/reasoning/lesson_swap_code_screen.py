# code_screen.py (Volume 3 ch4, Phase A step 1, lesson swap check 5): replay the fly's events with alternative code variants and masks. Rules: research/reports/lesson-swap/README.md.
# Child: python code_screen.py --memory NAME --events PATH --out OUT.json (env vars set by the driver, CODE=dense). Driver: python code_screen.py (no args).
import argparse, hashlib, importlib.util, json, os, subprocess, sys
from datetime import datetime
import numpy as np

REPO = r'C:\Users\ethan\Documents\fly-chess-research'
HERE = os.path.dirname(os.path.abspath(__file__))
MOD_PATH = os.path.join(REPO, '.codebase', 'scripts', 'reasoning', 'stage_b87_dense.py')
RULES = os.path.join(REPO, 'research', 'reports', 'lesson-swap', 'README.md')
EVENTS = os.path.join(REPO, 'runs', 'dense-memory-2026-12-20', 'arms', 'tune-eta0.3-single0',
                      'sB87-dense-s37-local-doplin-boards-train-1201-1600-gaze-T1.0-neghard-sh0.5-eta0.3-strict.events.npz')
MAN = os.path.join(HERE, 'screen-manifest.json')
SUMMARY = os.path.join(HERE, 'screen-summary.json')
RECORDS = os.path.join(HERE, 'screen-records.jsonl')
DENSE = os.path.join(REPO, 'runs', 'dense-memory-2026-12-20', 'arms')
CTRL = os.path.join(REPO, 'runs', 'control-wiring-transfer-2026-12-19')
MEMS = {  # name -> (arm folder, CHESS_DATA); same as scaling_check.py
    'fly': (os.path.join(DENSE, 'tune-eta0.3-single0'), os.path.join(REPO, 'runs', 'restart-data-2026-12-09', 'boards-train-1201-1600-gaze')),
    'eyes-to-kenyon': (os.path.join(DENSE, 'eyes-to-kenyon'), os.path.join(CTRL, 'eyes-to-kenyon-train')),
    'shuffled-wiring': (os.path.join(DENSE, 'shuffled-wiring'), os.path.join(CTRL, 'shuffled-train')),
}
ARMS = [('scaled/real', 'scaled', 'real'), ('scaled/full', 'scaled', 'full'),
        ('nofloor/real', 'nofloor', 'real'), ('centred/real', 'centred', 'real')]  # same-code arms adjacent: one code cached at a time


def sha(path):
    with open(path, 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


def now():
    return datetime.now().astimezone().isoformat(timespec='seconds')


def write_json(path, obj):
    tmp = path + '.tmp'
    with open(tmp, 'w') as f:
        json.dump(obj, f, indent=1)
    os.replace(tmp, path)  # atomic rewrite


def stats(xs):
    xs = np.asarray(xs, np.float64)
    return dict(median=float(np.median(xs)), q25=float(np.percentile(xs, 25)), q75=float(np.percentile(xs, 75)))


def child(a):
    spec = importlib.util.spec_from_file_location('b87', MOD_PATH)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    assert m.DENSE, 'run with CODE=dense (the driver sets it)'
    with np.load(a.events) as f:
        ev = {k: f[k] for k in f.files}  # read once
    assert list(ev['board_ids']) == list(m.fl), 'board_ids differ from module fl'
    masks = {'real': m.Mk, 'full': np.ones_like(m.Mk)}
    cache = {}

    def codes(variant, b):
        key = (variant, b)
        if key not in cache:
            if any(k[0] != variant for k in cache):
                cache.clear()  # keep RAM to one code variant (~0.6 GB)
            if variant == 'scaled':
                Z, zz = m.Zc(b)
                zz = np.asarray(zz, np.float64)
            elif variant == 'nofloor':
                Z = m.Zc(b)[0].copy()
                Z[:, m.SD < 1e-6] = 0
                zz = (Z.astype(np.float64) ** 2).sum(1)
            elif variant == 'centred':
                Xr = np.asarray(m.X[[i for i, _ in m.boards[b]]], np.float64)
                Z = (Xr - m.MU).astype(np.float32)
                zz = (Z.astype(np.float64) ** 2).sum(1)
            else:
                raise ValueError(variant)
            cache[key] = (Z, zz)
        return cache[key]

    def board_score(Z, Wf, b):
        # Same rule as stage_b87_dense.board_score: share of safe moves among the tied top moves.
        s = np.tanh(Z @ Wf) @ m.v
        best = s == s.max()
        return float(m.safe[b][best].mean())

    arms, selfcheck, unit = {}, 0.0, {}
    taught = [b for Lb in m.lessons for b in Lb]
    v2 = np.asarray(m.v, np.float64) ** 2
    for name, variant, mname in ARMS:
        mask = masks[mname]
        per = []
        for L in range(m.nL):
            Wf = np.zeros((m.SD.shape[0], m.v.shape[0]), np.float32)  # empty store per lesson
            for i in np.nonzero(ev['lesson'] == L)[0]:
                if ev['skipped'][i]:
                    continue
                b = m.fl[int(ev['board'][i])]
                j = int(ev['j'][i])
                assert m.boards[b][j][1] == str(ev['uci'][i]), f'move mismatch at event {i}'
                o = float(ev['o_used'][i])
                Z, zz = codes(variant, b)
                hh = np.tanh(Z[j] @ Wf)
                vec = m.ETA * (o - np.tanh(hh @ m.v)) * m.v * m.post(hh) * m.gain(hh)
                Wf += np.outer(Z[j] / zz[j], vec).astype(np.float32) * mask
            sc = float(np.mean([board_score(codes(variant, b)[0], Wf, b) for b in m.lessons[L]]))
            if name == 'scaled/real':
                ref = m.lesson_score(Wf, L)
                assert abs(ref - sc) < 1e-9, f'scorer mismatch lesson {L}: {ref} vs {sc}'
                selfcheck = max(selfcheck, abs(ref - sc))
            per.append(sc)
            print(f'arm {name} lesson {L} score {sc:.4f}', flush=True)
        arms[name] = dict(per_lesson=per, mean=float(np.mean(per)))
        if mname == 'real':  # closed-form reader and spread of the code, once per code variant
            rd, top1, top10, pr = [], [], [], []
            for L in range(m.nL):
                sel = {}
                for i in np.nonzero((ev['lesson'] == L) & ~ev['skipped'].astype(bool))[0]:
                    sel[(int(ev['board'][i]), int(ev['j'][i]))] = float(ev['o_true'][i])
                keys = sorted(sel)
                Xt = np.stack([codes(variant, m.fl[bi])[0][j] for bi, j in keys]).astype(np.float64)
                y = np.array([sel[k] for k in keys])
                K = Xt @ Xt.T
                lam = 1e-3 * np.trace(K) / len(y)
                al = np.linalg.solve(K + lam * np.eye(len(y)), y)
                wv = Xt.T @ al
                sc = []
                for b in m.lessons[L]:
                    s = codes(variant, b)[0].astype(np.float64) @ wv
                    sc.append(float(m.safe[b][s == s.max()].mean()))
                rd.append(float(np.mean(sc)))
                Xc = Xt - Xt.mean(0)
                ev_ = np.clip(np.linalg.eigvalsh(Xc @ Xc.T)[::-1], 0, None)
                top1.append(float(ev_[0] / ev_.sum())); top10.append(float(ev_[:10].sum() / ev_.sum()))
                pr.append(float(ev_.sum() ** 2 / (ev_ ** 2).sum()))
            arms[name].update(ridge_reader=dict(per_lesson=rd, mean=float(np.mean(rd))),
                              spread=dict(top1=stats(top1), top10=stats(top10), participation=stats(pr)))
            print(f'arm {name} ridge reader {np.mean(rd):.4f} top1 {np.median(top1):.3f}', flush=True)
        M = np.asarray(mask, np.float64)  # unit gain for this arm while its code is cached
        gs = []
        for b in taught:
            Z, zz = codes(variant, b)
            gs += list((((Z.astype(np.float64) ** 2) @ M) / zz[:, None]) @ v2)
        unit[name] = stats(gs)

    out = dict(memory=a.memory, events=dict(path=a.events, sha256=sha(a.events)), module_sha256=sha(MOD_PATH),
               arms=arms, unit_gain=unit, scorer_selfcheck_max_diff=selfcheck)
    write_json(a.out, out)
    print(f'{a.memory} done selfcheck {selfcheck:.2e}', flush=True)


def driver():
    base = json.load(open(os.path.join(REPO, 'runs', 'phase-a-pilot-2026-12-19', 'manifest.json')))['base_env']
    outs = {n: os.path.join(HERE, f'{n}-screen.json') for n in MEMS}
    man = dict(status='running', pid=os.getpid(), start=now(), end=None,
               rules='research/reports/lesson-swap/README.md', rules_sha256=sha(RULES),
               code_sha256={'code_screen.py': sha(os.path.abspath(__file__)), 'stage_b87_dense.py': sha(MOD_PATH)},
               events=EVENTS, events_sha256=sha(EVENTS), children={}, returncodes={})
    write_json(MAN, man)
    for name, (arm, data) in MEMS.items():  # sequential: one child at a time
        extra = dict(CHESS_DATA=data, CODE='dense', ETA='0.3', SINGLE='0', OMP_NUM_THREADS='1', MKL_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1')
        env = {**os.environ, **{k: str(v) for k, v in {**base, **extra}.items() if k != 'SAVEW'}}
        env.pop('SAVEW', None)
        cmd = [sys.executable, '-u', os.path.abspath(__file__), '--memory', name, '--events', EVENTS, '--out', outs[name]]
        with open(os.path.join(HERE, f'{name}-screen.out'), 'w') as out:
            p = subprocess.Popen(cmd, env=env, stdout=out, stderr=subprocess.STDOUT, cwd=HERE)
            man['children'][name] = dict(pid=p.pid, start=now())
            write_json(MAN, man)
            man['returncodes'][name] = p.wait()
            man['children'][name]['end'] = now()
            write_json(MAN, man)
    bad = [n for n in MEMS if man['returncodes'][n] != 0 or not os.path.exists(outs[n])]
    if bad:
        man.update(status='failed', end=now())
        write_json(MAN, man)
        print('FAILED', man['returncodes'], flush=True)
        sys.exit(1)
    res = {n: json.load(open(outs[n])) for n in MEMS}
    write_json(SUMMARY, res)
    tmp = RECORDS + '.tmp'
    with open(tmp, 'w') as f:
        for n, d in res.items():
            for arm, r in d['arms'].items():
                for L, s in enumerate(r['per_lesson']):  # lesson = 0-based index, as in the events file
                    f.write(json.dumps(dict(memory=n, arm=arm, lesson=L, score=s)) + '\n')
    os.replace(tmp, RECORDS)
    man.update(status='done', end=now())
    write_json(MAN, man)
    print('done', json.dumps(man['returncodes']), flush=True)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--memory')
    ap.add_argument('--events')
    ap.add_argument('--out')
    a = ap.parse_args()
    if a.memory is None:
        driver()
    else:
        child(a)
