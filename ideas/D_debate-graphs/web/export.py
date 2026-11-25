"""Compact JSON for the web page and deck, from the committed data files."""
import csv, json, sys
from pathlib import Path
import numpy as np
from sprint import debate as D

ROOT = Path(sys.argv[1]); DATA = ROOT / "ideas/D_debate-graphs/data"; out = {}
f4 = lambda a: [float(f"{x:.4g}") for x in np.asarray(a).ravel()]

p = np.array([-1, 0, 0, 1, 1, 2, 2]); b = D.draw(7, 1.0, np.random.default_rng(1))
out["board"] = {"parent": p.tolist(), "Hp": b[0].tolist(), "Hc": b[1].tolist(), "J": b[2].tolist(),
                "truth": D.logodds(p, *b), "game": [D.game_value(p, *b, h) for h in (1, 2, 3)],
                "O": D.optimal_cores(p, *b, 3)[0].tolist()}

r = np.load(DATA / "01_reproduce.npz"); j = json.load(open(DATA / "01_reproduce.json"))
pub = list(csv.DictReader(open(ROOT / "results/heckett/curves.cores.csv")))
O = r["O"]; hs = [int(x["h"]) for x in pub if int(x["h"]) <= 100]
out["repro"] = {"h": hs, "ours": f4(O.mean(0)[hs]), "ours_se": f4(O.std(0, ddof=1)[hs] / np.sqrt(len(O))),
                "pub": f4([float(x["core_mean_upper_bound"]) for x in pub if int(x["h"]) <= 100]),
                "pub_se": f4([float(x["core_sampling_se"]) for x in pub if int(x["h"]) <= 100]),
                "bound": f4([D.C(4, 0.35) * h ** -D.gamma(4, 0.35) for h in hs]),
                "table": j["core_curve"], "rest": {k: v for k, v in j.items() if k != "core_curve"}}

run = np.load(DATA / "02_hub.npz"); res = json.load(open(DATA / "02_hub.json")); O = run["O"]; n = len(O)
idx = np.random.default_rng(0).integers(0, n, (2000, n)); m = O.mean(0); hh = np.arange(65)
hub = {"h": list(range(1, 65)), "base": f4(m[0, 1:]), "series": {}, "small": res["small"], "one_round": res["one_round"]}
for i, rr in enumerate((0, 1, 2, 4), start=1):
    boot = O[idx, i, 1:].mean(1) / O[idx, 0, 1:].mean(1); lo, hi = np.percentile(boot, [2.5, 97.5], axis=0)
    need = np.exp(np.interp(-np.log(m[0, [5, 10, 20, 30]]), -np.log(m[i, 1:]), np.log(hh[1:]), right=np.nan)) / np.array([5, 10, 20, 30])
    fit = lambda row, a, c: float(-np.polyfit(np.log(hh[a:c + 1]), np.log(row[a:c + 1]), 1)[0])
    hub["series"][str(rr)] = {"mean": f4(m[i, 1:]), "ratio": f4(m[i, 1:] / m[0, 1:]), "lo": f4(lo), "hi": f4(hi),
                              "P2": [res["core"][f"r={rr}"][f"h={k}"]["P2"] for k in (10, 30, 64)],
                              "cells": {k: v["ratio_ci"] for k, v in res["core"][f"r={rr}"].items()},
                              "budget_x": [None if np.isnan(x) else round(float(x), 3) for x in need],
                              "exponent_32_64": round(fit(m[i], 32, 64), 3), "thumb": (1 + 3.0 ** -rr) ** (1 + D.gamma(4, 0.35))}
hub["base_exponent_32_64"] = round(float(-np.polyfit(np.log(hh[32:65]), np.log(m[0, 32:65]), 1)[0]), 3)
hub["theorem"] = {"gamma4": D.gamma(4, 0.35), "gamma8": D.gamma(8, 0.35)}
out["hub"] = hub
out["repro"]["cross1000"] = json.load(open(DATA / "01b_crossing.json"))
out["rho"] = {"rho4": D.rho(4, 0.35), "rho8": D.rho(8, 0.35)}

if (DATA / "03_families.json").exists():
    res = json.load(open(DATA / "03_families.json")); run = np.load(DATA / "03_families.npz")
    out["fam"] = {"res": res, "curves": {name: {str(sig): f4(run[name][:, s].mean(axis=(0, 1))[1:]) for s, sig in enumerate((0.35, 1.0))}
                                         for name in res["families"]}}
    out["fam"]["near"] = json.load(open(DATA / "04_near_claim.json"))
json.dump(out, open(sys.argv[2], "w"), separators=(",", ":"))
print({k: len(json.dumps(v)) for k, v in out.items()})
