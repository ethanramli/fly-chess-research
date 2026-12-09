"""Turn one saved memory snapshot (.npz) into one self-contained HTML brain viewer.

Usage:
    python brain_viewer.py SNAPSHOT.npz [--lessons 1,2 | --lessons all] [--out PATH]

The page shows, for chosen boards: the board, every legal move ranked by score,
the Kenyon cells a move switches on, the output-cell contributions, and how the
score changes over the lessons. It needs no internet connection.
"""
import argparse
import json
from pathlib import Path

import numpy as np

LOOKALIKE_MIN = 0.95


def contributions(Wt, idx, v):
    """Per output cell contribution: tanh of the summed weights of the active cells, times the output sign.

    idx may be one move's cell list (K,) or all moves at once (N, K).
    """
    h = np.tanh(Wt[idx].sum(axis=-2))
    return h * v


def move_score(Wt, idx, v):
    return float(contributions(Wt, idx, v).sum())


def choice_chances(scores, T):
    """Softmax of score / T: how often each move would be chosen."""
    z = np.asarray(scores, dtype=np.float64) / T
    z = z - z.max()
    e = np.exp(z)
    return e / e.sum()


def build_timeline(W, W_delay, d):
    """Return (labels, weights, delay_step). Delay is inserted after lesson d when W_delay has rows."""
    nL = W.shape[0] - 1
    steps = [("start", W[0])]
    for s in range(1, d + 1):
        steps.append((f"after lesson {s}", W[s]))
    delay_step = None
    if W_delay.size:
        delay_step = len(steps)
        steps.append(("after delay", W_delay))
    for s in range(d + 1, nL + 1):
        steps.append((f"after lesson {s}", W[s]))
    return [s[0] for s in steps], [s[1] for s in steps], delay_step


def active_matrix(mv_idx, n_kc):
    """(N, n_kc) float32 matrix: 1 where a move switches on a Kenyon cell."""
    N, K = mv_idx.shape
    A = np.zeros((N, n_kc), dtype=np.float32)
    A[np.repeat(np.arange(N), K), mv_idx.ravel()] = 1.0
    return A


def find_lookalikes(mv_board, mv_out, mv_idx, n_kc):
    """For each move with a non-zero outcome, the most similar move on another board with the opposite outcome.

    Returns {move index: (other move index, overlap)}, overlap = shared active cells / K.
    """
    N, K = mv_idx.shape
    A = active_matrix(mv_idx, n_kc)
    found = {}
    for b in np.unique(mv_board):
        mine_all = np.flatnonzero((mv_board == b) & (mv_out != 0))
        if mine_all.size == 0:
            continue
        counts_all = A[mine_all] @ A.T
        for sign in (1.0, -1.0):
            rows = np.flatnonzero(mv_out[mine_all] == sign)
            if rows.size == 0:
                continue
            counts = counts_all[rows].copy()
            counts[:, (mv_board == b) | (mv_out != -sign)] = -1.0
            best = np.argmax(counts, axis=1)
            for r, row in enumerate(rows):
                top = counts[r, best[r]]
                if top < 0:
                    continue
                found[int(mine_all[row])] = (int(best[r]), float(top) / K)
    return found


def pick_lessons(spec, nL):
    if spec == "all":
        return list(range(1, nL + 1))
    shown = sorted({int(x) for x in spec.split(",") if x.strip()})
    bad = [x for x in shown if not 1 <= x <= nL]
    if bad:
        raise SystemExit(f"lesson numbers must be 1 to {nL}: {bad}")
    return shown


def build_data(z, spec):
    W = np.asarray(z["W"], dtype=np.float64)
    W_delay = np.asarray(z["W_delay"], dtype=np.float64)
    d = int(z["delay_after_lesson"])
    T = float(z["T"])
    seed = int(z["seed"])
    lessons = z["lessons"]
    nL, BPL = lessons.shape
    labs = np.asarray(z["labs"]).ravel()
    boards = [str(x) for x in z["boards"]]
    fens = [str(x) for x in z["fen"]]
    mv_board = np.asarray(z["mv_board"])
    mv_uci = [str(x) for x in z["mv_uci"]]
    mv_cat = [str(x) for x in z["mv_cat"]]
    mv_out = np.asarray(z["mv_out"], dtype=np.float64)
    mv_idx = np.asarray(z["mv_idx"])
    v = np.asarray(z["v"], dtype=np.float64)
    types = [str(x) for x in z["types"]]
    n_kc = W.shape[1]

    labels, weights, delay_step = build_timeline(W, W_delay, d)
    A = active_matrix(mv_idx, n_kc)
    C = np.stack([np.tanh(A @ Wt.astype(np.float32)) * v for Wt in weights])  # (steps, moves, n_out)
    S = C.sum(axis=-1)  # (steps, moves)
    looks = find_lookalikes(mv_board, mv_out, mv_idx, n_kc)
    shown = pick_lessons(spec, nL)

    def rec(m):
        return {
            "uci": mv_uci[m],
            "cat": mv_cat[m],
            "out": float(mv_out[m]),
            "idx": [int(i) for i in mv_idx[m]],
            "scores": [round(float(x), 3) for x in S[:, m]],
            "contrib": np.round(C[:, m, :], 3).tolist(),
        }

    out_boards = []
    for j in range(len(boards)):
        lesson = j // BPL + 1
        if lesson not in shown:
            continue
        mids = np.flatnonzero(mv_board == j)
        answer = int(labs[j])
        entry = {
            "id": boards[j],
            "lesson": lesson,
            "fen": fens[j],
            "answer": answer,
            "answer_lost": bool(int(np.argmax(S[-1, mids])) != answer),
            "taught_step": labels.index(f"after lesson {lesson}"),
            "moves": [],
        }
        for m in mids:
            r = rec(int(m))
            r["la"] = None
            if int(m) in looks:
                k, ov = looks[int(m)]
                if ov >= LOOKALIKE_MIN:
                    la = rec(k)
                    la.update({"board": boards[mv_board[k]], "lesson": int(mv_board[k]) // BPL + 1, "overlap": round(ov, 4)})
                    r["la"] = la
            entry["moves"].append(r)
        out_boards.append(entry)

    return {
        "seed": seed,
        "T": T,
        "n_kc": int(n_kc),
        "v": [float(x) for x in v],
        "types": types,
        "steps": labels,
        "delay_step": delay_step,
        "run": {"seed": seed, "lessons": shown, "lessons_total": int(nL)},
        "boards": out_boards,
    }


TEMPLATE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Fly brain viewer</title>
<style>
*{box-sizing:border-box}
body{margin:0;font-family:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;color:#191919;background:#fff}
main{max-width:1400px;margin:0 auto;padding:16px}
h1{font-size:24px;margin:0 0 4px}
.run{color:#666;margin:0 0 4px;font-size:14px}
.note{color:#666;font-size:14px;margin:0 0 12px}
.bar{display:flex;flex-wrap:wrap;gap:16px;align-items:center;padding:10px 0;border-bottom:1px solid #e5e5e5;margin-bottom:16px}
.bar label{font-size:14px}
select{font-size:14px;padding:4px;max-width:100%}
#slider{width:420px;vertical-align:middle}
#stepLabel{font-size:15px;font-weight:600}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.panel{border:1px solid #e5e5e5;border-radius:6px;padding:12px;min-width:0}
.panel h2{font-size:17px;margin:0 0 2px}
.cap{color:#666;font-size:13px;margin:0 0 10px}
.wide{grid-column:1/-1}
.chess{display:flex;align-items:flex-start;gap:4px}
.ranks{display:grid;grid-template-rows:repeat(8,56px);font-size:12px;color:#666;line-height:56px}
.files{display:grid;grid-template-columns:repeat(8,56px);font-size:12px;color:#666;text-align:center}
.squares{display:grid;grid-template-columns:repeat(8,56px)}
.sq{width:56px;height:56px;display:flex;align-items:center;justify-content:center;font-size:40px;line-height:1}
.light{background:#f0d9b5}
.dark{background:#b58863}
.hl{outline:3px solid #257de0;outline-offset:-3px}
table{border-collapse:collapse;width:100%;font-size:14px}
th,td{padding:4px 6px;border-bottom:1px solid #e5e5e5;text-align:left;vertical-align:top}
tr[data-k]{cursor:pointer}
tr.pick{background:#e8f0fd}
.ok{color:#0aac23}
.bad{color:#dc3c3d}
.warn{font-size:12px;color:#191919;margin-top:2px}
.brow{display:grid;grid-template-columns:200px 1fr 64px;align-items:center;height:14px;margin-bottom:2px;font-size:12px;line-height:14px}
.track{position:relative;height:14px}
.zero{position:absolute;left:50%;top:0;bottom:0;width:1px;background:#666}
.pos{position:absolute;left:50%;top:0;height:14px;background:#257de0;border-radius:0 4px 4px 0}
.neg{position:absolute;right:50%;top:0;height:14px;background:#ec4647;border-radius:4px 0 0 4px}
.val{text-align:right;color:#191919}
.pc{font-variant-emoji:text}
.pc.b{color:#191919}
.pc.w{color:#fff;-webkit-text-stroke:1.2px #191919;paint-order:stroke fill;text-shadow:-1px 0 #191919,1px 0 #191919,0 -1px #191919,0 1px #191919}
#tip{position:absolute;display:none;background:#fff;border:1px solid #c9c9c9;font-size:12px;padding:4px 6px;pointer-events:none}
#chart{width:100%;display:block;cursor:crosshair}
@media (max-width:1100px){.grid{grid-template-columns:1fr}}
</style>
</head>
<body>
<main>
<header>
<h1>Fly brain viewer</h1>
<p class="run" id="run"></p>
<p class="note">This shows cell activity and stored connections, not thoughts. A pattern means something only if it predicts choices on new boards.</p>
</header>
<div class="bar">
<label>Board <select id="boardSel"></select></label>
<label>Timeline <input type="range" id="slider" min="0" value="0"></label>
<span id="stepLabel"></span>
</div>
<div class="grid">
<section class="panel">
<h2>The board</h2>
<p class="cap">The position the fly is choosing from. The outlined squares are the start and end of the selected move.</p>
<div id="boardBox"></div>
</section>
<section class="panel">
<h2>Why it picked</h2>
<p class="cap">All legal moves, best score first. Chance is how often the fly would pick the move.</p>
<div id="tableBox"></div>
</section>
<section class="panel">
<h2>What it sees</h2>
<p class="cap">Each square is one Kenyon cell. Lit squares are the cells this move switches on.</p>
<label style="font-size:14px">Compare with <select id="cmpSel"></select></label>
<div id="gridBox" style="margin-top:8px"></div>
<p id="legend" style="font-size:14px"></p>
</section>
<section class="panel">
<h2>What it remembers</h2>
<p class="cap">Each bar is one output cell. Right pushes the fly toward this move; left pushes it away.</p>
<div id="barBox"></div>
</section>
<section class="panel wide">
<h2>Over time</h2>
<p class="cap">The move's score after each lesson. A drop means the memory is losing it.</p>
<div id="chartBox" style="position:relative">
<canvas id="chart" height="280"></canvas>
<div id="tip"></div>
</div>
<p style="font-size:13px;color:#666">Thin grey: every other move on the board. Solid blue: this move. Dashed black: the learned answer. Dashed vertical lines: taught here and delay.</p>
</section>
</div>
</main>
<script>
const DATA = __DATA__;
const D = DATA;
const SOLID = {K:"♚",Q:"♛",R:"♜",B:"♝",N:"♞",P:"♟"};
const PIECES = {};
for (const k in SOLID) { PIECES[k.toUpperCase()] = SOLID[k] + "︎"; PIECES[k.toLowerCase()] = SOLID[k] + "︎"; }
const CATS = {safe:"✓ safe", unsafe:"✗ unsafe", quiet:"✗ quiet"};
const $ = id => document.getElementById(id);
const esc = s => String(s).replace(/[&<>"]/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;","\"":"&quot;"})[c]);
const catText = c => CATS[c] || "– unrated";
const catCls = c => c === "safe" ? "ok" : (CATS[c] ? "bad" : "");
const short = lab => lab === "start" ? "start" : (lab === "after delay" ? "delay" : lab.match(/\d+/)[0]);
let bi = 0, t = D.steps.length - 1, sel = 0, cmpChoice = null, hov = null;
const cur = () => D.boards[bi];

function rank(b) {
  return b.moves.map((_, k) => k).sort((x, y) => (b.moves[y].scores[t] - b.moves[x].scores[t]) || (x - y));
}
function chances(b) {
  const z = b.moves.map(m => m.scores[t] / D.T);
  const mx = Math.max(...z);
  const e = z.map(x => Math.exp(x - mx));
  const s = e.reduce((a, c) => a + c, 0);
  return e.map(x => x / s);
}
function cmpValue(b) {
  if (cmpChoice !== null) return cmpChoice;
  if (b.moves[sel].la) return "la";
  if (sel !== b.answer) return "m" + b.answer;
  const others = rank(b).filter(k => k !== sel);
  return "m" + (others.length ? others[0] : sel);
}
function cmpTarget(b, v) { return v === "la" ? b.moves[sel].la : b.moves[+v.slice(1)]; }

function renderBoard(b, m) {
  const box = $("boardBox");
  if (!b.fen) { box.innerHTML = `<p>No saved position for this board. Board id: ${esc(b.id)}.</p>`; return; }
  const parts = b.fen.split(" ");
  const rows = parts[0].split("/");
  const from = m.uci.slice(0, 2), to = m.uci.slice(2, 4);
  let sq = "";
  rows.forEach((row, r) => {
    const cells = [];
    for (const ch of row) {
      if (/\d/.test(ch)) { for (let i = 0; i < +ch; i++) cells.push(""); }
      else cells.push(ch);
    }
    cells.forEach((p, c) => {
      const name = "abcdefgh"[c] + (8 - r);
      const cls = "sq " + ((r + c) % 2 === 0 ? "light" : "dark") + (name === from || name === to ? " hl" : "");
      const side = p && p === p.toUpperCase() ? "w" : "b";
      sq += `<div class="${cls}"><span class="pc ${side}">${PIECES[p] || ""}</span></div>`;
    });
  });
  const files = "abcdefgh".split("").map(f => `<div>${f}</div>`).join("");
  const ranks = [8, 7, 6, 5, 4, 3, 2, 1].map(n => `<div>${n}</div>`).join("");
  box.innerHTML = `<div class="chess"><div class="ranks">${ranks}</div><div><div class="squares">${sq}</div><div class="files">${files}</div></div></div>` +
    `<p>${parts[1] === "w" ? "White" : "Black"} to move. Board id ${esc(b.id)}.</p>`;
}

function renderTable(b) {
  const p = chances(b);
  let h = '<div style="max-height:380px;overflow:auto"><table><tr><th>rank</th><th>move</th><th>result</th><th>score</th><th>chance</th><th>answer</th></tr>';
  rank(b).forEach((k, i) => {
    const x = b.moves[k];
    let note = "";
    if (x.la) {
      const l = x.la, pct = Math.round(l.overlap * 100);
      const kind = l.overlap >= 1 ? "" : "look-alike: ";
      note = `<div class="warn">⚠ ${kind}${pct}% same input as ${esc(l.uci)} on board ${esc(l.board)} (lesson ${l.lesson}, ${esc(l.cat || "unrated")})</div>`;
    }
    h += `<tr data-k="${k}" class="${k === sel ? "pick" : ""}"><td>${i + 1}</td><td>${esc(x.uci)}${note}</td>` +
      `<td class="${catCls(x.cat)}">${catText(x.cat)}</td><td>${x.scores[t].toFixed(2)}</td>` +
      `<td>${(p[k] * 100).toFixed(1)}%</td><td>${k === b.answer ? "★" : ""}</td></tr>`;
  });
  $("tableBox").innerHTML = h + "</table></div>";
}

function renderGrid(m, tg) {
  const n = D.n_kc, side = Math.ceil(Math.sqrt(n));
  const cs = Math.max(4, Math.min(28, Math.floor(420 / side) - 1)), step = cs + 1;
  const S = new Set(m.idx), C = new Set(tg.idx);
  const cv = document.createElement("canvas");
  cv.width = side * step; cv.height = side * step;
  cv.style.maxWidth = "100%";
  const g = cv.getContext("2d");
  for (let i = 0; i < n; i++) {
    const a = S.has(i), c = C.has(i);
    g.fillStyle = a && c ? "#6a4ce2" : a ? "#257de0" : c ? "#f47230" : "#efefef";
    g.fillRect((i % side) * step, Math.floor(i / side) * step, cs, cs);
  }
  const both = [...S].filter(i => C.has(i)).length;
  $("gridBox").replaceChildren(cv);
  const sw = (c) => `<span style="display:inline-block;width:10px;height:10px;background:${c};margin:0 4px 0 10px;vertical-align:middle"></span>`;
  $("legend").innerHTML = `${sw("#257de0")}only this move ${S.size - both}${sw("#f47230")}only compared move ${C.size - both}${sw("#6a4ce2")}both ${both} (${Math.round(100 * both / Math.max(1, S.size))}% the same)`;
}

function renderBars(m) {
  const c = m.contrib[t];
  const order = c.map((_, i) => i).sort((a, b) => (Math.abs(c[b]) - Math.abs(c[a])) || (a - b));
  const maxAbs = Math.max(1e-9, ...c.map(x => Math.abs(x)));
  let h = "";
  order.slice(0, 15).forEach(i => {
    const val = c[i], kind = D.v[i] > 0 ? "approach" : "avoid", name = D.types[i];
    const w = (Math.abs(val) / maxAbs * 50).toFixed(2);
    const bar = val >= 0 ? `<div class="pos" style="width:${w}%"></div>` : `<div class="neg" style="width:${w}%"></div>`;
    h += `<div class="brow" title="${esc(name)}: ${kind}, ${val.toFixed(3)}"><span>${esc(name)} · ${kind}</span>` +
      `<div class="track"><div class="zero"></div>${bar}</div><span class="val">${val >= 0 ? "+" : ""}${val.toFixed(3)}</span></div>`;
  });
  const total = c.reduce((a, x) => a + x, 0);
  if (order.length > 15) h += `<p class="cap">+${order.length - 15} smaller</p>`;
  h += `<p><b>score = sum of bars = ${total.toFixed(3)}</b></p>`;
  $("barBox").innerHTML = h;
}

function renderChart(b, hover) {
  const cv = $("chart");
  const W = cv.parentElement.clientWidth, H = 280;
  cv.width = W; cv.height = H;
  const g = cv.getContext("2d");
  g.clearRect(0, 0, W, H);
  g.font = "12px system-ui, sans-serif";
  const L = 64, R = 20, Tp = 16, Bt = 44, pw = W - L - R, ph = H - Tp - Bt, N = D.steps.length;
  const m = b.moves[sel], ans = b.moves[b.answer];
  let lo = Infinity, hi = -Infinity;
  b.moves.forEach(x => x.scores.forEach(s => { lo = Math.min(lo, s); hi = Math.max(hi, s); }));
  if (hi - lo < 1e-9) hi = lo + 1;
  const pad = (hi - lo) * 0.05; lo -= pad; hi += pad;
  const X = i => L + (N > 1 ? i * pw / (N - 1) : 0);
  const Y = s => Tp + (hi - s) / (hi - lo) * ph;

  g.strokeStyle = "#e5e5e5"; g.lineWidth = 1; g.fillStyle = "#666";
  const span = hi - lo, unit = Math.pow(10, Math.floor(Math.log10(span / 5)));
  const stepV = [1, 2, 5, 10].map(f => f * unit).find(s => span / s <= 6) || unit * 10;
  const decimals = Math.max(0, -Math.floor(Math.log10(stepV)));
  g.textAlign = "right";
  for (let s = Math.ceil(lo / stepV) * stepV; s <= hi; s += stepV) {
    const y = Y(s);
    g.beginPath(); g.moveTo(L, y); g.lineTo(L + pw, y); g.stroke();
    g.fillText(s.toFixed(decimals), L - 6, y + 4);
  }
  g.save(); g.translate(12, Tp + ph / 2); g.rotate(-Math.PI / 2); g.textAlign = "center";
  g.fillText("score", 0, 0); g.restore();
  const every = Math.ceil(N / 15);
  g.textAlign = "center";
  D.steps.forEach((lab, i) => { if (i % every === 0) g.fillText(short(lab), X(i), H - Bt + 16); });
  g.textAlign = "right"; g.fillText("lesson", L + pw, H - 8); g.textAlign = "left";

  const vline = (i, dash, color) => {
    g.save(); g.strokeStyle = color; g.lineWidth = 1; g.setLineDash(dash);
    g.beginPath(); g.moveTo(X(i), Tp); g.lineTo(X(i), Tp + ph); g.stroke(); g.restore();
  };
  const line = (arr, color, w, dash) => {
    g.save(); g.beginPath();
    arr.forEach((s, i) => { if (i) g.lineTo(X(i), Y(s)); else g.moveTo(X(i), Y(s)); });
    g.strokeStyle = color; g.lineWidth = w; g.setLineDash(dash || []); g.stroke(); g.restore();
  };
  g.textAlign = "center";
  vline(b.taught_step, [3, 3], "#999"); g.fillStyle = "#666"; g.fillText("taught here", X(b.taught_step), 12);
  if (D.delay_step !== null) { vline(D.delay_step, [3, 3], "#999"); g.fillText("delay", X(D.delay_step), 12); }
  g.textAlign = "left";

  b.moves.forEach((x, k) => { if (k !== sel && k !== b.answer) line(x.scores, "#c9c9c9", 1); });
  line(m.scores, "#257de0", 2);
  line(ans.scores, "#191919", 2, [6, 4]);
  vline(t, [], "#666");

  const tip = $("tip");
  if (hover === null) { tip.style.display = "none"; return; }
  vline(hover, [2, 2], "#257de0");
  tip.style.display = "block";
  tip.style.left = (X(hover) + 10) + "px";
  tip.style.top = "24px";
  tip.textContent = `${D.steps[hover]} · this move ${m.scores[hover].toFixed(2)} · learned answer ${ans.scores[hover].toFixed(2)}`;
}

function stepAt(cv, e) {
  const r = cv.getBoundingClientRect();
  const f = (e.clientX - r.left - 64) / (cv.width - 84);
  return Math.max(0, Math.min(D.steps.length - 1, Math.round(f * (D.steps.length - 1))));
}

function renderAll() {
  const b = cur(), m = b.moves[sel];
  const cv = cmpValue(b);
  $("cmpSel").value = cv;
  $("slider").value = t;
  $("stepLabel").textContent = D.steps[t];
  renderBoard(b, m);
  renderTable(b);
  renderGrid(m, cmpTarget(b, cv));
  renderBars(m);
  renderChart(b, hov);
}

function update() {
  const b = cur(), m = b.moves[sel];
  $("cmpSel").innerHTML = b.moves.map((x, k) => `<option value="m${k}">${esc(x.uci)}${k === b.answer ? " (learned answer)" : ""}${k === sel ? " (selected)" : ""}</option>`).join("") +
    (m.la ? `<option value="la">${esc(m.la.uci)} on board ${esc(m.la.board)} (look-alike)</option>` : "");
  renderAll();
}

$("run").textContent = `Seed ${D.run.seed} · lessons shown: ${D.run.lessons.join(", ")} (of ${D.run.lessons_total})`;
$("boardSel").innerHTML = D.boards.map((b, i) => `<option value="${i}">lesson ${b.lesson} · ${esc(b.id)}${b.answer_lost ? " · answer lost" : ""}</option>`).join("");
$("slider").max = D.steps.length - 1;
$("boardSel").addEventListener("change", e => { bi = +e.target.value; sel = cur().answer; cmpChoice = null; hov = null; update(); });
$("slider").addEventListener("input", e => { t = +e.target.value; renderAll(); });
$("cmpSel").addEventListener("change", e => { cmpChoice = e.target.value; renderAll(); });
$("tableBox").addEventListener("click", e => {
  const tr = e.target.closest("tr[data-k]");
  if (!tr) return;
  sel = +tr.dataset.k; cmpChoice = null; update();
});
const chart = $("chart");
chart.addEventListener("mousemove", e => { hov = stepAt(chart, e); renderChart(cur(), hov); });
chart.addEventListener("mouseleave", () => { hov = null; renderChart(cur(), null); });
chart.addEventListener("click", e => { t = stepAt(chart, e); hov = null; renderAll(); });
window.addEventListener("resize", renderAll);

sel = cur().answer;
update();
</script>
</body>
</html>
"""


def main(argv=None):
    ap = argparse.ArgumentParser(description="Make one HTML brain viewer from a memory snapshot.")
    ap.add_argument("snapshot", help="snapshot .npz file")
    ap.add_argument("--lessons", default="1", help="lesson numbers to show, e.g. 1,2 or all (default 1)")
    ap.add_argument("--out", help="output HTML path (default: snapshot name + -viewer.html)")
    a = ap.parse_args(argv)
    src = Path(a.snapshot)
    out = Path(a.out) if a.out else src.with_name(src.stem + "-viewer.html")
    with np.load(src, allow_pickle=False) as z:
        data = build_data(z, a.lessons)
    payload = json.dumps(data, separators=(",", ":"), ensure_ascii=False).replace("</", "<\\/")
    out.write_text(TEMPLATE.replace("__DATA__", payload), encoding="utf-8")
    print(f"Wrote {out} ({out.stat().st_size / 1e6:.2f} MB)")
    return out


if __name__ == "__main__":
    main()
