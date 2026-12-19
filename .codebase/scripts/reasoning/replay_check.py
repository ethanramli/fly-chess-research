"""Independent replay checker for one recorded chess choice.

Rebuilds split, cells, scores, draws, outcomes and memory from the raw data
files and compares them with the record. Writes REC/check.json.
"""
import argparse
import hashlib
import json
import os
import shutil
import sys
from pathlib import Path

import numpy as np

TOL = 1e-4    # scores, probabilities, draw boundary distance
TOL_W = 1e-5  # memory snapshots
CHECKS = ["pins", "split", "cells", "memory", "scores", "draw", "rng", "outcome", "snap"]
OUT = {"safe": 1, "unsafe": -1, "quiet": -1}  # any other category is unknown (0, skipped)
CORRUPT_CHECK = {"score": "scores", "choice": "draw", "cell": "cells",
                 "rng": "rng", "memory": "memory", "outcome": "outcome"}


def sha_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def sha_arr(a):
    return hashlib.sha256(np.ascontiguousarray(a).tobytes()).hexdigest()


def st_key(st):
    s = st["state"]
    return (int(s["state"]), int(s["inc"]), int(st["has_uint32"]), int(st["uinteger"]))


def st_dict(st):
    # The record stores the 128-bit state as strings; numpy needs ints.
    s = st["state"]
    return {"bit_generator": "PCG64", "state": {"state": int(s["state"]), "inc": int(s["inc"])},
            "has_uint32": int(st["has_uint32"]), "uinteger": int(st["uinteger"])}


def split_fit(rows, split):
    games = {}
    for b in dict.fromkeys(r.split("|")[0] for r in rows[1:]):
        games.setdefault(b.split(":")[0], []).append(b)
    names = sorted(games)
    np.random.default_rng(split["seed"]).shuffle(names)
    tune = test = 0
    fit = []
    for g in names:
        bs = games[g]
        if tune < split["tune_min"]:
            tune += len(bs)
        elif test < split["test_min"]:
            test += len(bs)
            continue
        fit += bs
    return fit


def run_check(rec):
    rec = Path(rec)
    meta = json.loads((rec / "meta.json").read_text(encoding="utf-8"))
    S = meta["settings"]
    K, ETA, T = S.get("K", 256), S["ETA"], S.get("T", 1.0)
    data = Path(meta["data_dir"])
    rep = {"verdict": "pass", "checks": {c: {"ok": True} for c in CHECKS}, "failures": []}
    ck = rep["checks"]

    def fail(check, ev, field, recorded, rebuilt):
        ck[check]["ok"] = False
        rep["failures"].append({"check": check, "ev": ev, "field": field,
                                "recorded": recorded, "rebuilt": rebuilt})

    def add(check, key, n=1):
        ck[check][key] = ck[check].get(key, 0) + n

    def mx(check, key, val):
        ck[check][key] = max(ck[check].get(key, 0.0), val)

    # stageB86 is the code pin; this checker deliberately never reads that file.
    files = {"kc_cache": data / "kc-cache.f32", "keys": data / "keys.json",
             "certificates": data / "certificates.jsonl", "positions": data / "positions.jsonl",
             "matrices": Path(meta["matrices_path"]), "exclude": Path(meta["exclude_path"])}
    for k, p in files.items():
        got = sha_file(p) if p.exists() else None
        if got != meta["pins"][k]:
            fail("pins", None, k, meta["pins"][k], got)

    keys_rows = json.loads((data / "keys.json").read_text(encoding="utf-8"))["rows"]
    kc_path = files["kc_cache"]
    # Cell count comes from the file size, so a wrong matrix shape cannot hide here.
    n_cells = os.path.getsize(kc_path) // (4 * len(keys_rows))
    kc = np.memmap(kc_path, dtype="<f4", mode="r", shape=(len(keys_rows), n_cells))
    mat = np.load(meta["matrices_path"])
    KM = mat["KM"]
    keep = mat["types"] != "MBON22"
    Mk = KM[:, keep] > 0
    v = mat["VAL"][keep].astype(np.float64)

    cert = {}
    for line in (data / "certificates.jsonl").read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        r = json.loads(line)
        if "uci" in r:
            cert[(r["id"], r["uci"])] = (r["category"], r["certificateSha256"])

    fit = split_fit(keys_rows, meta["split"])
    if fit != meta["fit_boards"]:
        fail("split", None, "fit_boards", meta["fit_boards"], fit)

    boards = {}
    for p in sorted((rec / "boards").glob("*.json")):
        b = json.loads(p.read_text(encoding="utf-8"))
        boards[b["board"]] = b

    # Fit boards are mostly absent from the record, so their rows come from keys.json.
    rows_of = {}
    for i, k in enumerate(keys_rows[1:], 1):
        rows_of.setdefault(k.split("|")[0], []).append(i)

    def centred(b):
        c = kc[b["rows"] if isinstance(b, dict) else rows_of[b]].astype(np.float64)
        return c - c.mean(0)

    # Centring and scaling use only the fit boards, as the recorder does.
    n_rows, tot = 0, np.zeros(n_cells)
    for bid in fit:
        c = centred(bid)
        tot += c.sum(0)
        n_rows += len(c)
    mu = tot / n_rows
    ss = np.zeros(n_cells)
    for bid in fit:
        ss += ((centred(bid) - mu) ** 2).sum(0)
    sd = np.sqrt(ss / n_rows) + 1e-9

    for bid, b in boards.items():
        D = (centred(b) - mu) / sd
        for i, uci in enumerate(b["moves"]):
            add("cells", "n_moves")
            key = f"{bid}|{uci}"
            if keys_rows[b["rows"][i]] != key:
                fail("cells", None, f"keys {bid}[{i}]", keys_rows[b["rows"][i]], key)
            cat, csha = cert.get((bid, uci), (None, None))
            if b["categories"][i] != cat:
                fail("cells", None, f"category {bid}[{i}]", b["categories"][i], cat)
            if b["certificate_sha256"][i] != csha:
                fail("cells", None, f"certificate {bid}[{i}]", b["certificate_sha256"][i], csha)
            d = D[i]
            sv = np.sort(d)[::-1]
            got = sorted(b["cells"][i])
            top = sorted(np.argsort(-d, kind="stable")[:K].tolist())
            if K < len(sv) and sv[K - 1] == sv[K]:
                # Cut falls on a tie: accept any K cells above the threshold plus tied cells.
                add("cells", "boundary_ties")
                thr = sv[K - 1]
                ok = (len(set(got)) == K and bool(np.all(d[got] >= thr))
                      and set(np.flatnonzero(d > thr).tolist()) <= set(got))
            else:
                ok = got == top
            if not ok:
                fail("cells", None, f"cells {bid}[{i}]", got, top)

    events = [json.loads(line) for line in (rec / "events.jsonl").read_text(encoding="utf-8").splitlines()
              if line.strip()]
    by_lesson = {}
    for e in events:
        by_lesson.setdefault(e["lesson"], []).append(e)

    for L, evs in by_lesson.items():
        Ws = np.load(rec / f"lesson-{L}-start.npz")["Ws"]
        wsh = sha_arr(Ws)
        Ws64 = Ws.astype(np.float64)
        Wf = np.zeros_like(Ws64)
        prev, prev_key = None, None
        for e in evs:
            ev = e["ev"]
            add("memory", "n_events")
            if wsh != e["ws_sha"]:
                fail("memory", ev, "ws_sha", e["ws_sha"], wsh)

            # The generator carries over only inside one pass of one lesson.
            key = (L, e["pass"])
            if key != prev_key:
                prev = None
            if prev is not None and st_key(e["rng_before"]) != prev:
                fail("rng", ev, "rng_before", list(st_key(e["rng_before"])), list(prev))
            prev_key = key

            b = boards[e["board"]]
            cells = [np.asarray(c) for c in b["cells"]]
            W = Ws64 + Wf
            H = np.array([np.tanh(W[c].sum(0)) for c in cells])
            s = H @ v
            rs = np.asarray(e["s"], dtype=np.float64)
            dS = float(np.abs(s - rs).max())
            mx("scores", "max_abs_s", dS)
            if dS > TOL:
                fail("scores", ev, "s", rs.tolist(), s.tolist())
            p = np.exp((s - s.max()) / T)
            p /= p.sum()
            rp = np.asarray(e["p"], dtype=np.float64)
            dP = float(np.abs(p - rp).max())
            mx("scores", "max_abs_p", dP)
            if dP > TOL:
                fail("scores", ev, "p", rp.tolist(), p.tolist())

            ts = e["top_set"]
            if any(s.max() - s[i] > TOL for i in ts):
                fail("draw", ev, "top_set", ts, s.tolist())
            if len(ts) > 1:
                add("draw", "n_ties")
            j = e["j"]
            if j not in ts:
                add("draw", "n_below_top")

            g = np.random.Generator(np.random.PCG64())
            g.bit_generator.state = st_dict(e["rng_before"])
            u = g.random()
            prev = st_key(g.bit_generator.state)
            cdf = np.cumsum(p)
            cdf /= cdf[-1]
            jj = int(np.searchsorted(cdf, u, side="right"))
            if np.abs(cdf - u).min() <= TOL:
                add("draw", "near_boundary")
            elif jj != j:
                fail("draw", ev, "j", j, jj)
            if e["row"] != b["rows"][j] or e["uci"] != b["moves"][j]:
                fail("draw", ev, "row/uci", [e["row"], e["uci"]], [b["rows"][j], b["moves"][j]])

            o = OUT.get(cert.get((e["board"], e["uci"]), (None, None))[0], 0)
            for f in ("o_true", "o_used"):
                if e[f] != o:
                    fail("outcome", ev, f, e[f], o)
            skipped = o == 0
            if bool(e["skipped"]) != skipped:
                fail("outcome", ev, "skipped", e["skipped"], int(skipped))
            if skipped:
                add("outcome", "n_skipped")

            before = Wf.copy()
            if not skipped:
                a = cells[j]
                Wf[a] += ETA / K * (o - np.tanh(H[j] @ v)) * v * (1 - np.abs(H[j])) * Mk[a]

            sp = rec / f"snap-{ev}.npz"
            if sp.exists():
                z = np.load(sp)
                add("snap", "n_snap")
                for name, got, want, tol in (("Wf_before", before, z["Wf_before"], TOL_W),
                                             ("Wf_after", Wf, z["Wf_after"], TOL_W),
                                             ("s", s, z["s"], TOL)):
                    diff = float(np.abs(np.asarray(got, dtype=np.float64) - want).max())
                    mx("snap", "max_abs_w" if name != "s" else "max_abs_s", diff)
                    if diff > tol:
                        fail("snap", ev, name, f"max_abs {diff:.3g}", f"tol {tol}")

    rep["verdict"] = "pass" if all(c["ok"] for c in ck.values()) else "fail"
    rep["failures"] = rep["failures"][:20]
    (rec / "check.json").write_text(json.dumps(rep, indent=1, default=str), encoding="utf-8")
    return rep


def corrupt_copy(src, dst, kind):
    shutil.copytree(src, dst)
    dst = Path(dst)
    meta = json.loads((dst / "meta.json").read_text(encoding="utf-8"))
    ev_path = dst / "events.jsonl"
    evs = [json.loads(line) for line in ev_path.read_text(encoding="utf-8").splitlines() if line.strip()]
    if kind == "score":
        evs[0]["s"][0] += 0.01
    elif kind == "choice":
        evs[0]["j"] = (evs[0]["j"] + 1) % len(evs[0]["s"])
    elif kind == "rng":
        st = evs[1]["rng_before"]["state"]
        st["state"] = str(int(st["state"]) + 1)
    elif kind == "outcome":
        next(e for e in evs if not e["skipped"])["o_used"] *= -1
    elif kind == "memory":
        p = dst / "lesson-0-start.npz"
        Ws = np.load(p)["Ws"].copy()
        Ws[0, np.flatnonzero(Ws[0])[0]] += 0.001
        np.savez(p, Ws=Ws)
    elif kind == "cell":
        p = sorted((dst / "boards").glob("*.json"))[0]
        b = json.loads(p.read_text(encoding="utf-8"))
        n = np.load(meta["matrices_path"])["KM"].shape[0]
        new = next(i for i in range(n) if i not in b["cells"][0])
        b["cells"][0] = sorted([new] + b["cells"][0][1:])
        p.write_text(json.dumps(b), encoding="utf-8")
    ev_path.write_text("".join(json.dumps(e) + "\n" for e in evs), encoding="utf-8")


def corrupt_all(rec, out):
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    bad = 0
    for kind, want in CORRUPT_CHECK.items():
        dst = out / kind
        if dst.exists():
            shutil.rmtree(dst)
        corrupt_copy(rec, dst, kind)
        rep = run_check(dst)
        caught = rep["verdict"] == "fail" and not rep["checks"][want]["ok"]
        bad += not caught
        first = rep["failures"][0]["check"] if rep["failures"] else "-"
        print(f"{kind:8} {rep['verdict']:5} expect {want:8} {'caught' if caught else 'MISSED'} first={first}")
    return 1 if bad else 0


def print_report(rep):
    for name in CHECKS:
        c = rep["checks"][name]
        extra = " ".join(f"{k}={v:.3g}" if isinstance(v, float) else f"{k}={v}"
                         for k, v in c.items() if k != "ok")
        print(f"{name:8} {'ok' if c['ok'] else 'FAIL':4} {extra}")
    print(f"verdict {rep['verdict']}")


def main(argv=None):
    ap = argparse.ArgumentParser(description="Rebuild one recorded chess choice from raw data.")
    ap.add_argument("rec")
    ap.add_argument("--corrupt-all", metavar="OUTDIR")
    a = ap.parse_args(argv)
    if a.corrupt_all:
        return corrupt_all(a.rec, a.corrupt_all)
    rep = run_check(a.rec)
    print_report(rep)
    return 0 if rep["verdict"] == "pass" else 1


if __name__ == "__main__":
    sys.exit(main())
