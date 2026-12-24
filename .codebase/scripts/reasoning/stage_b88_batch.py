"""Run and score many arms of stage_b88_fixes.py. Arms on the same data share one process, so boards, scaling and eigenvectors load once.
  python stage_b88_batch.py jobs.json [how many wirings at once, default 1: each needs a free core and about 1 GB]
jobs.json: [{"dir": output folder, "seed": 37, "env": {settings}, "twins": twin folder, "score": output file}, ...]
Relative paths count from the repo. Restart-safe: an arm whose score file exists is skipped.
Each arm waits until enough RAM is free to leave 3 GB for the rest of the laptop."""
import argparse, contextlib, gc, json, os, sys, time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

ONE = dict(OMP_NUM_THREADS='1', MKL_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1')


def free_gb():
    """RAM that is free now, in GB (Windows)."""
    import ctypes
    b = (ctypes.c_ulonglong * 8)(); b[0] = 64  # MEMORYSTATUSEX: size and load share the first 8 bytes, available RAM is the third value
    assert ctypes.windll.kernel32.GlobalMemoryStatusEx(b); return b[2] / 2**30


def wait_for_ram(need, free=free_gb, sleep=time.sleep):
    """Blocks until `need` GB are free. Says so once, so a stalled batch explains itself in its log."""
    if free() >= need: return
    print(f'waiting for {need} GB of free RAM, {free():.1f} GB now', flush=True)
    while free() < need: sleep(30)
    print('enough RAM, going on', flush=True)


def group(jobs):
    """All arms of one data folder, one after another. Returns one (folder, learn, score) row of CPU seconds per arm."""
    start, rows = dict(os.environ), []
    os.environ.update(CHESS_DATA=jobs[0]['env']['CHESS_DATA'])  # sparse_memory_chess reads it on import
    import stage_b88_fast as fast
    import score_twin_pairs_fast as sf
    import sparse_memory_chess as smc
    import functools; smc.sm.sha256 = functools.lru_cache(None)(smc.sm.sha256)  # the data files do not change during a batch
    os.chdir(smc.sm.REPO); assert smc.DATA == Path(jobs[0]['env']['CHESS_DATA']).resolve(), f'this process already holds the data of {smc.DATA}'
    for j in jobs:
        d, out = Path(j['dir']).resolve(), Path(j['score']).resolve()
        if out.exists(): continue
        wait_for_ram(3.7 if rows else 4)  # the first arm adds about 1 GB, a later one about 0.7 GB
        d.mkdir(parents=True, exist_ok=True); w = d / f"savew-s{j['seed']}.npz"
        os.environ.clear(); os.environ.update({**start, **j['env'], 'SAVEW': str(w), 'ARM_DIR': str(d)})
        c0 = time.process_time()
        with open(d / 'out.txt', 'w') as f, contextlib.redirect_stdout(f):
            fast.load()['run'](j['seed']); fast.SEEN[:] = [None, {}]; gc.collect(); c1 = time.process_time()  # frees the run's boards, about 700 MB
            a = argparse.Namespace(train_data=j['env']['CHESS_DATA'], twins=j['twins'], weights=str(w), snapshot='last', test_n=480)
            res = sf.st.score(a); assert res['code_check']['pass'], f'{d.name}: the weights and the boards do not belong together'
            out.write_text(json.dumps(res, indent=1), encoding='utf8')
        rows.append((d.name, c1 - c0, time.process_time() - c1)); print('%s: learn %.1f score %.1f CPU seconds' % rows[-1], flush=True)
    return rows


if __name__ == '__main__':
    os.environ.update(ONE); by = {}
    for j in json.load(open(sys.argv[1])): by.setdefault(j['env']['CHESS_DATA'], []).append(j)
    t = time.time()
    with ProcessPoolExecutor(int(sys.argv[2]) if len(sys.argv) > 2 else 1, max_tasks_per_child=1) as p:  # one data folder per process, ever
        n = sum(map(len, p.map(group, by.values())))
    print(f'{n} arms in {time.time() - t:.0f} s')
