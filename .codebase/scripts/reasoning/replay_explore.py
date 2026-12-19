"""Compare two candidate moves in one recorded choice and trace their score gap to cells and memories."""
import glob, hashlib, json, os, sys
import numpy as np

rec, ev = sys.argv[1], int(sys.argv[2])
snap_path = os.path.join(rec, f"snap-{ev}.npz")
if not os.path.exists(snap_path):
    avail = sorted(int(os.path.basename(p)[5:-4]) for p in glob.glob(os.path.join(rec, "snap-*.npz")))
    sys.exit(f"no {snap_path}; snap events available: {avail}")

events = [json.loads(line) for line in open(os.path.join(rec, "events.jsonl"))]
e = next(x for x in events if x["ev"] == ev)
meta = json.load(open(os.path.join(rec, "meta.json")))
mat = np.load(meta["matrices_path"])
types = mat["types"]
keep = types != "MBON22"  # 31 output cells; the snap arrays have this order
v = mat["VAL"][keep].astype(np.float64)
tn = types[keep]
bd = json.load(open(os.path.join(rec, "boards", e["board"].replace(":", "_") + ".json")))
moves, cells_all, cats = bd["moves"], bd["cells"], bd["categories"]
snap = np.load(snap_path)
Ws = snap["Ws"].astype(np.float64)
Wf = snap["Wf_before"].astype(np.float64)
W = Ws + Wf  # float64 so the check sums match the recorded float32 scores

def resolve(arg):
    return int(arg) if arg.isdigit() else moves.index(arg)

a = resolve(sys.argv[3]) if len(sys.argv) > 3 else e["top"]
b = resolve(sys.argv[4]) if len(sys.argv) > 4 else e["j"]

def side(m):
    cells = cells_all[m]
    d = W[cells].sum(0)
    h = np.tanh(d)
    return dict(cells=cells, d=d, h=h, c=h * v, ws=Ws[cells].sum(0), wf=Wf[cells].sum(0))

A, B = side(a), side(b)
out = {"ev": ev, "fen": bd["fen"], "lesson": e["lesson"], "pass": e["pass"], "board": e["board"],
       "chosen_j": e["j"], "A": a, "B": b, "moves": {"A": moves[a], "B": moves[b]}}

print(f"fen {bd['fen']}")
print(f"event {ev} lesson {e['lesson']} pass {e['pass']} board {e['board']} chosen j={e['j']} uci={moves[e['j']]}")
checks = {}
for tag, m, S in (("A", a, A), ("B", b, B)):
    sc = e["s"][m] if m < len(e["s"]) else None
    pc = e["p"][m] if m < len(e["p"]) else None
    tot = float(S["c"].sum())
    print(f"{tag}: idx {m} uci {moves[m]} cat {cats[m]} s {sc} p {pc} chosen {m == e['j']}")
    if sc is not None:
        ok = abs(tot - sc) < 1e-4
        checks[tag] = dict(sum=tot, recorded=sc, ok=bool(ok))
        print(f"  check sum(contrib)={tot:.8f} recorded s={sc:.8f} diff={abs(tot - sc):.2e} {'OK' if ok else 'FAIL'}")
out["checks"] = checks

ca, cb = set(cells_all[a]), set(cells_all[b])
sh, oa, ob = sorted(ca & cb), sorted(ca - cb), sorted(cb - ca)
print(f"cells: shared {len(sh)}, only A {len(oa)}, only B {len(ob)}")
Dsh, Doa, Dob = W[sh].sum(0), W[oa].sum(0), W[ob].sum(0)
out["cells"] = dict(shared=len(sh), only_A=len(oa), only_B=len(ob))

diff = A["c"] - B["c"]
order = np.argsort(-np.abs(diff))[:10]
print("top 10 output cells by |contribA - contribB|; dWs/dWf split the drive difference")
print("k type v hA hB cA cB diff dWs dWf driveA_only driveB_only")
rows = []
for k in order:
    k = int(k)
    row = dict(k=k, type=str(tn[k]), v=float(v[k]), hA=float(A["h"][k]), hB=float(B["h"][k]),
               cA=float(A["c"][k]), cB=float(B["c"][k]), diff=float(diff[k]),
               dWs=float((A["ws"] - B["ws"])[k]), dWf=float((A["wf"] - B["wf"])[k]),
               driveA_only=float(Doa[k]), driveB_only=float(Dob[k]))
    rows.append(row)
    print(f"{k} {row['type']} {row['v']:+.4f} {row['hA']:+.4f} {row['hB']:+.4f} {row['cA']:+.5f} {row['cB']:+.5f} "
          f"{row['diff']:+.5f} {row['dWs']:+.4f} {row['dWf']:+.4f} {row['driveA_only']:+.4f} {row['driveB_only']:+.4f}")
out["top_output_cells"] = rows

eff = []
for m, cs, S in ((a, oa, A), (b, ob, B)):
    g = v * (1 - S["h"] ** 2)  # derivative of tanh times value vector: first-order change in score
    for c in cs:
        eff.append((abs(float(W[c] @ g)), c, "A" if m == a else "B", float(W[c] @ g)))
eff.sort(reverse=True)
print("top 10 only-in-A or only-in-B cells by |W[c] @ (v*(1-h^2))|")
out["top_effect_cells"] = []
for _, c, tag, x in eff[:10]:
    print(f"cell {c} move {tag} effect {x:+.6f}")
    out["top_effect_cells"].append(dict(cell=c, move=tag, effect=x))

path = os.path.join(rec, f"explore-{ev}-{a}-{b}.json")
with open(path, "w") as f:
    json.dump(out, f, indent=1)
print(f"wrote {path} sha256 {hashlib.sha256(open(path, 'rb').read()).hexdigest()}")
