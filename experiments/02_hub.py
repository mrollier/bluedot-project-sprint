"""Kill test: does one planted hub near the claim change the debate bound or the game?

Design and decision rules: ideas/D_debate-graphs/prereg.md.

    uv run python experiments/02_hub.py [boards=256] [small_boards=200]

Writes ideas/D_debate-graphs/data/02_hub.{json,npz}.
"""

import json
import sys
from multiprocessing import Pool
from pathlib import Path

import numpy as np

from sprint import debate as D

OUT = Path(__file__).resolve().parent.parent / "ideas" / "D_debate-graphs" / "data"
H, DEPTH, SIGMA, RS, HS = 64, 8, 0.35, (0, 1, 2, 4), (10, 30, 64)


def hub_tree(parent, level, r, depth):
    """Raise the vertex r steps down the first-child chain to degree 8 (4 extra branches)."""
    at = 0
    for _ in range(r):
        at = int(np.flatnonzero(parent == at)[0])
    return D.grow(depth, lambda lv: 3, parent, level, at=at, extra=4)


def paired_boards(seed, sigma, depth, rs, stream):
    """Base board plus one hub board per r, sharing tables on the shared edges."""
    parent, level = D.regular(4, depth)
    base = D.draw(len(parent), sigma, np.random.default_rng([stream, seed]))
    yield parent, level, base
    for r in rs:
        hp, hl = hub_tree(parent, level, r, depth)
        extra = D.draw(len(hp) - len(parent), sigma, np.random.default_rng([stream, seed, r + 1]))
        yield hp, hl, tuple(np.r_[a, b] for a, b in zip(base, extra))


def big(seed):
    """Optimal-core curves and exact one-round debate error on full-size trees."""
    O, err1 = [], []
    for parent, level, b in paired_boards(seed, SIGMA, DEPTH, RS, 3):
        O.append(D.optimal_cores(parent, *b, H, level)[0])
        err1.append(abs(D.game_value(parent, *b, 1, radius=2) - D.logodds(parent, *b)))
    return np.array(O), np.array(err1)


def small(args):
    """Exact debate error for h = 1, 2, 3 on depth-2 versions of the same pairs."""
    seed, sigma = args
    out = []
    for parent, level, b in paired_boards(seed, sigma, 2, (0, 1), 4):
        LV = D.logodds(parent, *b)
        O = D.optimal_cores(parent, *b, 3, level)[0]
        out.append([[abs(D.game_value(parent, *b, h) - LV), O[h]] for h in (1, 2, 3)])
    return np.array(out)


def ratio_ci(num, den, rng, n=4000):
    """Ratio of means with a paired bootstrap 95% interval over boards."""
    idx = rng.integers(0, len(num), (n, len(num)))
    boot = num[idx].mean(axis=1) / den[idx].mean(axis=1)
    return [float(num.mean() / den.mean()), *np.percentile(boot, [2.5, 97.5]).tolist()]


def p2_matched(r, h):
    """P2 ratio hub/base at equal budget: log-log interpolation of the ball bounds."""
    parent, level = D.regular(4, DEPTH)
    curves = []
    for p, lv in ((parent, level), hub_tree(parent, level, r, DEPTH)):
        hh, bb = zip(*D.ball_bound(p, lv, SIGMA)[1:-1])
        curves.append(np.exp(np.interp(np.log(h), np.log(hh), np.log(bb))))
    return float(curves[1] / curves[0])


if __name__ == "__main__":
    boards = int(sys.argv[1]) if len(sys.argv) > 1 else 256
    nsmall = int(sys.argv[2]) if len(sys.argv) > 2 else 200
    rng = np.random.default_rng(0)
    with Pool() as pool:
        out = pool.map(big, range(boards), chunksize=1)
        sm = {s: np.array(pool.map(small, [(i, s) for i in range(nsmall)], chunksize=4))
              for s in (0.35, 1.0)}
    O = np.array([o[0] for o in out])        # boards x (base, r0, r1, r2, r4) x (H+1)
    err1 = np.array([o[1] for o in out])     # boards x 5
    np.savez_compressed(OUT / "02_hub.npz", O=O, err1=err1, small_035=sm[0.35], small_100=sm[1.0])

    res = {"boards": boards, "small_boards": nsmall, "sigma": SIGMA, "core": {}, "one_round": {},
           "small": {}}
    for i, r in enumerate(RS, start=1):
        res["core"][f"r={r}"] = {
            f"h={h}": {"ratio_ci": ratio_ci(O[:, i, h], O[:, 0, h], rng), "P2": p2_matched(r, h)}
            for h in HS}
        res["one_round"][f"r={r}"] = {
            "base_mean": float(err1[:, 0].mean()), "hub_mean": float(err1[:, i].mean()),
            "ratio_ci": ratio_ci(err1[:, i], err1[:, 0], rng)}
    for s, a in sm.items():                   # boards x (base, r0, r1) x (h=1,2,3) x (err, O)
        for i, r in enumerate((0, 1), start=1):
            res["small"][f"sigma={s},r={r}"] = {
                f"h={h}": {"base_err": float(a[:, 0, k, 0].mean()),
                           "game_ratio_ci": ratio_ci(a[:, i, k, 0], a[:, 0, k, 0], rng),
                           "core_ratio_ci": ratio_ci(a[:, i, k, 1], a[:, 0, k, 1], rng)}
                for k, h in enumerate((1, 2, 3))}
    json.dump(res, open(OUT / "02_hub.json", "w"), indent=1)
    print(json.dumps(res, indent=1))
