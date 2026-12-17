# Does a sparse threshold on Kenyon-cell responses keep the landing-square signal?
import os, sys
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "curve_probe.py"), encoding="utf-8").read()
src = src[:src.index("RS = np.random.RandomState(7)")]
exec(compile(src, "curve_probe_head", "exec"))
BLANK = np.fromfile(os.path.join(SP, "gaze_kc_blank.f32"), dtype="<f4")
D = KC_GAZE.astype(np.float64) - BLANK
mu, sd = D.mean(0), D.std(0)
live = sd > 1e-9
Z = (D[:, live] - mu[live]) / sd[live]   # label-free per-cell scaling over all items
def topk(Zm, frac, binary):
    k = int(frac * Zm.shape[1]); th = -np.partition(-Zm, k, axis=1)[:, k:k+1]
    return ((Zm > th).astype(np.float32) if binary else np.maximum(Zm - th, 0).astype(np.float32))
Eg = FEAT["gaze_eyes_centred"].astype(np.float64)
Ez = (Eg - Eg.mean(0)) / np.maximum(Eg.std(0), 1e-9)
rng = np.random.RandomState(11)
# random expansion of the eyes: each of 5177 cells sums 7 random photoreceptors (fan-in like real KCs), then the same threshold
W = np.zeros((Ez.shape[1], 5177), np.float32)
for j in range(5177): W[rng.choice(Ez.shape[1], 7, replace=False), j] = 1
R = Ez @ W
NEW = {}
for frac in (0.05, 0.10):
    NEW[f"kc_top{int(frac*100)}_bin"] = center_caps(topk(Z, frac, True))
    NEW[f"kc_top{int(frac*100)}_relu"] = center_caps(topk(Z, frac, False))
    NEW[f"randexp_top{int(frac*100)}_relu"] = center_caps(topk(R, frac, False))
NEW["kc_zscored_linear"] = center_caps(Z.astype(np.float32))
for k, v in NEW.items():
    FEAT[k] = v; LAM[k] = 1e-3
log("live KC " + str(int(live.sum())))
RS = np.random.RandomState(7); idx = RS.randint(0, B, size=(2000, B))
base = {}
for nm in ["gaze_kc_centred_caps", "gaze_eyes_centred"] + list(NEW):
    o, _, _, tr = curve(nm, 1.0); base[nm] = o
    m = o[idx].mean(1)
    print(f"{nm:<24} pick-safe {o.mean():.4f} CI [{np.percentile(m,2.5):.4f}, {np.percentile(m,97.5):.4f}]  train {np.nanmean(tr):.4f}", flush=True)
for nm in NEW:
    d = (base[nm] - base["gaze_kc_centred_caps"])[idx].mean(1)
    print(f"paired {nm} minus gaze_kc_centred_caps: {(base[nm]-base['gaze_kc_centred_caps']).mean():+.4f} CI [{np.percentile(d,2.5):+.4f}, {np.percentile(d,97.5):+.4f}]")
