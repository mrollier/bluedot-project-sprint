import inspect, itertools
import numpy as np
from math import sqrt, pi, atan, log, cosh, sinh, tanh
from sprint import debate as D

rng = np.random.default_rng(7)
# --- contrast variances / independence from four iid entries
th = rng.normal(0, 0.7, (400000, 4))
pp, pm, mp, mm = th.T
Hu, Hv, J = .5*(pp+pm-mp-mm), .5*(pp-pm+mp-mm), .5*(pp-pm-mp+mm)
print("contrast cov / sigma^2 (want identity):\n", np.round(np.cov([Hu, Hv, J]) / 0.49, 3))
# reach identity and its mean vs g
I = np.abs(J) + np.maximum(np.abs(Hu), np.abs(J))
I2 = .5*np.abs(pp-mp) + .5*np.abs(pm-mm) + np.abs(J)
print("reach identity maxdiff", np.abs(I-I2).max(), " E I", I.mean(), "+-", I.std()/632, " g", D.g(0.7))

# --- r: derived from the raw sum, slope sign, bounds
for _ in range(2000):
    j, x = rng.normal(0, 3, 2)
    raw = log((np.exp((x + j) / 2) + np.exp(-(x + j) / 2)) / (np.exp((x - j) / 2) + np.exp(-(x - j) / 2)))
    assert abs(D.r(j, x) - raw) < 1e-12
    d = (D.r(j, x + 1e-6) - D.r(j, x - 1e-6)) / 2e-6
    assert abs(d - sinh(j) / (cosh(x) + cosh(j))) < 1e-6 and d * j >= 0
print("r ok, monotone with sign of j; r(50,1e3)=", D.r(50, 1e3), "r(-800, 900)=", D.r(-800, 900))

# --- _sum_pruned vs naive, with ties and duplicates
def naive(fa, fb):
    s = [(a0 + b0, a1 + b1) for a0, a1 in fa for b0, b1 in fb]
    keep = [p for p in set(s) if not any(q != p and q[0] >= p[0] and q[1] <= p[1] for q in s)]
    return sorted(keep)
bad = 0
for t in range(3000):
    na, nb = rng.integers(1, 9, 2)
    g = rng.integers(0, 4, (na, 2)) if t % 2 else rng.normal(size=(na, 2))
    k = rng.integers(0, 4, (nb, 2)) if t % 2 else rng.normal(size=(nb, 2))
    fa = [(float(min(p)), float(max(p))) for p in g]; fb = [(float(min(p)), float(max(p))) for p in k]
    want = naive(fa, fb)
    bad += sorted(D._sum_pruned(fa, fb)) != want
    bad += sorted(D._prune([(a0 + b0, a1 + b1) for a0, a1 in fa for b0, b1 in fb])) != want
print("_sum_pruned/_prune mismatches vs naive:", bad)

# --- numpy path vs python path vs NO pruning path on mid-size non-BFS trees
src = inspect.getsource(D.optimal_cores)
def variant(name, *subs):
    s = src.replace("def optimal_cores", "def " + name)
    for a, b in subs:
        assert a in s; s = s.replace(a, b)
    ns = dict(D.__dict__); exec(s, ns); return ns[name]
oc_np = variant("oc_np", ("len(fa) * len(fb) < 64", "len(fa) * len(fb) < 0"), ("if len(fa) == 1:", "if False:"))
oc_py = variant("oc_py", ("len(fa) * len(fb) < 64", "True"))
mx = 0; big = 0
for seed in range(6):
    r2 = np.random.default_rng(seed)
    n = 400
    parent = np.array([-1] + [int(r2.integers(max(0, v - 12), v)) for v in range(1, n)])
    b = D.draw(n, (0.35, 1.0, 2.5)[seed % 3], r2)
    h = 40
    res = [f(parent, *b, h) for f in (D.optimal_cores, oc_np, oc_py)]
    for x in res[1:]:
        mx = max(mx, max(np.abs(np.array(x) - np.array(res[0])).max(axis=1)))
    assert (np.diff(res[0][0]) <= 1e-12).all()
    LV = D.logodds(parent, *b); assert ((res[0][1] <= LV + 1e-9) & (LV <= res[0][2] + 1e-9)).all()
print("default vs numpy-only vs python-only paths, max abs diff:", mx)

# --- hub trees: structure
p, lv = D.regular(4, 8)
import importlib.util, pathlib
spec = importlib.util.spec_from_file_location("hub", "experiments/02_hub.py"); hub = importlib.util.module_from_spec(spec); spec.loader.exec_module(hub)
for r in (0, 1, 2, 4):
    hp, hl = hub.hub_tree(p, lv, r, 8)
    deg = np.bincount(hp[1:], minlength=len(hp)) + (np.arange(len(hp)) > 0)
    lev = np.zeros(len(hp), int)
    for v in range(1, len(hp)): lev[v] = lev[hp[v]] + 1
    at = np.flatnonzero(deg == 8)
    print(f"hub r={r}: n={len(hp)} deg-8 vertices={at.tolist()} level={lev[at].tolist()} levels ok={np.array_equal(lev, hl)} parent<child={(hp[1:] < np.arange(1, len(hp))).all()} prefix shared={(hp[:len(p)] == p).all()} maxdeg others={np.delete(deg, at).max()} maxlevel={lev.max()} level-monotone-in-index={(np.diff(lev) >= 0).all()}")
bs = list(hub.paired_boards(3, 0.35, 8, (0, 1, 2, 4), 3))
print("tables shared on shared edges:", all(np.array_equal(x[:len(p)], y) for (_, _, b) in bs[1:] for x, y in zip(b, bs[0][2])),
      " extra tables differ across r:", not np.array_equal(bs[1][2][0][len(p):len(p)+5], bs[2][2][0][len(p):len(p)+5]),
      " sd of extra:", float(np.std(np.r_[bs[1][2][0][len(p):], bs[1][2][1][len(p):], bs[1][2][2][len(p):]])))
