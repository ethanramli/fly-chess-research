#!/usr/bin/env python3
"""Grade a sparse-consolidating-memory stage (A or B).

Usage: python grade_sparse_memory.py --stage A|B DIR

DIR holds subfolders seed{N}-{arm}/summary.json. Seed 0 is ignored.
Writes the same result as JSON to DIR/grade.json. Always exits 0.
"""
import argparse
import glob
import json
import os
import re

REQUIRED = ["full", "off", "swap", "shuf", "single"]
OPTIONAL = ["dense", "nope"]
SEEDS = {"A": [1, 2, 3, 4, 5], "B": [1, 2, 3]}


def mean(xs):
    # round to 9 places so float noise (0.04999...) does not flip a <= 0.05 check
    return round(sum(xs) / len(xs), 9)


def rr(x):
    return None if x is None else round(x, 3)


def load_runs(d):
    runs = {}
    for p in glob.glob(os.path.join(d, "seed*-*", "summary.json")):
        m = re.match(r"seed(\d+)-(\w+)$", os.path.basename(os.path.dirname(p)))
        if not m or int(m.group(1)) == 0:
            continue
        try:
            with open(p, encoding="utf-8") as f:
                runs[(int(m.group(1)), m.group(2))] = json.load(f)
        except (OSError, ValueError) as e:
            print("WARN: cannot read %s: %s" % (p, e))
    return runs


def lesson_means(rs, key):
    n = min(len(r[key]) for r in rs)
    return [mean([r[key][i] for r in rs]) for i in range(n)]


def first_len(rs):
    return min(len(r["after1"]) for r in rs)


def drop_means(rs, later, l1):
    # per lesson i < l1: mean over runs of acq[i] - later[i]
    return [mean([r["acq"][i] - r[later][i] for r in rs]) for i in range(l1)]


def worst(vals, fn):
    return fn(range(len(vals)), key=lambda i: vals[i])


def row(rule, measured, threshold, worst_i, result):
    return {"rule": rule, "measured": rr(measured), "threshold": threshold,
            "worst_lesson": worst_i, "result": result}


def pf(ok, incomplete):
    if incomplete:
        return "FAIL (incomplete)"
    return "PASS" if ok else "FAIL"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--stage", required=True, choices=["A", "B"])
    ap.add_argument("dir")
    a = ap.parse_args()
    stage = a.stage
    seeds = SEEDS[stage]
    runs = load_runs(a.dir)
    by_arm = {arm: {s: runs[(s, arm)] for s in seeds if (s, arm) in runs}
              for arm in REQUIRED + OPTIONAL}
    missing = ["seed%d-%s" % (s, arm) for arm in REQUIRED for s in seeds
               if s not in by_arm[arm]]
    inc = bool(missing)
    if inc:
        print("WARN: incomplete. Missing required summaries: " + ", ".join(missing))

    full = list(by_arm["full"].values())
    off = list(by_arm["off"].values())
    single = list(by_arm["single"].values())
    rules = []
    extras = {}
    shuf_margin = 0.05 if stage == "A" else 0.10

    # Learning
    if full:
        fa = lesson_means(full, "acq")
        if stage == "A":
            rules.append(row("Learning: full acq every lesson >= 0.90",
                             min(fa), ">= 0.90", worst(fa, min),
                             pf(min(fa) >= 0.90, inc)))
        else:
            rules.append(row("Learning B: full acq every lesson >= 0.60",
                             min(fa), ">= 0.60", worst(fa, min),
                             pf(min(fa) >= 0.60, inc)))
            if off:
                oa = lesson_means(off, "acq")
                n = min(len(fa), len(oa))
                diff = [fa[i] - oa[i] for i in range(n)]
                rules.append(row("Learning B: full acq - off acq every lesson >= 0.40",
                                 min(diff), ">= 0.40", worst(diff, min),
                                 pf(min(diff) >= 0.40, inc)))
            else:
                rules.append(row("Learning B: full - off", None, ">= 0.40", None,
                                 "FAIL (incomplete)"))
    else:
        rules.append(row("Learning", None, "-", None, "FAIL (incomplete)"))

    # Test 1 (after1)
    if full:
        l1 = first_len(full)
        d1 = drop_means(full, "after1", l1)
        mx, mn = max(d1), mean(d1)
        rules.append(row("Test 1: full after1 drop every lesson <= 0.10",
                         mx, "<= 0.10", worst(d1, max), pf(mx <= 0.10, inc)))
        rules.append(row("Test 1: full after1 mean drop <= 0.05",
                         mn, "<= 0.05", None, pf(mn <= 0.05, inc)))
    else:
        rules.append(row("Test 1", None, "-", None, "FAIL (incomplete)"))
        rules.append(row("Test 1 mean", None, "-", None, "FAIL (incomplete)"))

    # Test 2 (final)
    if full:
        l2 = min(first_len(full), min(len(r["final"]) for r in full))
        d2 = drop_means(full, "final", l2)
        mx, mn = max(d2), mean(d2)
        ctrl_ok, ctrl_val = False, None
        if single:
            ls1 = first_len(single)
            ls2 = min(ls1, min(len(r["final"]) for r in single))
            ctrl_val = mean(drop_means(single, "final", ls2))
            ctrl_ok = ctrl_val >= 0.20
        if stage == "A":
            if single:
                ctrl_label = "control valid" if ctrl_ok else "control INVALID"
            else:
                ctrl_label = "control INVALID (no single runs)"
                ctrl_ok = False
        else:
            ctrl_label = "control not required in stage B"
            ctrl_ok = True
        t2 = (mx <= 0.15) and (mn <= 0.10) and ctrl_ok
        rules.append(row("Test 2: full final drop every lesson <= 0.15",
                         mx, "<= 0.15", worst(d2, max), pf(mx <= 0.15 and ctrl_ok, inc)))
        rules.append(row("Test 2: full final mean drop <= 0.10",
                         mn, "<= 0.10", None, pf(mn <= 0.10 and ctrl_ok, inc)))
        rules.append(row("Test 2 control: single final mean drop >= 0.20 (" + ctrl_label + ")",
                         ctrl_val, ">= 0.20", None,
                         pf(ctrl_ok, inc) if stage == "A" else "info"))
        if stage == "A" and not ctrl_ok:
            # invalid control means test 2 FAIL
            for r in rules[-3:-1]:
                if r["result"] == "PASS":
                    r["result"] = "FAIL (control INVALID)"
        _ = t2
    else:
        rules.append(row("Test 2", None, "-", None, "FAIL (incomplete)"))

    # Test 4 (per seed)
    t4 = []
    t4_ok = True
    for s in seeds:
        if s in by_arm["off"] and s in by_arm["swap"] and s in by_arm["shuf"]:
            off_m = mean(by_arm["off"][s]["acq"])
            swap_m = mean(by_arm["swap"][s]["acq"])
            shuf_m = mean(by_arm["shuf"][s]["acq"])
            sw_ok = swap_m <= off_m + 0.02
            sh_ok = shuf_m <= off_m + shuf_margin
            t4_ok = t4_ok and sw_ok and sh_ok
            t4.append({"seed": s, "off": rr(off_m), "swap": rr(swap_m),
                       "shuf": rr(shuf_m),
                       "swap_ok": sw_ok, "shuf_ok": sh_ok})
        else:
            t4.append({"seed": s, "missing": True})
            t4_ok = False
    rules.append({"rule": "Test 4: every seed, swap mean acq <= off + 0.02 (and shuf <= off + %.2f)" % shuf_margin,
                  "measured": None, "threshold": "per seed",
                  "worst_lesson": None,
                  "result": pf(t4_ok, inc), "per_seed": t4})

    # Extras: drops for single, dense, nope; acq means for all arms
    for arm in ["single", "dense", "nope"]:
        rs = list(by_arm[arm].values())
        if rs:
            l1 = first_len(rs)
            l2 = min(l1, min(len(r["final"]) for r in rs))
            extras[arm] = {"after1_mean_drop": rr(mean(drop_means(rs, "after1", l1))),
                           "final_mean_drop": rr(mean(drop_means(rs, "final", l2))),
                           "n_seeds": len(rs)}
    acq_means = {}
    for arm in REQUIRED + OPTIONAL:
        rs = list(by_arm[arm].values())
        if rs:
            lm = lesson_means(rs, "acq")
            acq_means[arm] = {"n_seeds": len(rs), "per_lesson": [rr(x) for x in lm],
                              "overall": rr(mean(lm))}
        else:
            acq_means[arm] = {"n_seeds": 0}

    # Print
    print("")
    print("Stage %s  dir=%s  seeds expected=%s" % (stage, a.dir, seeds))
    print("STATUS: %s" % ("incomplete (missing: %s)" % ", ".join(missing) if inc else "complete"))
    print("")
    print("%-80s %12s %16s %8s  %s" % ("RULE", "MEASURED", "THRESHOLD", "WORST", "RESULT"))
    for r in rules:
        m = "-" if r["measured"] is None else "%.3f" % r["measured"]
        w = "-" if r["worst_lesson"] is None else str(r["worst_lesson"])
        print("%-80s %12s %16s %8s  %s" % (r["rule"], m, r["threshold"], w, r["result"]))
        for p in r.get("per_seed", []):
            if p.get("missing"):
                print("    seed %d: missing" % p["seed"])
            else:
                print("    seed %d: off=%.3f swap=%.3f (%s) shuf=%.3f (%s)" % (
                    p["seed"], p["off"], p["swap"], "ok" if p["swap_ok"] else "FAIL",
                    p["shuf"], "ok" if p["shuf_ok"] else "FAIL"))
    print("")
    print("Extras (no pass rule):")
    for arm, e in extras.items():
        print("  %-7s after1 mean drop=%s  final mean drop=%s  seeds=%d" % (
            arm, e["after1_mean_drop"], e["final_mean_drop"], e["n_seeds"]))
    if not extras:
        print("  (none of single/dense/nope present)")
    print("Acq means per arm:")
    for arm, v in acq_means.items():
        if v["n_seeds"]:
            print("  %-7s seeds=%d overall=%s" % (arm, v["n_seeds"], v["overall"]))
        else:
            print("  %-7s no summaries" % arm)
    all_pass = all(r["result"] == "PASS" for r in rules if r["result"] != "info")
    overall = "FAIL (incomplete)" if inc else ("PASS" if all_pass else "FAIL")
    print("")
    print("OVERALL: %s" % overall)

    out = {"stage": stage, "dir": a.dir, "seeds_expected": seeds,
           "missing": missing, "incomplete": inc, "overall": overall,
           "rules": rules, "extras": extras, "acq_means": acq_means}
    with open(os.path.join(a.dir, "grade.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2)


if __name__ == "__main__":
    main()
