import inspect, time, sys
import numpy as np
from sprint import debate as D
sys.setrecursionlimit(10000)

# --- independent exact optimum on trees too big for 2^n brute force:
# enumerate every connected K containing 0 with <= h non-target vertices, own range recursion.
def my_range(ch, Hp, Hc, J, K):
    def msg(v, z):  # message of present vertex v with input z, from the raw 2-state sum
        a = np.logaddexp((z + Hc[v] + J[v]) / 2, -(z + Hc[v] + J[v]) / 2)
        b = np.logaddexp((z + Hc[v] - J[v]) / 2, -(z + Hc[v] - J[v]) / 2)
        return Hp[v] + a - b
    def rng_(v):  # (lo, hi) of the input at v given v present
        lo = hi = 0.0
        for c in ch[v]:
            l, h_ = rng_(c)
            m = sorted((msg(c, l), msg(c, h_)))
            if c not in K: m = [min(0.0, m[0]), max(0.0, m[1])]
            lo += m[0]; hi += m[1]
        return lo, hi
    return rng_(0)
def cores(ch, h):
    seen = {frozenset([0])}; layer = [frozenset([0])]; yield layer[0]
    for _ in range(h):
        nxt = set()
        for K in layer:
            for v in K:
                for c in ch[v]:
                    if c not in K: nxt.add(K | {c})
        layer = list(nxt)
        yield from layer
import importlib.util
spec = importlib.util.spec_from_file_location("hub", "experiments/02_hub.py"); hub = importlib.util.module_from_spec(spec); spec.loader.exec_module(hub)
worst = 0
for seed in range(8):
    rng = np.random.default_rng(seed)
    if seed % 2:
        p, lv = D.regular(3, 4); parent, level = hub.hub_tree(p, lv, seed % 3, 4)      # hub tree, non-BFS order
    else:
        n = 45; parent = np.array([-1] + [int(rng.integers(max(0, v - 6), v)) for v in range(1, n)]); level = None
    n = len(parent); ch = [[] for _ in range(n)]
    for v in range(1, n): ch[parent[v]].append(v)
    b = D.draw(n, (0.35, 1.0, 2.0)[seed % 3], rng); h = 5
    bO = np.full(h + 1, np.inf); bA = np.full(h + 1, -np.inf); bB = np.full(h + 1, np.inf); cnt = 0
    for K in cores(ch, h):
        lo, hi = my_range(ch, *b, K); k = len(K) - 1; cnt += 1
        bO[k:] = np.minimum(bO[k:], hi - lo); bA[k:] = np.maximum(bA[k:], lo); bB[k:] = np.minimum(bB[k:], hi)
    O, A, B = D.optimal_cores(parent, *b, h, level)
    worst = max(worst, np.abs(O - bO).max(), np.abs(A - bA).max(), np.abs(B - bB).max())
    print("seed", seed, "n", n, "cores enumerated", cnt, "worst so far", worst, flush=True)

# --- realistic scale: does the default path hit numpy, and does it equal the pure-python path?
src = inspect.getsource(D.optimal_cores)
ns = dict(D.__dict__); exec(src.replace("def optimal_cores", "def oc_py").replace("len(fa) * len(fb) < 64", "True"), ns)
calls = []; orig = D._sum_pruned
def spy(fa, fb): calls.append(len(fa) * len(fb)); return orig(fa, fb)
p, lv = D.regular(4, 8)
for sigma, h in ((0.35, 64), (1.0, 64)):
    b = D.draw(len(p), sigma, np.random.default_rng([9, 1]))
    D._sum_pruned = spy; calls.clear(); t = time.time(); r1 = D.optimal_cores(p, *b, h, lv); t1 = time.time() - t; D._sum_pruned = orig
    t = time.time(); r2 = ns["oc_py"](p, *b, h, lv); t2 = time.time() - t
    # specific cores as upper bounds: balls
    ub = []
    for R in (1, 2, 3):
        K = lv <= R; a, bb = D.interval(p, *b, K); ub.append((int(K.sum()) - 1, bb - a, r1[0][int(K.sum()) - 1]))
    print(f"sigma={sigma} h={h}: numpy calls={len(calls)} max product={max(calls, default=0)} default {t1:.1f}s python-only {t2:.1f}s max diff={max(np.abs(np.array(r1) - np.array(r2)).max(axis=1))}; ball cores (h, osc, O[h]) {[(a, round(x, 4), round(y, 4)) for a, x, y in ub]}", flush=True)

# --- experiment-script structure checks
p10, l10 = D.regular(4, 10)
print("regular(4,10) n =", len(p10), "BFS order (levels nondecreasing):", (np.diff(l10) >= 0).all(), "| first 50000: max level", l10[:50000].max(),
      "last-shell count", int((l10[:50000] == 10).sum()), "parents of last shell are the first", len(set(p10[:50000][l10[:50000] == 10])), "of", int((l10 == 9).sum()), "level-9 vertices (left-packed), valid tree:", (p10[1:50000] < np.arange(1, 50000)).all())
p9, l9 = D.regular(4, 9); p8, l8 = D.regular(4, 8); n8 = int((l9 <= 8).sum())
print("depth_check: prefix of depth-9 is depth-8 tree:", n8 == len(p8) and np.array_equal(p9[:n8], p8) and np.array_equal(l9[:n8], l8))
spec = importlib.util.spec_from_file_location("fam", "experiments/03_families.py"); fam = importlib.util.module_from_spec(spec); spec.loader.exec_module(fam)
for name, (law, depth) in fam.FAMILIES.items():
    par, lev = fam.tree(name, 0); kids = np.bincount(par[1:], minlength=len(par))
    inner = kids[(lev > 0) & (lev < depth)]
    emp = {int(k): round(float((inner == k).mean()), 4) for k in np.unique(inner)}
    print(name, "n", len(par), "sum p", sum(law.values()), "root kids", kids[0], "mean law", round(sum(k * q for k, q in law.items()), 4), "empirical", emp if len(emp) < 4 else round(float(inner.mean()), 4), "max depth", lev.max(), "same tree on re-call:", np.array_equal(par, fam.tree(name, 0)[0]))
m = 3.0 * np.arange(0, 70.0) ** -0.9; m[0] = 1
print("slope() of 3*h^-0.9:", fam.slope(m, 8, 32), "(note sign: P0/P1 are +gamma)")
print("P1 regular-4:", D.gamma_offspring({3: 1.0}, .35), "P1 spike-0.2:", D.gamma_offspring({2: .8, 7: .2}, .35), "by hand:", np.log(1 / (.8 * 2 * D.alpha(3, .35) + .2 * 7 * D.alpha(8, .35))) / np.log(3))
