import os, sys, json, time
for _k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_k] = "2"
import numpy as np

SP = os.path.dirname(os.path.abspath(__file__))
DATA = "C:/Users/ethan/Documents/fly-chess-research/runs/restart-data-2026-12-09/boards-train-1201-1600"
CONC = os.path.join(SP, "concepts.json")
COLS = 5177

# Reuse gaze_probe.py exactly: candidate build, folds, reader protocol (run_set, fit_logit, picks, auc).
GP = os.path.join(SP, "gaze_probe.py")
src = open(GP, encoding="utf-8").read()
pre, rest = src.split("# ---- concepts agreement", 1)
splits, tail = rest.split("# ---- splits, readers", 1)
splits, after_splits = tail.split("outcomes = {'random'", 1)
splits = "# ---- splits, readers" + splits  # run_set and helpers
# Add the window one-hot (gaze8_onehot) as a candidate feature, built in the same loop as the others.
pre = pre.replace("cand_onehot, cand_gaze, cand_near, cand_rays, cand_att = [], [], [], [], []",
                  "cand_onehot, cand_gaze, cand_near, cand_rays, cand_att = [], [], [], [], []\ncand_win = []", 1)
ins = "        cand_att.append(attackers(after, r1, f1, mover_col))"
assert pre.count(ins) == 1
pre = pre.replace(ins, ins + "\n        cand_win.append(win_row(V, f1, lr, cap))", 1)
WIN = '''
def win_row(V, lf, lr, cap_t):
    # gaze8_onehot: seat (sf, sr) shows view square (lf + sf - 3, lr + sr - 3); 64 seats x 12 piece types + captured type 6
    x = np.zeros(64 * 12 + 6, np.float32)
    for (f, rk), (ci, t) in V.items():
        sf, sr = f - lf + 3, rk - lr + 3
        if 0 <= sf < 8 and 0 <= sr < 8:
            x[(sr * 8 + sf) * 12 + ci] = 1.0
    x[64 * 12 + PIECES.index(cap_t)] = 1.0
    return x

'''
pre = pre.replace("# ---- build candidates", WIN + "# ---- build candidates", 1)

sys.argv = ["x", DATA, CONC]
exec(compile(pre, GP, "exec"))
exec(compile(splits, GP, "exec"))

log("reader protocol loaded from gaze_probe.py")
assert len(cand_key) == C == 2582

# ---- feature sets --------------------------------------------------
def center_caps(X):
    X = np.asarray(X, dtype=np.float32).copy()
    for b in range(B):
        g = group[b]
        X[g] -= X[g].mean(0)
    return X

# original v8-style KC rows from DATA
dkeys = json.load(open(os.path.join(DATA, "keys.json"), encoding="utf-8"))["rows"]
dmap = {k: i for i, k in enumerate(dkeys)}
mm = np.memmap(os.path.join(DATA, "kc-cache.f32"), dtype="<f4", mode="r").reshape(-1, COLS)
orig_rows = np.array([dmap[k] for k in cand_key])
KC_ORIG = np.asarray(mm[orig_rows], dtype=np.float32)
log(f"original KC rows {KC_ORIG.shape}")

# gaze KC rows from SP
gk = json.load(open(os.path.join(SP, "gaze_kc_keys.json"), encoding="utf-8"))["rows"]
gmap = {k: i for i, k in enumerate(gk)}
gm = np.fromfile(os.path.join(SP, "gaze_kc.f32"), dtype="<f4").reshape(-1, COLS)
assert gm.shape[0] == len(gk) == 2582
gaze_rows = np.array([gmap[k] for k in cand_key])
KC_GAZE = np.asarray(gm[gaze_rows], dtype=np.float32)
BLANK = np.fromfile(os.path.join(SP, "gaze_kc_blank.f32"), dtype="<f4").reshape(COLS)
log(f"gaze KC rows {KC_GAZE.shape}, blank row loaded")

# gaze eyes dense over the photoreceptor index list
ge = json.load(open(os.path.join(SP, "gaze_eyes.json"), encoding="utf-8"))
gcol = {ix: j for j, ix in enumerate(ge["indices"])}
gitem = {f"{it['board']}|{it['uci']}": it["stim"] for it in ge["items"]}
E_GAZE = np.zeros((C, len(ge["indices"])), np.float32)
for c, k in enumerate(cand_key):
    for ix, cur in gitem[k]:
        E_GAZE[c, gcol[ix]] = cur

GW = np.asarray(cand_win, dtype=np.float32)
log(f"gaze8 window one-hot {GW.shape}, gaze eyes dense {E_GAZE.shape}")
TOPK = 25
dif = KC_GAZE - BLANK[None, :]
order = np.argsort(-dif, axis=1, kind="stable")[:, :TOPK]
GTOP = np.zeros_like(KC_GAZE)
np.put_along_axis(GTOP, order, 1.0, axis=1)
log(f"gaze_kc_topk25: {int(GTOP.sum(1).min())}..{int(GTOP.sum(1).max())} ones per row")

feat = {
    "onehot": OH,
    "gaze8_onehot": GW,
    "gaze_eyes_centred": center_caps(E_GAZE),
    "gaze_kc_centred_caps": center_caps(KC_GAZE),
    "kc_centred_caps": center_caps(KC_ORIG),
    "gaze_kc_topk25": GTOP,
}

outcomes = {"random": exp_rate.copy()}
aucs = {}
for nm, X in feat.items():
    outcomes[nm], oof = run_set(X, nm)
    aucs[nm] = auc(oof, y)
print()

RS = np.random.RandomState(7)
idx = RS.randint(0, B, size=(2000, B))

def ci_of(v):
    m = v[idx].mean(1)
    return np.percentile(m, [2.5, 97.5])

for nm in ["random", "onehot", "gaze8_onehot", "gaze_eyes_centred", "gaze_kc_centred_caps", "kc_centred_caps", "gaze_kc_topk25"]:
    v = outcomes[nm]
    assert not np.isnan(v).any(), nm
    lo, hi = ci_of(v)
    lab = " (expected)" if nm == "random" else ""
    auc_s = "" if nm == "random" else f"; out-of-fold AUC (safe label, {C} items) {aucs[nm]:.4f}"
    print(f"{nm}: mean pick-safe rate {v.mean():.4f}, boards {B}{lab}; 95% bootstrap CI [{lo:.4f}, {hi:.4f}]{auc_s}")
print()
for a, bb in [("gaze_kc_centred_caps", "kc_centred_caps"), ("gaze_kc_centred_caps", "gaze_eyes_centred"), ("gaze_eyes_centred", "gaze8_onehot")]:
    d = outcomes[a] - outcomes[bb]
    lo, hi = ci_of(d)
    print(f"paired {a} minus {bb}: mean {d.mean():+.4f}, 95% CI [{lo:+.4f}, {hi:+.4f}]")
log("all done")
