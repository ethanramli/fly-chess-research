# scaling_check.py (Volume 3 ch4-5, Phase A step 1): floor share, max |Z| and saturation of the dense memories. Rules: research/reports/lesson-swap/README.md.
# Child: python scaling_check.py --memory NAME --weights W.npz --out OUT.json (env vars set by the driver). Driver: python scaling_check.py (no args).
import argparse, hashlib, importlib.util, json, os, subprocess, sys
from datetime import datetime
import numpy as np

REPO = r'C:\Users\ethan\Documents\fly-chess-research'
HERE = os.path.dirname(os.path.abspath(__file__))
MOD_PATH = os.path.join(REPO, '.codebase', 'scripts', 'reasoning', 'stage_b87_dense.py')
RULES = os.path.join(REPO, 'research', 'reports', 'lesson-swap', 'README.md')
MAN = os.path.join(HERE, 'scaling-manifest.json')
SUMMARY = os.path.join(HERE, 'scaling-summary.json')
DENSE = os.path.join(REPO, 'runs', 'dense-memory-2026-12-20', 'arms')
CTRL = os.path.join(REPO, 'runs', 'control-wiring-transfer-2026-12-19')
MEMS = {  # name -> (arm folder, CHESS_DATA); same as run.py
    'fly': (os.path.join(DENSE, 'tune-eta0.3-single0'), os.path.join(REPO, 'runs', 'restart-data-2026-12-09', 'boards-train-1201-1600-gaze')),
    'eyes-to-kenyon': (os.path.join(DENSE, 'eyes-to-kenyon'), os.path.join(CTRL, 'eyes-to-kenyon-train')),
    'shuffled-wiring': (os.path.join(DENSE, 'shuffled-wiring'), os.path.join(CTRL, 'shuffled-train')),
}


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


def child(a):
    spec = importlib.util.spec_from_file_location('b87', MOD_PATH)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    with np.load(a.weights) as z:
        W, Wd = z['W'], z['W_delay']  # W_delay is one (5177, 31) store: the start of lesson NL1
    floor = m.SD < 1e-6
    shares, maxz = [], []
    for b in m.fl:
        Z, zz = m.Zc(b)
        zz = np.asarray(zz, np.float64)
        shares += list((Z[:, floor].astype(np.float64) ** 2).sum(1) / zz)
        maxz += list(np.abs(Z).max(1))
    shares, maxz = np.asarray(shares, np.float64), np.asarray(maxz, np.float64)
    sat = []
    for L in range(m.nL):
        Ws = Wd if L == m.NL1 else W[L]
        H = np.concatenate([m.hm(Ws, b).ravel() for b in m.lessons[L]])
        sat.append(float(np.mean(np.abs(H) > 0.99)))
    out = dict(memory=a.memory, weights_sha256=sha(a.weights), n_floor=int(floor.sum()),
               floor_share=dict(median=float(np.median(shares)), q25=float(np.percentile(shares, 25)),
                                q75=float(np.percentile(shares, 75)), share_gt_0_5=float(np.mean(shares > 0.5))),
               max_abs_z=dict(median=float(np.median(maxz)), max=float(np.max(maxz))),
               sat_per_lesson=sat, sat_mean=float(np.mean(sat)))
    write_json(a.out, out)
    print(f'{a.memory} n_floor {out["n_floor"]} floor_share median {out["floor_share"]["median"]:.4f} '
          f'max_abs_z median {out["max_abs_z"]["median"]:.3f} sat_mean {out["sat_mean"]:.4f}', flush=True)


def driver():
    base = json.load(open(os.path.join(REPO, 'runs', 'phase-a-pilot-2026-12-19', 'manifest.json')))['base_env']
    weights = {n: os.path.join(arm, 'savew-s37.npz') for n, (arm, _) in MEMS.items()}
    outs = {n: os.path.join(HERE, f'{n}-scaling.json') for n in MEMS}
    man = dict(status='running', pid=os.getpid(), start=now(), end=None,
               rules='research/reports/lesson-swap/README.md', rules_sha256=sha(RULES),
               code_sha256={'scaling_check.py': sha(os.path.abspath(__file__)), 'stage_b87_dense.py': sha(MOD_PATH)},
               inputs={n: dict(weights=weights[n], sha256=sha(weights[n]), data=MEMS[n][1]) for n in MEMS},
               children={}, returncodes={})
    write_json(MAN, man)
    for name, (arm, data) in MEMS.items():  # sequential: one child at a time
        extra = dict(CHESS_DATA=data, CODE='dense', ETA='0.3', SINGLE='0', OMP_NUM_THREADS='1', MKL_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1')
        env = {**os.environ, **{k: str(v) for k, v in {**base, **extra}.items() if k != 'SAVEW'}}
        env.pop('SAVEW', None)
        cmd = [sys.executable, '-u', os.path.abspath(__file__), '--memory', name, '--weights', weights[name], '--out', outs[name]]
        with open(os.path.join(HERE, f'{name}-scaling.out'), 'w') as out:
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
    write_json(SUMMARY, {n: json.load(open(outs[n])) for n in MEMS})
    man.update(status='done', end=now())
    write_json(MAN, man)
    print('done', json.dumps(man['returncodes']), flush=True)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--memory')
    ap.add_argument('--weights')
    ap.add_argument('--out')
    a = ap.parse_args()
    if a.memory is None:
        driver()
    else:
        child(a)
