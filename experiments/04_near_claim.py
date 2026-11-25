"""Exploratory follow-up to Stage 2, written after seeing its results (not pre-registered).

Two questions about the trees of experiments/03_families.py:
1. Does Heckett's degree-aware bound (predictor P2), evaluated on each actual tree, predict
   the measured guarantee: family against family, and tree against tree inside a family?
2. In the spike-0.2 family, how much does the guarantee depend on how many of the claim's
   four neighbours are hubs?
3. How far do single trees, and medians instead of means, depart from the even tree?

    uv run python experiments/04_near_claim.py

Reads ideas/D_debate-graphs/data/03_families.npz, writes 04_near_claim.json next to it.
Solves nothing; takes about a minute.
"""

import importlib.util
import json
from pathlib import Path

import numpy as np

spec = importlib.util.spec_from_file_location("families", Path(__file__).with_name("03_families.py"))
F = importlib.util.module_from_spec(spec)
spec.loader.exec_module(F)
D, HS = F.D, list(F.HS)


def spearman(a, b):
    rank = lambda x: np.argsort(np.argsort(x)).astype(float)
    return round(float(np.corrcoef(rank(a), rank(b))[0, 1]), 2)


if __name__ == "__main__":
    run = np.load(F.OUT / "03_families.npz")
    trees = run["regular-4"].shape[0]
    res = {"h": HS, "P2": {}, "hubs_next_to_claim": {}, "single_trees": {}}
    for s, sigma in enumerate(F.SIGMAS):
        base = run["regular-4"][:, s].mean((0, 1))[HS]
        p2 = {}
        for name in F.FAMILIES:
            rows = []
            for i in range(trees):
                parent, level = F.tree(name, i)
                h, bound = zip(*D.ball_bound(parent, level, sigma)[1:-1])
                rows.append(np.exp(np.interp(np.log(HS), np.log(h), np.log(bound))))
            p2[name] = np.array(rows)
        for name in F.FAMILIES:
            O = run[name][:, s].mean(1)[:, HS]  # trees x budgets, averaged over tables
            if not name.startswith("regular"):
                t = O[:, -1] / base[-1]  # each tree against the even family, at the largest budget
                res["single_trees"][f"{name},sigma={sigma}"] = {
                    "ratio_to_regular4_min_max": [float(t.min()), float(t.max())],
                    "trees_more_than_1.5x_worse": int((t > 1.5).sum()), "trees_better": int((t < 1).sum()),
                    "median_board_ratio_to_regular4": (np.median(run[name][:, s], axis=(0, 1))[HS]
                                                       / np.median(run["regular-4"][:, s], axis=(0, 1))[HS]).tolist()}
            res["P2"][f"{name},sigma={sigma}"] = {
                "predicted_ratio_to_regular4": (p2[name].mean(0) / p2["regular-4"].mean(0)).tolist(),
                "measured_ratio_to_regular4": (O.mean(0) / base).tolist(),
                "rank_correlation_across_trees": None if name.startswith("regular")
                else [spearman(p2[name][:, k], O[:, k]) for k in range(len(HS))],
            }
        # spike-0.2: the claim has 4 neighbours, each with 2 children (or 7 if it is a hub)
        hubs = np.array([(int((F.tree("spike-0.2", i)[1] == 2).sum()) - 8) // 5 for i in range(trees)])
        O = run["spike-0.2"][:, s].mean(1)[:, HS]
        for k in sorted(set(hubs.tolist())):
            res["hubs_next_to_claim"][f"sigma={sigma},hubs={k}"] = {
                "trees": int((hubs == k).sum()), "ratio_to_regular4": (O[hubs == k].mean(0) / base).tolist()}
    (F.OUT / "04_near_claim.json").write_text(json.dumps(res, indent=1))
    print(json.dumps(res, indent=1))
