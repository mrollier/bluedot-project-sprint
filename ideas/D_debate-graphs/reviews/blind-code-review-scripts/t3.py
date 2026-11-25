import itertools
import numpy as np
from math import sqrt, pi, atan, log, exp
from functools import lru_cache
from sprint import debate as D

# --- does the default path actually reach the numpy branch on the mid-size test?
calls = []
orig = D._sum_pruned
D._sum_pruned = lambda fa, fb: (calls.append(len(fa) * len(fb)), orig(fa, fb))[1]
r2 = np.random.default_rng(1); n = 400
parent = np.array([-1] + [int(r2.integers(max(0, v - 12), v)) for v in range(1, n)])
b = D.draw(n, 1.0, r2); D.optimal_cores(parent, *b, 40)
print("numpy-branch calls:", len(calls), "largest product:", max(calls) if calls else None)
D._sum_pruned = orig

# --- game with radius: own minimax on raw induced-model enumeration, lazily per S
def rawL(parent, Hp, Hc, J, S):
    idx = sorted(S); w = [0.0, 0.0]
    for xs in itertools.product((1, -1), repeat=len(idx)):
        x = dict(zip(idx, xs))
        e = sum(Hp[v]/2*x[parent[v]] + Hc[v]/2*x[v] + J[v]/2*x[v]*x[parent[v]] for v in idx if v and parent[v] in x)
        w[x[0] < 0] += exp(e)
    return log(w[0] / w[1])
def my_game(parent, Hp, Hc, J, h):
    n = len(parent)
    @lru_cache(maxsize=None)
    def val(S, moves):
        if moves == 2 * h: return rawL(parent, Hp, Hc, J, S)
        vs = [val(S | {v}, moves + 1) for v in range(1, n) if v not in S]
        return max(vs) if moves % 2 == 0 else min(vs)
    return val(frozenset([0]), 0)

# passing strictly optimal: chain 0-1-2-3-4-5-6, vertex 1 hurts Max, vertex 2 makes it worse
parent = np.array([-1, 0, 1, 2, 3, 4, 5])
Hp = np.array([0, -1.0, 2.0, .3, .1, .2, .3]); Hc = np.array([0, 0.5, .4, -.2, .1, .3, .2]); J = np.array([0, 1.5, 1.0, .7, -.4, .5, .2])
full = my_game(parent, Hp, Hc, J, 1)
m1 = rawL(parent, Hp, Hc, J, {0, 1}); m12 = rawL(parent, Hp, Hc, J, {0, 1, 2})
print(f"pass case: L{{0,1}}={m1:.4f} L{{0,1,2}}={m12:.4f}; full game={full:.6f} (pass optimal iff = min(L01,0) > L012); "
      f"code full={D.game_value(parent, Hp, Hc, J, 1):.6f} code radius=2: {D.game_value(parent, Hp, Hc, J, 1, radius=2):.6f}")
worst = 0; npass = 0
for seed in range(40):
    rng = np.random.default_rng(seed)
    for h, n in ((1, 11), (2, 13)):
        # deep-ish trees so that >= 2h vertices lie outside the radius-2h ball
        while True:
            par = np.array([-1] + [int(rng.integers(max(0, v - 2), v)) for v in range(1, n)])
            lev = np.zeros(n, int)
            for v in range(1, n): lev[v] = lev[par[v]] + 1
            if (lev > 2 * h).sum() >= 2 * h: break
        b = D.draw(n, (0.5, 1.5)[seed % 2], rng)
        want = my_game(par, *b, h)
        got = D.game_value(par, *b, h, radius=2 * h)
        worst = max(worst, abs(want - got), abs(D.game_value(par, *b, h) - want))
        # is Max's optimal first move necessarily a pass? compare with best in-ball first move at h=1
        if h == 1:
            inball = max(min(rawL(par, *b, {0, v, w}) for w in range(1, n) if w != v) for v in range(1, n) if lev[v] <= 2)
            npass += inball < want - 1e-9
print("radius-restricted vs own full minimax, max abs diff:", worst, "| h=1 boards where passing is strictly optimal for Max:", npass, "/ 40")
# radius < 2h is NOT exact (sanity that the test has teeth)
print("radius=1,h=1 differs somewhere:", any(abs(D.game_value(p_, *b_, 1, radius=1) - D.game_value(p_, *b_, 1)) > 1e-9
      for p_, b_ in [((lambda g: (np.array([-1] + [int(g.integers(max(0, v - 2), v)) for v in range(1, 11)]), D.draw(11, 1.0, g)))(np.random.default_rng(s))) for s in range(10)]))

# --- alpha: Monte Carlo and fine trapezoid, limits
rng = np.random.default_rng(0)
z0 = np.abs(rng.normal(size=2_000_000)); z1 = rng.normal(size=2_000_000)
def fine(m, s):
    a = np.linspace(0, 10, 2001); x = np.linspace(-10, 10, 80001)
    tot = np.empty(len(a))
    for i, ai in enumerate(a):
        j = s * ai; y = sqrt(m) * s * x
        f = np.sinh(min(j, 700)) / (np.cosh(np.clip(y, -700, 700)) + np.cosh(min(j, 700))) if j < 700 else (np.abs(y) < j).astype(float)
        tot[i] = np.trapezoid(f * np.exp(-x**2 / 2), x) / sqrt(2 * pi)
    return np.trapezoid(tot * 2 * np.exp(-a**2 / 2), a) / sqrt(2 * pi)
for m, s in ((1, 0.35), (4, 0.35), (8, 0.35), (1, 1.0), (4, 1.0), (8, 1.0), (1, 0.03125), (3, 32.0), (8, 32.0)):
    j = s * z0; x = sqrt(m) * s * z1
    f = 0.5 * (np.tanh((x + j) / 2) - np.tanh((x - j) / 2))
    print(f"alpha({m},{s}) code={D.alpha(m, s):.7f}  MC={f.mean():.5f}+-{f.std()/sqrt(len(f)):.5f}  trapz={fine(m, s):.7f}  sigma->inf limit={2/pi*atan(1/sqrt(m)):.5f}")
print("rho(4,.35)=", D.rho(4, .35), "3*alpha4=", 3 * D.alpha(4, .35), "; rho(4,1)=", D.rho(4, 1.0), "3*alpha4=", 3 * D.alpha(4, 1.0), "; rho(8,1)=", D.rho(8, 1.0), "7*alpha8(1)=", 7 * D.alpha(8, 1.0), "7*alpha8(.35)=", 7 * D.alpha(8, .35))
d, s = 4, 0.35
rho = max((m - 1) * D.alpha(m, s) for m in range(2, d + 1)); gam = log(1 / rho) / log(d - 1)
print("gamma", gam, D.gamma(d, s), "C", D.alpha(1, s) * (2 + sqrt(2)) * s / sqrt(pi) * d * (d - 1) / rho**2 * (d / (d - 2))**gam, D.C(d, s), "(manuscript: 14.57957, 0.9013297)")

# --- ball_bound: independent path-product enumeration of eq. (mean-routing)
def my_ball(parent, sigma, R):
    n = len(parent); lev = np.zeros(n, int); ch = [[] for _ in range(n)]
    for v in range(1, n): lev[v] = lev[parent[v]] + 1; ch[parent[v]].append(v)
    tot = 0.0
    for v in range(n):
        if lev[v] != R: continue
        prod, u = 1.0, v
        while u != 0:  # nonempty prefixes P' <= P; m = non-gate incident edges
            m = 1 if lev[u] == R else 1 + len(ch[u])
            prod *= D.alpha(m, sigma); u = parent[u]
        tot += len(ch[v]) * prod   # one gate per child outside the ball
    return int((lev <= R).sum()) - 1, D.g(sigma) * tot
mxd = 0
rng = np.random.default_rng(3)
for t in range(20):
    n = 60
    par = np.array([-1] + [int(rng.integers(max(0, v - 9), v)) for v in range(1, n)])
    lev = np.zeros(n, int)
    for v in range(1, n): lev[v] = lev[par[v]] + 1
    got = D.ball_bound(par, lev, 0.6)
    for R, (hh, bb) in enumerate(got):
        w = my_ball(par, 0.6, R); assert w[0] == hh; mxd = max(mxd, abs(w[1] - bb))
print("ball_bound vs path enumeration on random non-BFS trees: max abs diff", mxd)
p, lv = D.regular(4, 6); bb = D.ball_bound(p, lv, 0.35)
thm = [(4 * (3**R - 1) // 2, 4 * D.g(.35) * (1 if R == 0 else 3 * D.alpha(1, .35) * (3 * D.alpha(4, .35))**(R - 1))) for R in range(6)]
print("regular-4 ball_bound vs d g q a1 (q a_d)^(R-1):", max(abs(a[1] - b[1]) for a, b in zip(bb, thm)), [a[0] for a in bb], [b[0] for b in thm], "last:", bb[-1])
import importlib.util
spec = importlib.util.spec_from_file_location("hub", "experiments/02_hub.py"); hub = importlib.util.module_from_spec(spec); spec.loader.exec_module(hub)
p, lv = D.regular(4, 8); base = D.ball_bound(p, lv, .35)
for r in (0, 1, 2, 4):
    hb = D.ball_bound(*hub.hub_tree(p, lv, r, 8), .35)
    mine_ = [my_ball(hub.hub_tree(p, lv, r, 8)[0], .35, R) for R in (r, r + 1, 5)]
    print(f"hub r={r}: same-radius ratios R=1..7:", [round(hb[R][1] / base[R][1], 3) for R in range(1, 8)], "own check ok:", all(abs(mine_[i][1] - hb[R][1]) < 1e-12 for i, R in enumerate((r, r + 1, 5))),
          "matched-budget P2 h=10,30,64:", [round(hub.p2_matched(r, h), 3) for h in (10, 30, 64)])
