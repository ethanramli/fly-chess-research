"""Phase A step 2 fix screen (rules: research/reports/phase-a-fixes/README.md). Code: stage_b88_fixes.py.
One job at a time (MAXP=1). Restart-safe: finished arms and outputs are skipped. Never kills other processes."""
import hashlib, json, os, shutil, subprocess, sys, time, datetime, glob
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
os.chdir(REPO)
os.environ.update(OMP_NUM_THREADS='1', MKL_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1')  # 1 CPU per job
PILOT = json.load(open('runs/phase-a-pilot-2026-12-19/manifest.json'))
BASE_ENV = PILOT['base_env']
B88 = '.codebase/scripts/reasoning/stage_b88_fixes.py'
SCORE = '.codebase/scripts/reasoning/score_twin_pairs.py'
KNN = '.codebase/scripts/reasoning/engineered_knn_memory.py'
REF = REPO / 'runs/dense-memory-2026-12-20/arms/tune-eta0.3-single1'
CW = 'runs/control-wiring-transfer-2026-12-19'
PROBE = REPO / 'runs/lesson-swap-2026-12-22/reader-probe.json'
WIRINGS = {
    'fly': (str(REPO / 'runs/restart-data-2026-12-09/boards-train-1201-1600-gaze'), 'runs/phase-a-pilot-2026-12-19/twins-gaze'),
    'eyes-to-kenyon': (str(REPO / CW / 'eyes-to-kenyon-train'), f'{CW}/eyes-to-kenyon-twins'),
    'shuffled-wiring': (str(REPO / CW / 'shuffled-train'), f'{CW}/shuffled-twins'),
}
FIXES = {
    'base': {}, 'proj1': {'PROJ': '1'}, 'proj2': {'PROJ': '2'}, 'proj8': {'PROJ': '8'}, 'proj32': {'PROJ': '32'},
    'whiten0.01': {'WHITEN': '0.01'}, 'whiten0.1': {'WHITEN': '0.1'}, 'whiten1': {'WHITEN': '1'},
    'both': {'CODE': 'both'}, 'bpl5': {'BPL': '5'}, 'bpl10': {'BPL': '10'},
    'bpl40': {'BPL': '40', 'NL1': '5', 'NL2': '5'},
}
MAXP = 1


def now():
    return f'{datetime.datetime.now():%Y-%m-%d %H:%M:%S}'


def log(m):
    with open(HERE / 'run.log', 'a') as f: f.write(f'{now()} {m}\n')


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def write_json(name, obj):
    (HERE / name).write_text(json.dumps(obj, indent=1, default=str))


def run_many(jobs):
    """jobs: list of (name, args, env or None[, cwd]). Runs up to MAXP at once; stops on failure."""
    running = {}
    jobs = list(jobs)
    while jobs or running:
        for k, p in list(running.items()):
            if p.poll() is not None:
                log(f'{k} exit {p.returncode}')
                if p.returncode: sys.exit(p.returncode)
                del running[k]
        while jobs and len(running) < MAXP:
            job = jobs.pop(0)
            k, args, env = job[:3]
            cwd = job[3] if len(job) > 3 else None
            running[k] = subprocess.Popen(args, stdout=open(HERE / f'{k}.out', 'w'), stderr=subprocess.STDOUT,
                                          env=env, cwd=cwd)
            log(f'{k} start pid {running[k].pid}')
        time.sleep(15)


def arm_name(w, f):
    return f'{w}-{f}'


def arm_dir(n):
    return HERE / 'arms' / n


def arm_done(n):
    return (arm_dir(n) / 'savew-s37.npz').exists()


def arm_job(w, f):
    n = arm_name(w, f)
    d = arm_dir(n)
    d.mkdir(parents=True, exist_ok=True)
    shutil.copy(REPO / B88, d / 'stage_b88_fixes.py')
    env = {**os.environ, **BASE_ENV, 'CHESS_DATA': WIRINGS[w][0], 'CODE': 'dense', 'ETA': '0.3', 'SINGLE': '1',
           'SAVEW': str(d / 'savew-s37.npz'), **FIXES[f]}
    return (n, [sys.executable, '-u', str(d / 'stage_b88_fixes.py'), '37'], env, str(d))


def score_job(w, f):
    n = arm_name(w, f)
    train, twins = WIRINGS[w]
    return (f'score-{n}', [sys.executable, SCORE, '--train-data', train, '--twins', twins,
                           '--weights', str(arm_dir(n) / 'savew-s37.npz'), '--snapshot', 'last',
                           '--out', str(HERE / f'score-{n}.json')], None)


def arm_json(d):
    """The arm's result json: the one non-events json holding 'fast'. Returns dict or None."""
    for p in sorted(glob.glob(str(d / '*.json'))):
        if 'events' in Path(p).name: continue
        data = json.load(open(p))
        if isinstance(data, dict) and 'fast' in data: return data
    return None


def first(d, pat):
    fs = sorted(glob.glob(str(d / pat)))
    return fs[0] if fs else None


def equivalence():
    """Same-code check: fly-base must equal the stage B87 run it copies (rules step 1)."""
    d = arm_dir(arm_name('fly', 'base'))
    a = np.load(d / 'savew-s37.npz')
    b = np.load(REF / 'savew-s37.npz')
    checks = [{'check': 'npz W in both', 'equal': 'W' in a.files and 'W' in b.files}]
    for k in a.files:
        if k in b.files and k != 'args':
            checks.append({'check': f'npz {k}', 'equal': bool(np.array_equal(a[k], b[k]))})
    # args differ by design: own SAVEW path, and B88 records PROJ and WHITEN
    drop = lambda z: {k: v for k, v in json.loads(str(z['args'])).items() if k not in ('SAVEW', 'PROJ', 'WHITEN')}
    checks.append({'check': 'npz args (no SAVEW/PROJ/WHITEN)', 'equal': drop(a) == drop(b)})
    ra, rb = first(d, '*.records.jsonl'), first(REF, '*.records.jsonl')
    checks.append({'check': 'records.jsonl bytes', 'equal': ra is not None and rb is not None and
                   open(ra, 'rb').read() == open(rb, 'rb').read()})
    ja, jb = arm_json(d), arm_json(REF)
    for k in ('fast', 'acq', 'e'):
        checks.append({'check': f'json {k}', 'equal': ja is not None and jb is not None and ja.get(k) == jb.get(k)})
    equal = all(c['equal'] for c in checks)
    write_json('equiv.json', {'equal': equal, 'checks': checks})
    log(f'equivalence equal={equal}')
    return equal


def results():
    recs = []
    for w in WIRINGS:
        for f in FIXES:
            n = arm_name(w, f)
            aj, sp = arm_json(arm_dir(n)), HERE / f'score-{n}.json'
            if aj is None or not sp.exists():
                log(f'missing record {n}')
                continue
            sc = json.load(open(sp))
            recs.append({'wiring': w, 'fix': f, 'taught': float(np.mean(aj['fast'])),
                         'retention': sc['all_legal_taught_boards']['safe_share'], 'twin': sc['pair_accuracy'],
                         'ties': sc.get('ties'), 'pairs': sc.get('pairs'), 'games': sc.get('games'),
                         'code_check': sc.get('code_check')})
        for mode in ('knn', 'lookup'):
            p = HERE / f'knn-{w}-{mode}-kc.json'
            if p.exists():
                k = json.load(open(p))
                recs.append({'wiring': w, 'fix': f'{mode}-kc', 'taught': k['taught'],
                             'retention': k['retention'], 'twin': k['pair_accuracy']})
    p = HERE / 'knn-fly-knn-eyes.json'
    if p.exists():
        k = json.load(open(p))
        recs.append({'wiring': 'fly', 'fix': 'knn-eyes', 'taught': k['taught'],
                     'retention': k['retention'], 'twin': k['pair_accuracy']})
    return recs


def summarise(recs, equiv_ok):
    by = {(r['wiring'], r['fix']): r for r in recs}
    out = {}
    for f in list(FIXES) + ['knn-kc', 'lookup-kc']:
        fly = by.get(('fly', f))
        ctrl = [by.get((w, f)) for w in ('eyes-to-kenyon', 'shuffled-wiring')]
        if fly is None or None in ctrl:
            out[f] = {'verdict': 'incomplete'}
            continue
        t = fly['taught']
        lead = fly['twin'] - max(c['twin'] for c in ctrl)
        if t < 0.50: verdict = 'drop'
        elif t >= 0.70 and lead >= 0.05: verdict = 'keep'
        elif t >= 0.70: verdict = 'learns-no-lead'
        else: verdict = 'inconclusive'
        out[f] = {'fly_taught': t, 'fly_twin': fly['twin'], 'lead': lead,
                  'control_twins': [c['twin'] for c in ctrl], 'verdict': verdict}
    return {'status': 'done', 'equivalence': equiv_ok, 'fixes': out, 'end': now()}


def body():
    for w in ('eyes-to-kenyon', 'shuffled-wiring'):
        for f in ('keys.json', 'kc-cache.f32'):
            assert (Path(WIRINGS[w][0]) / f).exists(), f'missing {f} in {WIRINGS[w][0]}'
    assert Path(WIRINGS['fly'][0]).is_dir(), 'missing fly train folder'
    assert REF.is_dir(), 'missing same-code reference folder'

    # Step 1: same-code check
    if not arm_done(arm_name('fly', 'base')):
        run_many([arm_job('fly', 'base')])
    if not equivalence():
        write_json('summary.json', {'status': 'failed-equivalence', 'end': now()})
        log('equivalence failed; stop')
        sys.exit(1)

    # Step 2 and 3: arms, each scored right after it finishes
    order = [('fly', 'base'), ('eyes-to-kenyon', 'base'), ('shuffled-wiring', 'base')] + \
            [(w, f) for f in FIXES if f != 'base' for w in ('fly', 'eyes-to-kenyon', 'shuffled-wiring')]
    for w, f in order:
        n = arm_name(w, f)
        jobs = []
        if not arm_done(n): jobs.append(arm_job(w, f))
        if not (HERE / f'score-{n}.json').exists(): jobs.append(score_job(w, f))
        if jobs: run_many(jobs)

    # Step 4: engineered memory on each wiring's base events
    jobs = []
    for w in WIRINGS:
        ev = sorted(glob.glob(str(arm_dir(arm_name(w, 'base')) / '*.events.npz')))
        assert ev, f'no base events for {w}'
        train, twins = WIRINGS[w]
        for mode in ('knn', 'lookup'):
            out = HERE / f'knn-{w}-{mode}-kc.json'
            if not out.exists():
                jobs.append((f'knn-{w}-{mode}-kc', [sys.executable, KNN, '--events', ev[0], '--train-data', train,
                                                    '--twins', twins, '--mode', mode, '--view', 'kc',
                                                    '--out', str(out)], None))
    ev = sorted(glob.glob(str(arm_dir(arm_name('fly', 'base')) / '*.events.npz')))[0]
    out = HERE / 'knn-fly-knn-eyes.json'
    if not out.exists():
        jobs.append(('knn-fly-knn-eyes', [sys.executable, KNN, '--events', ev, '--train-data', WIRINGS['fly'][0],
                                          '--twins', WIRINGS['fly'][1], '--mode', 'knn', '--view', 'eyes',
                                          '--train-eyes', 'runs/transfer-check-2026-12-19/eyes-train.f32',
                                          '--twin-eyes', 'runs/transfer-check-2026-12-19/eyes-twins.f32',
                                          '--out', str(out)], None))
    if jobs: run_many(jobs)

    # Step 5: records and summary
    recs = results()
    (HERE / 'records.jsonl').write_text(''.join(json.dumps(r) + '\n' for r in recs))
    write_json('summary.json', summarise(recs, True))
    log('summary written')


def main():
    logged = False
    while not PROBE.exists():
        if not logged:
            log('waiting for runs/lesson-swap-2026-12-22/reader-probe.json')
            logged = True
        time.sleep(60)
    log('reader-probe.json found; start')
    files = {'B88': REPO / B88, 'SCORE': REPO / SCORE, 'KNN': REPO / KNN, 'this file': Path(__file__).resolve()}
    manifest = {'status': 'running', 'pid': os.getpid(), 'argv': sys.argv, 'start': now(), 'volume': 3,
                'chapter': 4, 'step': 'Phase A step 2', 'rules': 'research/reports/phase-a-fixes/README.md',
                'sha256': {k: sha(v) for k, v in files.items()}, 'base_env': BASE_ENV,
                'wirings': {w: {'train': t, 'twins': tw} for w, (t, tw) in WIRINGS.items()}}
    write_json('manifest.json', manifest)
    try:
        body()
    except BaseException as e:
        manifest.update(status='failed', end=now(), reason=f'{type(e).__name__}: {e}')
        write_json('manifest.json', manifest)
        log(f'failed: {manifest["reason"]}')
        raise
    manifest.update(status='done', end=now(), reason='ok')
    write_json('manifest.json', manifest)
    log('done')


if __name__ == '__main__':
    main()
