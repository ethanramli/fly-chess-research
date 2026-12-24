"""Copy a Kenyon-cell data folder with each board's own average removed from its legal moves. No answers are read.
  python centre_boards.py SOURCE OUT [--noise 0.01 --spread-from TRAIN_FOLDER] [--no-centre]
--noise adds random noise to every cell before centring; its spread is that share of the cell's spread over all rows of TRAIN_FOLDER.
OUT holds the same small files plus a new kc-cache.f32, so every script that reads the source folder also reads OUT."""
import argparse, itertools, json, os, shutil
from pathlib import Path
import numpy as np

KC_N = 5177


def rows_of(folder):
    rows = json.loads((Path(folder) / 'keys.json').read_text(encoding='utf8'))['rows']
    return rows, np.memmap(Path(folder) / 'kc-cache.f32', '<f4', 'r', shape=(len(rows), KC_N))


def spread(X):
    n, s1, s2 = len(X) - 1, np.zeros(KC_N), np.zeros(KC_N)  # row 0 is the blank row
    for i in range(1, len(X), 2000):
        A = np.asarray(X[i:i + 2000], np.float64); s1 += A.sum(0); s2 += (A * A).sum(0)
    return np.sqrt(np.maximum(s2 / n - (s1 / n) ** 2, 0))


def main(argv=None):
    p = argparse.ArgumentParser(); p.add_argument('source'); p.add_argument('out')
    p.add_argument('--noise', type=float, default=0.); p.add_argument('--spread-from'); p.add_argument('--no-centre', action='store_true')
    a = p.parse_args(argv); src, out = Path(a.source), Path(a.out)
    rows, X = rows_of(src); out.mkdir(parents=True, exist_ok=True)
    sd = a.noise * spread(rows_of(a.spread_from or src)[1]) if a.noise else None
    rng = np.random.default_rng([20261224, len(rows)]); seen = set()
    tmp = out / 'kc-cache.tmp'
    with open(tmp, 'wb') as f:
        f.write(np.asarray(X[0]).tobytes())
        for board, group in itertools.groupby(range(1, len(rows)), lambda i: rows[i].partition('|')[0]):
            assert board not in seen, f'rows of board {board} are not together'
            seen.add(board); g = list(group); A = np.asarray(X[g[0]:g[-1] + 1], np.float64)
            if sd is not None: A = A + rng.normal(size=A.shape) * sd
            if not a.no_centre: A = A - A.mean(0)
            f.write(A.astype('<f4').tobytes())
    for f in src.iterdir():
        if f.is_file() and not f.name.startswith('kc-cache') and f.name != 'manifest.json': shutil.copy2(f, out / f.name)
    (out / 'manifest.json').write_text(json.dumps({'status': 'complete', 'source': str(src), 'centred': not a.no_centre, 'noise': a.noise,
                                                   'spread_from': a.spread_from, 'boards': len(seen), 'rows': len(rows)}, indent=1), encoding='utf8')
    os.replace(tmp, out / 'kc-cache.f32')
    print(f'{out.name}: {len(seen)} boards, {len(rows)} rows')


if __name__ == '__main__': main()
