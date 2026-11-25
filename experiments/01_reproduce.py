"""Reproduce Heckett's published regular-tree numbers with our own solver.

Compares against his figure data (github.com/bushwallyta271828/LocalFactorGraphDebate,
commit 48a022a, figures/data/). His repo has no licence, so the files are downloaded into
the git-ignored results/heckett/ rather than copied into this repo.

    uv run python experiments/01_reproduce.py [boards=128] [draws=300]

Writes ideas/D_debate-graphs/data/01_reproduce.{json,npz}.
"""

import csv
import json
import sys
import urllib.request
from multiprocessing import Pool
from pathlib import Path

import numpy as np

from sprint import debate as D

ROOT = Path(__file__).resolve().parent.parent
HECKETT = ROOT / "results" / "heckett"
OUT = ROOT / "ideas" / "D_debate-graphs" / "data"
BASE = "https://raw.githubusercontent.com/bushwallyta271828/LocalFactorGraphDebate/48a022a/figures/data/"
FILES = ["curves.cores.csv", "curves.csv", "ensemble.csv", "curves.ensemble.csv", "core_mean.json"]
SIGMA_CROSS = 2 ** (-6 / 4)  # grid cell d4-s14, sigma = 0.35355


def rows(name):
    return list(csv.DictReader(open(HECKETT / name)))


def curve_board(seed):
    """One board of the paired-curve experiment: d=4, sigma=0.35, depth 8, h up to 100."""
    parent, level = D.regular(4, 8)
    b = D.draw(len(parent), 0.35, np.random.default_rng([1, seed]))
    O, A, B = D.optimal_cores(parent, *b, 100, level)
    return O, A, B, D.logodds(parent, *b), D.game_value(parent, *b, 1, radius=2)


def crossing_board(seed):
    """One board of the heatmap cell d=4, sigma=0.3536: 50,000-vertex breadth-first tree."""
    parent, level = D.regular(4, 10)
    parent, level = parent[:50000], level[:50000]
    b = D.draw(50000, SIGMA_CROSS, np.random.default_rng([2, seed]))
    return D.optimal_cores(parent, *b, 32, level)[0]


if __name__ == "__main__":
    boards = int(sys.argv[1]) if len(sys.argv) > 1 else 128
    draws = int(sys.argv[2]) if len(sys.argv) > 2 else 300
    HECKETT.mkdir(parents=True, exist_ok=True)
    for f in FILES:
        if not (HECKETT / f).exists():
            urllib.request.urlretrieve(BASE + f, HECKETT / f)
    res = {"boards": boards, "draws": draws}

    # 1. theory constants: every grid cell of ensemble.csv
    dev = {"alpha_1": 0.0, "rho": 0.0, "gamma": 0.0}
    for row in rows("ensemble.csv"):
        d, s = int(row["d"]), float(row["sigma"])
        dev["alpha_1"] = max(dev["alpha_1"], abs(D.alpha(1, s) - float(row["alpha_1"])))
        dev["rho"] = max(dev["rho"], abs(D.rho(d, s) - float(row["rho"])))
        if row["status"] == "finite":
            dev["gamma"] = max(dev["gamma"], abs(D.gamma(d, s) - float(row["gamma"])))
    bound = [float(r["ensemble_error_upper_bound"]) for r in rows("curves.ensemble.csv")]
    mine = [D.C(4, 0.35) * h ** -D.gamma(4, 0.35) for h in range(1, len(bound) + 1)]
    dev["bound_curve_rel"] = float(np.max(np.abs(np.array(mine) / np.array(bound) - 1)))
    res["constants_max_abs_deviation"] = dev
    print("constants:", dev, flush=True)

    with Pool() as pool:
        # 2. mean optimal-core curve and exact one-round debate
        out = pool.map(curve_board, range(boards), chunksize=1)
        O, A, B = (np.array([o[i] for o in out]) for i in range(3))
        LV, D1 = (np.array([o[i] for o in out]) for i in (3, 4))
        # 3. the budget where the sample-mean core bound first drops to 0.1
        cross = np.array(pool.map(crossing_board, range(draws), chunksize=1))
    np.savez_compressed(OUT / "01_reproduce.npz", O=O, A=A, B=B, LV=LV, D1=D1, cross=cross)

    pub = rows("curves.cores.csv")
    checks = []
    for h in (1, 2, 5, 10, 20, 50, 100):
        m, se = O[:, h].mean(), O[:, h].std(ddof=1) / np.sqrt(boards)
        pm = float(pub[h - 1]["core_mean_upper_bound"])
        pse = float(pub[h - 1]["core_sampling_se"])
        checks.append({"h": h, "ours": m, "ours_se": se, "published": pm, "published_se": pse,
                       "z": (m - pm) / np.hypot(se, pse)})
    res["core_curve"] = checks
    err1 = np.abs(D1 - LV)
    p1 = rows("curves.csv")[0]
    pm, pse = float(p1["debate_error_midpoint"]), float(p1["debate_midpoint_sampling_se"])
    se = err1.std(ddof=1) / np.sqrt(boards)
    res["debate_h1"] = {"ours": err1.mean(), "ours_se": se, "published": pm,
                        "published_se": pse, "z": (err1.mean() - pm) / np.hypot(se, pse)}
    cell = next(c for c in json.load(open(HECKETT / "core_mean.json")) if c["cell"] == "d4-s14")
    mean = cross.mean(axis=0)
    res["crossing"] = {
        "ours_first_h": int(np.argmax(mean <= 0.1)) if (mean <= 0.1).any() else None,
        "ours_mean_at_published_h": float(mean[cell["h_upper"]]),
        "ours_se_at_published_h": float(cross[:, cell["h_upper"]].std(ddof=1) / np.sqrt(draws)),
        "published_h": [cell["h_lower"], cell["h_upper"]],
        "published_normal_95_h": [cell["normal_95_h_lower"], cell["normal_95_h_upper"]],
        "published_mean_at_h": cell["mean_width_upper"],
    }
    # enclosure sanity on every board and budget
    res["enclosure_violations"] = int(((LV[:, None] < A - 1e-9) | (LV[:, None] > B + 1e-9)).sum())
    json.dump(res, open(OUT / "01_reproduce.json", "w"), indent=1, default=float)
    print(json.dumps(res, indent=1, default=float))
