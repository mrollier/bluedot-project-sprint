"""Independent oracles: raw 2x2 tables -> everything by enumeration."""
import inspect, itertools, sys
import numpy as np
from sprint import debate as D

def rand_tree(n, rng, kind):
    if kind == "rrt":
        return np.array([-1] + [int(rng.integers(0, v)) for v in range(1, n)])
    if kind == "deep":  # path-like, forces level caps to bind
        return np.array([-1] + [int(max(0, v - 1 - (rng.random() < 0.3) * rng.integers(0, 3))) for v in range(1, n)])
    if kind == "star":
        return np.array([-1] + [int(rng.integers(0, min(v, 2))) for v in range(1, n)])

def contrasts(theta):
    # theta[v] = 2x2 table indexed [x_parent, x_child], index 0 = +1, 1 = -1
    pp, pm, mp, mm = theta[:, 0, 0], theta[:, 0, 1], theta[:, 1, 0], theta[:, 1, 1]
    return .5 * (pp + pm - mp - mm), .5 * (pp - pm + mp - mm), .5 * (pp - pm - mp + mm)

def all_L(parent, theta):
    """L_S for every S containing 0 by summing raw tables over all 2^n assignments.
    Returns dict-like array indexed by bitmask over vertices 1..n-1 (bit v-1)."""
    n = len(parent)
    X = np.array(list(itertools.product((0, 1), repeat=n)))        # 0 = +1, 1 = -1
    E = np.stack([theta[v][X[:, parent[v]], X[:, v]] for v in range(1, n)])  # edges x assignments
    plus = X[:, 0] == 0
    out = np.empty(1 << (n - 1))
    masks = np.arange(1 << (n - 1))
    bit = lambda v: np.ones_like(masks, bool) if v == 0 else (masks >> (v - 1) & 1).astype(bool)
    M = np.stack([bit(v) & bit(parent[v]) for v in range(1, n)], axis=1).astype(float)  # S x edges
    for lo in range(0, len(masks), 256):
        en = M[lo:lo + 256] @ E
        mx = en.max(axis=1, keepdims=True)
        w = np.exp(en - mx)
        out[lo:lo + 256] = np.log(w[:, plus].sum(1) / w[:, ~plus].sum(1))
    return out

def to_bool(mask, n):
    return np.array([True] + [bool(mask >> (v - 1) & 1) for v in range(1, n)])

def superset_minmax(L, n):
    lo, hi = L.copy(), L.copy()
    idx = np.arange(len(L))
    for b in range(n - 1):
        without = idx[(idx >> b & 1) == 0]
        lo[without] = np.minimum(lo[without], lo[without | 1 << b])
        hi[without] = np.maximum(hi[without], hi[without | 1 << b])
    return lo, hi

def game(L, n, h):
    from functools import lru_cache
    @lru_cache(maxsize=None)
    def val(mask, left):
        if left == 0:
            return L[mask]
        vs = [val(mask | 1 << b, left - 1) for b in range(n - 1) if not mask >> b & 1]
        # Max moves first: with `left` moves remaining, mover is Max iff (2h-left) even
        return max(vs) if (2 * h - left) % 2 == 0 else min(vs)
    return val(0, 2 * h)

# a copy of optimal_cores that always takes the numpy path
src = inspect.getsource(D.optimal_cores).replace("len(fa) * len(fb) < 64", "len(fa) * len(fb) < 0").replace("if len(fa) == 1:", "if False:")
ns = dict(D.__dict__); exec(src.replace("def optimal_cores", "def oc_numpy"), ns)
oc_numpy = ns["oc_numpy"]

worst = dict(L=0, iv=0, O=0, A=0, B=0, Onp=0, game=0)
ncase = 0
for seed in range(int(sys.argv[1]) if len(sys.argv) > 1 else 12):
    rng = np.random.default_rng(1000 + seed)
    n = int(rng.integers(9, 14))
    kind = ("rrt", "deep", "star")[seed % 3]
    parent = rand_tree(n, rng, kind)
    sigma = (0.35, 1.0, 3.0)[seed % 3 if seed % 2 else (seed // 2) % 3]
    theta = rng.normal(0, sigma, (n, 2, 2))
    Hp, Hc, J = contrasts(theta)
    L = all_L(parent, theta)
    level = np.zeros(n, int)
    for v in range(1, n): level[v] = level[parent[v]] + 1
    # 1. logodds on every S
    for mask in rng.integers(0, len(L), 60):
        worst["L"] = max(worst["L"], abs(D.logodds(parent, Hp, Hc, J, to_bool(mask, n)) - L[mask]))
    worst["L"] = max(worst["L"], abs(D.logodds(parent, Hp, Hc, J) - L[-1]))
    # 2/3. intervals of every connected K, and the optimum by size
    lo, hi = superset_minmax(L, n)
    hmax = n + 1
    bO = np.full(hmax + 1, np.inf); bA = np.full(hmax + 1, -np.inf); bB = np.full(hmax + 1, np.inf)
    for mask in range(len(L)):
        K = to_bool(mask, n)
        if not all(K[parent[v]] for v in range(1, n) if K[v]):
            continue
        a, b = D.interval(parent, Hp, Hc, J, K)
        worst["iv"] = max(worst["iv"], abs(a - lo[mask]), abs(b - hi[mask]))
        k = int(K.sum()) - 1
        bO[k:] = np.minimum(bO[k:], hi[mask] - lo[mask])     # "at most k"
        bA[k:] = np.maximum(bA[k:], lo[mask]); bB[k:] = np.minimum(bB[k:], hi[mask])
    for h in (0, 1, 2, 3, int(level.max()) - 1, int(level.max()), n - 2, n - 1, n + 1):
        if h < 0: continue
        for lv in (None, level):
            O, A, B = D.optimal_cores(parent, Hp, Hc, J, h, lv)
            worst["O"] = max(worst["O"], np.abs(O - bO[:h + 1]).max())
            worst["A"] = max(worst["A"], np.abs(A - bA[:h + 1]).max())
            worst["B"] = max(worst["B"], np.abs(B - bB[:h + 1]).max())
            O2, A2, B2 = oc_numpy(parent, Hp, Hc, J, h, lv)
            worst["Onp"] = max(worst["Onp"], np.abs(O2 - bO[:h + 1]).max(), np.abs(A2 - bA[:h + 1]).max(), np.abs(B2 - bB[:h + 1]).max())
    # 4. game
    for h in (1, 2, 3):
        if 2 * h <= n - 1:
            worst["game"] = max(worst["game"], abs(D.game_value(parent, Hp, Hc, J, h) - game(L, n, h)))
    ncase += 1
    print(seed, kind, n, "depth", level.max(), {k: f"{v:.1e}" for k, v in worst.items()}, flush=True)
print("cases", ncase, "max abs deviations", worst)
