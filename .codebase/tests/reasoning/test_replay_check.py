import json
import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts" / "reasoning"))
import replay_check as rc  # noqa: E402

BOARDS = ["gA:1", "gB:1", "gC:1"]
MOVES = ["e2e4", "d2d4", "g1f3", "c2c4"]
CATS = ["safe", "unsafe", "quiet", "other"]
SPLIT = {"seed": 2026, "tune_min": 60, "test_min": 480}


def make_record(tmp, K=8, n_cells=40, unknown=False):
    """Tiny reference recorder. Writes raw data and a REC folder with events."""
    data, rec = tmp / "data", tmp / "rec"
    data.mkdir(parents=True)
    (rec / "boards").mkdir(parents=True)
    rng = np.random.default_rng(1)
    rows = ["blank"] + [f"{b}|{m}" for b in BOARDS for m in MOVES]
    kc = rng.normal(size=(len(rows), n_cells)).astype("<f4")
    kc.tofile(data / "kc-cache.f32")
    (data / "keys.json").write_text(json.dumps({"rows": rows}), encoding="utf-8")
    cert_lines, cert = [], {}
    for n, (b, m) in enumerate((b, m) for b in BOARDS for m in MOVES):
        if unknown and n == 5:
            continue  # missing certificate -> unknown outcome, skipped
        c = CATS[n % 4]
        cert[(b, m)] = c
        cert_lines.append(json.dumps({"id": b, "uci": m, "category": c,
                                      "certificateSha256": f"c{n}"}))
    (data / "certificates.jsonl").write_text("\n".join(cert_lines) + "\n", encoding="utf-8")
    (data / "positions.jsonl").write_text("{}\n", encoding="utf-8")
    (data / "exclude.json").write_text("[]", encoding="utf-8")
    KM = rng.normal(size=(n_cells, 32))
    VAL = rng.normal(size=32)
    types = np.array(["X"] * 31 + ["MBON22"])
    np.savez(data / "matrices.npz", KM=KM, VAL=VAL, types=types)

    keep = types != "MBON22"
    Mk = KM[:, keep] > 0
    v = VAL[keep].astype(np.float64)
    games = sorted(BOARDS)  # one board per game
    np.random.default_rng(SPLIT["seed"]).shuffle(games)
    fit = [g for g in games]  # all three stay in the tune family, so all are fit boards
    allc = np.concatenate([kc[1 + 4 * i: 5 + 4 * i].astype(np.float64) for i in range(3)])
    cent = {b: kc[1 + 4 * i: 5 + 4 * i].astype(np.float64) for i, b in enumerate(BOARDS)}
    for b in BOARDS:
        cent[b] = cent[b] - cent[b].mean(0)
    mu = np.concatenate([cent[b] for b in fit]).mean(0)
    sd = np.sqrt(((np.concatenate([cent[b] for b in fit]) - mu) ** 2).mean(0)) + 1e-9
    assert allc.shape[0] == 12

    cells = {}
    for i, b in enumerate(BOARDS):
        D = (cent[b] - mu) / sd
        cells[b] = [sorted(np.argsort(-D[k], kind="stable")[:K].tolist()) for k in range(4)]
        bd = {"board": b, "fen": "", "history": [], "moves": MOVES,
              "rows": [1 + 4 * i + k for k in range(4)], "cells": cells[b],
              "categories": [cert.get((b, m)) for m in MOVES],
              "certificate_sha256": [f"c{4 * i + k}" if (b, m) in cert else None
                                     for k, m in enumerate(MOVES)]}
        (rec / "boards" / f"{b.replace(':', '_')}.json").write_text(json.dumps(bd), encoding="utf-8")

    pins = {k: rc.sha_file(p) for k, p in {
        "kc_cache": data / "kc-cache.f32", "keys": data / "keys.json",
        "certificates": data / "certificates.jsonl", "positions": data / "positions.jsonl",
        "matrices": data / "matrices.npz", "exclude": data / "exclude.json"}.items()}
    pins["stageB86"] = "unused"
    meta = {"seed": 37, "n_lessons": 1, "settings": {"K": K, "ETA": 0.5, "T": 1.0},
            "pins": pins, "data_dir": str(data), "matrices_path": str(data / "matrices.npz"),
            "exclude_path": str(data / "exclude.json"), "fit_boards": fit,
            "lessons": [BOARDS], "fl": [], "split": SPLIT, "keep_types": ["X"]}
    (rec / "meta.json").write_text(json.dumps(meta), encoding="utf-8")

    Ws = (rng.normal(size=(n_cells, 31)) * 0.1).astype(np.float32)
    np.savez(rec / "lesson-0-start.npz", Ws=Ws)
    ws_sha = rc.sha_arr(Ws)
    Wf = np.zeros((n_cells, 31))
    W0 = Ws.astype(np.float64)
    events = []
    for pss in (0, 1):
        g = np.random.Generator(np.random.PCG64(10 + pss))
        for bi, b in enumerate(BOARDS):
            W = W0 + Wf
            H = np.array([np.tanh(W[c].sum(0)) for c in cells[b]])
            s = H @ v
            p = np.exp((s - s.max()) / 1.0)
            p /= p.sum()
            st = g.bit_generator.state
            rb = {"bit_generator": "PCG64", "state": {"state": str(st["state"]["state"]),
                  "inc": str(st["state"]["inc"])}, "has_uint32": st["has_uint32"],
                  "uinteger": st["uinteger"]}
            u = g.random()
            cdf = np.cumsum(p)
            cdf /= cdf[-1]
            j = min(int(np.searchsorted(cdf, u, side="right")), len(p) - 1)
            m = MOVES[j]
            c = cert.get((b, m))
            o = {"safe": 1, "unsafe": -1, "quiet": -1}.get(c, 0)
            if o != 0:
                Wf[cells[b][j]] += 0.5 / K * (o - np.tanh(H[j] @ v)) * v * \
                    (1 - np.abs(H[j])) * Mk[cells[b][j]]
            events.append({"ev": len(events), "lesson": 0, "pass": pss, "t": len(events),
                           "board": b, "board_pos": bi, "j": j, "uci": m,
                           "row": 1 + 4 * bi + j, "top": int(np.argmax(s)),
                           "top_set": [int(i) for i in np.flatnonzero(s == s.max())],
                           "s": s.tolist(), "p": p.tolist(), "rng_before": rb,
                           "ws_sha": ws_sha, "wf_sha": rc.sha_arr(Wf.astype(np.float32)),
                           "o_true": o, "o_used": o, "skipped": int(o == 0),
                           "wf_after_sha": rc.sha_arr(Wf.astype(np.float32))})
    (rec / "events.jsonl").write_text("".join(json.dumps(e) + "\n" for e in events),
                                      encoding="utf-8")
    return rec


def test_clean_passes(tmp_path):
    rep = rc.run_check(make_record(tmp_path))
    assert rep["verdict"] == "pass", rep["failures"][:3]


@pytest.mark.parametrize("kind", list(rc.CORRUPT_CHECK))
def test_corruption_fails(tmp_path, kind):
    rec = make_record(tmp_path / "src")
    dst = tmp_path / kind
    rc.corrupt_copy(rec, dst, kind)
    rep = rc.run_check(dst)
    assert rep["verdict"] == "fail"
    assert not rep["checks"][rc.CORRUPT_CHECK[kind]]["ok"]


def test_exact_tie_is_counted_not_failed(tmp_path):
    # K equal to the cell count makes every move's cell set identical, so scores tie exactly.
    rep = rc.run_check(make_record(tmp_path, K=40))
    assert rep["verdict"] == "pass", rep["failures"][:3]
    assert rep["checks"]["draw"]["n_ties"] > 0


def test_skipped_event_passes(tmp_path):
    rep = rc.run_check(make_record(tmp_path, unknown=True))
    assert rep["verdict"] == "pass", rep["failures"][:3]
    assert rep["checks"]["outcome"]["n_skipped"] >= 1
