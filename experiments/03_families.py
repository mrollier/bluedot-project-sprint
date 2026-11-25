"""Stage 2: optimal-core bound on tree families with even and uneven degrees.

Design and decision rules: ideas/D_debate-graphs/prereg.md.

    uv run python experiments/03_families.py [trees=32] [tables=8]

Writes ideas/D_debate-graphs/data/03_families.{json,npz}. Takes about 3.9 hours on a
10-core laptop at the defaults. Prints one line per finished tree and keeps finished trees
in results/, so a stopped run picks up where it left off.
"""

import hashlib
import json
import pickle
import sys
from math import comb
from multiprocessing import Pool
from pathlib import Path

import numpy as np

from sprint import debate as D

OUT = Path(__file__).resolve().parent.parent / "ideas" / "D_debate-graphs" / "data"
H, SIGMAS, HS, WINDOWS = 64, (0.35, 1.0), (10, 30, 64), ((8, 32), (16, 64))
# name: (offspring law {children: probability}, depth). The claim itself always has 4
# neighbours. Depth is set so each family has roughly 10-30 thousand vertices.
FAMILIES = {
    "regular-4": ({3: 1.0}, 8),
    "spike-0.2": ({2: 0.8, 7: 0.2}, 8),
    "binomial": ({1 + k: comb(6, k) * (1 / 3) ** k * (2 / 3) ** (6 - k) for k in range(7)}, 8),
    "spike-0.02": ({2: 0.98, 7: 0.02}, 12),
    "regular-8": ({7: 1.0}, 5),
}


def tree(name, i):
    law, depth = FAMILIES[name]
    rng = np.random.default_rng([5, list(FAMILIES).index(name), i])
    ks, ps = list(law), list(law.values())
    return D.grow(depth, lambda lv: 4 if lv == 0 else int(rng.choice(ks, p=ps)))


def work(args):
    name, i, tables = args
    parent, level = tree(name, i)
    n = int((level < FAMILIES[name][1]).sum())  # vertices of the same tree cut one level shorter
    out = np.empty((len(SIGMAS), tables, H + 1))
    shallow = np.empty((len(SIGMAS), H + 1))
    for s, sigma in enumerate(SIGMAS):
        for t in range(tables):
            # same seed at both sigmas: the two link strengths are paired, not independent
            b = D.draw(len(parent), sigma, np.random.default_rng([6, list(FAMILIES).index(name), i, t]))
            out[s, t] = D.optimal_cores(parent, *b, H, level)[0]
            if t == 0:  # depth check: same tables, deepest level removed
                shallow[s] = D.optimal_cores(parent[:n], *(x[:n] for x in b), H, level[:n])[0]
    return out, len(parent), shallow


# Finished jobs live here. The folder name is a hash of this file and the solver, so results
# computed by older code are never reused.
CACHE = OUT.parents[2] / "results" / ("03_cache_" + hashlib.md5(
    Path(__file__).read_bytes() + Path(D.__file__).read_bytes()).hexdigest()[:8])


def cached(job):
    """work(job), saved the moment it finishes, with one progress line per job."""
    f = CACHE / "{}_{}_{}.pkl".format(*job)
    if not f.exists():
        tmp = f.with_suffix(f".{job[1]}.tmp")
        tmp.write_bytes(pickle.dumps(work(job)))
        tmp.replace(f)  # rename is atomic: a killed run never leaves a half-written file
    print("done", f.stem, flush=True, file=sys.stderr)
    return pickle.loads(f.read_bytes())


def slope(mean, lo, hi):
    """Decay exponent over a budget window: O_h ~ h^(-exponent), so positive like gamma."""
    h = np.arange(lo, hi + 1)
    return float(-np.polyfit(np.log(h), np.log(mean[lo:hi + 1]), 1)[0])


if __name__ == "__main__":
    trees = int(sys.argv[1]) if len(sys.argv) > 1 else 32
    tables = int(sys.argv[2]) if len(sys.argv) > 2 else 8
    rng = np.random.default_rng(0)
    jobs = [(name, i, tables) for name in FAMILIES for i in range(trees)]
    CACHE.mkdir(parents=True, exist_ok=True)
    with Pool() as pool:
        out = pool.map(cached, jobs, chunksize=1)
    O = {name: np.array([o[0] for o, j in zip(out, jobs) if j[0] == name]) for name in FAMILIES}
    sizes = {name: [o[1] for o, j in zip(out, jobs) if j[0] == name] for name in FAMILIES}
    shallow = {name: np.array([o[2] for o, j in zip(out, jobs) if j[0] == name]) for name in FAMILIES}
    np.savez_compressed(OUT / "03_families.npz", **O,  # trees x sigma x tables x h
                        **{f"shallow_{k}": v for k, v in shallow.items()})  # trees x sigma x h

    res = {"trees": trees, "tables": tables, "families": {}, "depth_check": {}}
    boot = rng.integers(0, trees, (2000, trees))  # resample whole trees
    for name, (law, depth) in FAMILIES.items():
        fam = {"depth": depth, "mean_vertices": float(np.mean(sizes[name])),
               "mean_offspring": sum(k * p for k, p in law.items())}
        for s, sigma in enumerate(SIGMAS):
            a, ref = O[name][:, s], O["regular-4"][:, s]
            mean = a.mean(axis=(0, 1))
            bm = a.mean(axis=1)[boot].mean(axis=1)            # bootstrap means, 2000 x h
            br = ref.mean(axis=1)[rng.integers(0, trees, (2000, trees))].mean(axis=1)
            d = {"P1": D.gamma_offspring(law, sigma) if name != "regular-8" or sigma < 1 else None,
                 "P0_max_degree_8": D.gamma(8, sigma) if D.rho(8, sigma) < 1 else None,
                 "mean_O": {f"h={h}": float(mean[h]) for h in HS},
                 "median_O": {f"h={h}": float(np.median(a[..., h])) for h in HS},
                 "ratio_to_regular4": {
                     f"h={h}": [float(mean[h] / ref.mean(axis=(0, 1))[h]),
                                *np.percentile(bm[:, h] / br[:, h], [2.5, 97.5]).tolist()]
                     for h in HS},
                 "decay_exponent": {f"{lo}-{hi}": [slope(mean, lo, hi),
                                          *np.percentile([slope(m, lo, hi) for m in bm], [2.5, 97.5]).tolist()]
                           for lo, hi in WINDOWS}}
            fam[f"sigma={sigma}"] = d
        res["families"][name] = fam
    # depth check: mean bound on the full tree / on the tree one level shorter (table 0 of each tree)
    for name in FAMILIES:
        for s, sigma in enumerate(SIGMAS):
            full, cut = O[name][:, s, 0].mean(axis=0), shallow[name][:, s].mean(axis=0)
            res["depth_check"][f"{name},sigma={sigma}"] = {f"h={h}": float(full[h] / cut[h]) for h in HS}
    json.dump(res, open(OUT / "03_families.json", "w"), indent=1)
    print(json.dumps(res, indent=1))
