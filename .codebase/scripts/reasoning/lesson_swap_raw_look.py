# raw_look.py: raw Kenyon activity on the taught boards, per wiring (lesson-swap check 4 follow-up). Prints counts only.
import importlib.util, json, os, sys
import numpy as np
spec = importlib.util.spec_from_file_location('b87', r'C:\Users\ethan\Documents\fly-chess-research\.codebase\scripts\reasoning\stage_b87_dense.py')
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
floor = m.SD < 1e-6
act, vary, vary_nf, distinct, raw_var_floor, z_var_floor = [], [], [], [], [], []
for b in m.fl:
    A = np.asarray(m.X[[i for i, _ in m.boards[b]]], np.float64)
    Z = m.Zc(b)[0].astype(np.float64)
    act.append((A > 1e-6).sum(1).mean())
    rng = A.max(0) - A.min(0)
    vary.append(int((rng > 1e-6).sum())); vary_nf.append(int((rng[~floor] > 1e-6).sum()))
    distinct.append(len({tuple(np.round(r, 5)) for r in A}) / len(A))
    D = Z - Z.mean(0)
    raw_var_floor.append(float(((A - A.mean(0))[:, floor] ** 2).sum() / max(((A - A.mean(0)) ** 2).sum(), 1e-30)))
    z_var_floor.append(float((D[:, floor] ** 2).sum() / max((D ** 2).sum(), 1e-30)))
q = lambda x: [round(float(np.percentile(x, p)), 4) for p in (25, 50, 75)]
print(json.dumps(dict(memory=os.environ.get('NAME'), n_floor=int(floor.sum()), mean_activity_fit_median=float(np.median(m.MU)),
    active_cells_per_move=q(act), cells_varying_within_board=q(vary), nonfloor_cells_varying=q(vary_nf),
    distinct_raw_codes_share=q(distinct), within_board_raw_var_in_floor=q(raw_var_floor), within_board_z_var_in_floor=q(z_var_floor),
    floor_cells_max_raw=float(np.asarray(m.X[:, floor][:2000]).max()) if floor.any() else None)))
