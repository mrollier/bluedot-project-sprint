"""Exact solvers for Heckett's local factor-graph debate on trees.

Model (Heckett 2026, manuscript.tex at commit 48a022a, sections 2-5):
- A tree of binary claims x_v in {-1,+1}, rooted at the target t = vertex 0.
- Each edge (parent p, child v) has energy  Hp/2 * x_p + Hc/2 * x_v + J/2 * x_p * x_v.
  Unary factors are zero, as in all of Heckett's experiments.
- The judge sees a revealed set S containing t and computes the target log-odds L_S
  from the *induced submodel*: only edges with both endpoints in S count.
- Game: from S = {t}, Max and Min alternate revealing vertices, h each, Max first.
  Value D = final L_S under optimal play. Error = |D - L_V|.
- Core: a connected set K containing t. osc(K) = range of L_S over all S containing K.
  O_h = min osc(K) over cores with at most h non-target vertices. Error <= O_h.

A tree is a `parent` array with parent[0] = -1 and parent[v] < v.
A board is (parent, Hp, Hc, J); entry v of Hp/Hc/J belongs to the edge v-parent[v].
"""

from functools import lru_cache
from math import exp, log, log1p, pi, sqrt

import numpy as np

LOG2 = log(2.0)


def _logcosh(y):
    y = abs(y)
    return y + log1p(exp(-2.0 * y)) - LOG2


def r(j, x):
    """Message response: log-odds passed through a coupling j from input log-odds x."""
    return _logcosh((x + j) / 2.0) - _logcosh((x - j) / 2.0)


# ---------------------------------------------------------------- trees and tables


def grow(depth, kids, parent=None, level=None, at=None, extra=0):
    """Grow a tree level by level. kids(level) = number of children of a vertex there.

    With `parent`, `level`, `at`, `extra`: append `extra` new subtrees under vertex `at`
    of an existing tree, grown by the same rule down to `depth`. Existing vertices keep
    their indices, so tables can be shared between the two trees.
    """
    if parent is None:
        parent, level, frontier = [-1], [0], [0]
    else:
        parent, level, frontier = list(parent), list(level), []
        for _ in range(extra):
            parent.append(at)
            level.append(level[at] + 1)
            frontier.append(len(parent) - 1)
    while frontier:
        nxt = []
        for v in frontier:
            if level[v] < depth:
                for _ in range(kids(level[v])):
                    parent.append(v)
                    level.append(level[v] + 1)
                    nxt.append(len(parent) - 1)
        frontier = nxt
    return np.array(parent), np.array(level)


def regular(d, depth):
    """Ball of radius `depth` in the d-regular tree: root has d children, others d-1."""
    return grow(depth, lambda lv: d if lv == 0 else d - 1)


def draw(n, sigma, rng):
    """Edge parameters. Heckett's four iid N(0, sigma^2) table entries are equivalent to
    three independent N(0, sigma^2) contrasts Hp, Hc, J (manuscript eq. contrast)."""
    return tuple(rng.normal(0.0, sigma, n) for _ in range(3))


# ---------------------------------------------------------------- judge


def logodds(parent, Hp, Hc, J, S=None):
    """Target log-odds L_S of the induced submodel. S: boolean array (None = everything)."""
    n = len(parent)
    z = [0.0] * n
    for v in range(n - 1, 0, -1):
        p = parent[v]
        if S is None or (S[v] and S[p]):
            z[p] += Hp[v] + r(J[v], z[v] + Hc[v])
    return z[0]


def _free(parent, Hp, Hc, J):
    """Message interval [lo, hi] of each vertex when it and its subtree are unconstrained:
    the vertex may be absent (message 0) or present with any revealed set below it."""
    n = len(parent)
    zlo, zhi = [0.0] * n, [0.0] * n
    flo, fhi = [0.0] * n, [0.0] * n
    for v in range(n - 1, 0, -1):
        a = Hp[v] + r(J[v], zlo[v] + Hc[v])
        b = Hp[v] + r(J[v], zhi[v] + Hc[v])
        flo[v], fhi[v] = min(0.0, a, b), max(0.0, a, b)
        zlo[parent[v]] += flo[v]
        zhi[parent[v]] += fhi[v]
    return flo, fhi


def interval(parent, Hp, Hc, J, K):
    """Completion interval [a_K, b_K] of a core K (boolean array, connected, contains 0)."""
    n = len(parent)
    zlo, zhi = [0.0] * n, [0.0] * n
    for v in range(n - 1, 0, -1):
        a = Hp[v] + r(J[v], zlo[v] + Hc[v])
        b = Hp[v] + r(J[v], zhi[v] + Hc[v])
        lo, hi = (min(a, b), max(a, b)) if K[v] else (min(0.0, a, b), max(0.0, a, b))
        zlo[parent[v]] += lo
        zhi[parent[v]] += hi
    return zlo[0], zhi[0]


# ---------------------------------------------------------------- optimal cores


def _prune(c):
    """Keep intervals that contain no other interval (inclusion-minimal). A nested
    interval stays nested under sums and monotone maps, so wider ones can never win."""
    if len(c) == 1:
        return c
    c.sort(key=lambda t: (-t[0], t[1]))
    out, best = [], float("inf")
    for lo, hi in c:
        if hi < best:
            out.append((lo, hi))
            best = hi
    return out


def _sum_pruned(fa, fb):
    """All pairwise sums of two frontiers, pruned (numpy version of the same rule)."""
    a, b = np.array(fa), np.array(fb)
    lo = (a[:, None, 0] + b[None, :, 0]).ravel()
    hi = (a[:, None, 1] + b[None, :, 1]).ravel()
    order = np.lexsort((hi, -lo))
    lo, hi = lo[order], hi[order]
    best = np.minimum.accumulate(hi)
    keep = np.r_[True, hi[1:] < best[:-1]]
    return list(zip(lo[keep].tolist(), hi[keep].tolist()))


def optimal_cores(parent, Hp, Hc, J, h, level=None):
    """Exact tree knapsack. Returns arrays over k = 0..h (core has k non-target vertices):
    O[k]  = smallest oscillation of such a core,
    A[k]  = largest lower end a_K   (Max can force at least this),
    B[k]  = smallest upper end b_K  (Min can force at most this).
    So the game value D_2k lies in [A[k], B[k]], a tighter enclosure than O[k] alone.
    """
    n = len(parent)
    if level is None:
        level = np.zeros(n, dtype=int)
        for v in range(1, n):
            level[v] = level[parent[v]] + 1
    flo, fhi = _free(parent, Hp, Hc, J)
    # acc[v][j]: frontier of input intervals at v using j core vertices strictly below v
    acc = [None] * n
    for v in range(n - 1, -1, -1):
        mine = acc[v] or [[(0.0, 0.0)]]
        acc[v] = None
        if v == 0:
            root = mine
            break
        # message frontiers of v by number k of core vertices in its subtree (v included)
        hp, hc, j = Hp[v], Hc[v], J[v]
        msgs = [[(flo[v], fhi[v])]]
        for front in mine:
            out = []
            for zlo, zhi in front:
                a, b = hp + r(j, zlo + hc), hp + r(j, zhi + hc)
                out.append((a, b) if a <= b else (b, a))
            msgs.append(_prune(out))
        # knapsack-merge into the parent; a core vertex at level L leaves h - L for below
        p = parent[v]
        cap = h - level[p]
        if cap < 0:
            continue
        old = acc[p] or [[(0.0, 0.0)]]
        new = [[] for _ in range(min(cap, len(old) - 1 + len(msgs) - 1) + 1)]
        for jj, fa in enumerate(old):
            for k, fb in enumerate(msgs):
                if jj + k >= len(new):
                    break
                tgt = new[jj + k]
                if len(fa) == 1:
                    a0, a1 = fa[0]
                    tgt.extend([(a0 + b0, a1 + b1) for b0, b1 in fb])
                elif len(fa) * len(fb) < 64:
                    tgt.extend([(a0 + b0, a1 + b1) for a0, a1 in fa for b0, b1 in fb])
                else:
                    tgt.extend(_sum_pruned(fa, fb))
        acc[p] = [_prune(c) for c in new]
    O, A, B = np.empty(h + 1), np.empty(h + 1), np.empty(h + 1)
    for k in range(h + 1):
        f = root[min(k, len(root) - 1)]
        O[k] = min(hi - lo for lo, hi in f)
        A[k] = max(lo for lo, _ in f)
        B[k] = min(hi for _, hi in f)
    return O, A, B


# ---------------------------------------------------------------- exact game


def game_value(parent, Hp, Hc, J, h, radius=None):
    """Exact minimax value D_2h by memoised search over revealed sets. Small trees only.

    `radius`: restrict moves to the ball of that radius plus 2h 'pass' moves. Exact when
    radius >= 2h (a deeper vertex can never get connected to the target in 2h reveals)
    and the tree has at least 2h vertices outside the ball to serve as passes.
    """
    if radius is not None:
        level = np.zeros(len(parent), dtype=int)
        for v in range(1, len(parent)):
            level[v] = level[parent[v]] + 1
        keep = np.flatnonzero(level <= radius)
        assert len(parent) - len(keep) >= 2 * h, "not enough outside vertices to pass on"
        new = {v: i for i, v in enumerate(keep)}
        parent = [-1] + [new[parent[v]] for v in keep[1:]] + [0] * (2 * h)
        zeros = [0.0] * (2 * h)  # a pass = a child of t with an all-zero table
        Hp, Hc, J = (list(np.asarray(x)[keep]) + zeros for x in (Hp, Hc, J))
    n = len(parent)
    assert 2 * h <= n - 1

    def L(mask):
        z = [0.0] * n
        for v in range(n - 1, 0, -1):
            p = parent[v]
            if mask >> v & 1 and mask >> p & 1:
                z[p] += Hp[v] + r(J[v], z[v] + Hc[v])
        return z[0]

    @lru_cache(maxsize=None)
    def val(mask, left):
        if left == 0:
            return L(mask)
        vals = [val(mask | 1 << v, left - 1) for v in range(1, n) if not mask >> v & 1]
        return max(vals) if left % 2 == 0 else min(vals)

    return val(1, 2 * h)


# ---------------------------------------------------------------- theory constants


_leggauss = lru_cache(maxsize=None)(np.polynomial.legendre.leggauss)


@lru_cache(maxsize=None)
def alpha(m, sigma, n0=600, n1=3000):
    """alpha_m(sigma) = E f_{sigma|Z0|}(sqrt(m) sigma Z1): mean slope of the response
    when its input carries m fresh Gaussian fields (manuscript eq. alpha)."""
    x0, w0 = _leggauss(n0)
    x1, w1 = _leggauss(n1)
    z0, w0 = 5.0 * (x0 + 1.0), 5.0 * w0 * 2.0 * np.exp(-(5.0 * (x0 + 1.0)) ** 2 / 2) / sqrt(2 * pi)
    z1, w1 = 10.0 * x1, 10.0 * w1 * np.exp(-(10.0 * x1) ** 2 / 2) / sqrt(2 * pi)
    j = sigma * z0[:, None]
    x = sqrt(m) * sigma * z1[None, :]
    f = 0.5 * (np.tanh((x + j) / 2) - np.tanh((x - j) / 2))
    return float(w0 @ f @ w1)


def g(sigma):
    """Mean reach of one edge, E I_e."""
    return (2 + sqrt(2)) * sigma / sqrt(pi)


def rho(d, sigma):
    return max((m - 1) * alpha(m, sigma) for m in range(2, d + 1))


def gamma(d, sigma):
    """Heckett's exponent from the maximum degree (predictor P0)."""
    return log(1 / rho(d, sigma)) / log(d - 1)


def C(d, sigma):
    rh, gm = rho(d, sigma), gamma(d, sigma)
    return alpha(1, sigma) * g(sigma) * d * (d - 1) / rh**2 * (d / (d - 2)) ** gm


def gamma_offspring(law, sigma):
    """Predictor P1: the same argument with the offspring law {k: prob} of a random tree.
    Each generation multiplies the routed bound by E[k alpha_{k+1}] and the ball by E[k]."""
    mu = sum(k * p for k, p in law.items())
    rbar = sum(p * k * alpha(k + 1, sigma) for k, p in law.items())
    return log(1 / rbar) / log(mu)


def ball_bound(parent, level, sigma):
    """Predictor P2: Heckett's degree-aware mean bound (eq. mean-routing) for the ball
    cores of this particular tree. Returns (h, bound) per radius R = 0..max level."""
    n = len(parent)
    kids = np.bincount(parent[1:], minlength=n)
    out = []
    for R in range(int(level.max()) + 1):
        e = np.zeros(n)  # expected output width of each state
        for v in range(n - 1, 0, -1):
            if level[v] > R:
                continue
            if level[v] == R:  # boundary state: only the arrival edge is fresh
                e[v] = alpha(1, sigma) * kids[v] * g(sigma)
            else:
                e[v] = alpha(int(kids[v]) + 1, sigma) * e[v]
            e[parent[v]] += e[v]
        bound = e[0] if R > 0 else kids[0] * g(sigma)
        out.append((int((level <= R).sum()) - 1, float(bound)))
    return out
