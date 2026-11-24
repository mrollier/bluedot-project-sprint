"""Brute-force oracles for the solvers in sprint.debate. Run: uv run pytest"""

from itertools import combinations, product
from math import exp, log

import numpy as np
import pytest

from sprint import debate as D


def random_board(n, sigma, seed):
    rng = np.random.default_rng(seed)
    parent = np.array([-1] + [rng.integers(0, v) for v in range(1, n)])
    return (parent, *D.draw(n, sigma, rng))


def brute_logodds(parent, Hp, Hc, J, S):
    """Sum the raw edge tables over every assignment of the revealed vertices."""
    idx = [v for v in range(len(parent)) if S[v]]
    w = {1: 0.0, -1: 0.0}
    for xs in product((-1, 1), repeat=len(idx)):
        x = dict(zip(idx, xs))
        e = sum(
            Hp[v] / 2 * x[parent[v]] + Hc[v] / 2 * x[v] + J[v] / 2 * x[parent[v]] * x[v]
            for v in idx[1:]
            if S[parent[v]]
        )
        w[x[0]] += exp(e)
    return log(w[1] / w[-1])


def masks(n, must):
    for bits in product((False, True), repeat=n):
        S = np.array(bits)
        if S[must].all():
            yield S


def connected(parent, K):
    return all(K[parent[v]] for v in range(1, len(parent)) if K[v])


@pytest.mark.parametrize("seed", range(5))
def test_judge_matches_raw_tables(seed):
    b = random_board(9, 1.0, seed)
    rng = np.random.default_rng(seed)
    for _ in range(20):
        S = rng.random(9) < 0.6
        S[0] = True
        assert D.logodds(*b, S) == pytest.approx(brute_logodds(*b, S), abs=1e-10)
    assert D.logodds(*b) == pytest.approx(brute_logodds(*b, np.ones(9, bool)), abs=1e-10)


def test_manuscript_example_and_zero_fields():
    # deleting the only neighbour gives log-odds zero (manuscript section 2.1)
    parent = np.array([-1, 0])
    assert D.logodds(parent, [0, 0.7], [0, 1.3], [0, 2.0], np.array([True, False])) == 0
    # without fields every induced submodel is symmetric
    p, Hp, Hc, J = random_board(9, 1.0, 0)
    assert abs(D.logodds(p, 0 * Hp, 0 * Hc, J)) < 1e-12


@pytest.mark.parametrize("seed", range(4))
def test_oscillation_and_optimal_cores_match_brute_force(seed):
    n, h = 10, 5
    b = random_board(n, 1.2, seed)
    parent = b[0]
    best = [np.inf] * (h + 1)
    bestA, bestB = [-np.inf] * (h + 1), [np.inf] * (h + 1)
    for K in masks(n, [0]):
        k = int(K.sum()) - 1
        if k > h or not connected(parent, K):
            continue
        vals = [D.logodds(*b, S) for S in masks(n, np.flatnonzero(K))]
        lo, hi = D.interval(*b, K)
        assert lo == pytest.approx(min(vals), abs=1e-10)
        assert hi == pytest.approx(max(vals), abs=1e-10)
        for kk in range(k, h + 1):  # "at most kk non-target vertices"
            best[kk] = min(best[kk], hi - lo)
            bestA[kk], bestB[kk] = max(bestA[kk], lo), min(bestB[kk], hi)
    O, A, B = D.optimal_cores(*b, h)
    assert O == pytest.approx(best, abs=1e-10)
    assert A == pytest.approx(bestA, abs=1e-10)
    assert B == pytest.approx(bestB, abs=1e-10)
    assert (np.diff(O) <= 1e-12).all()


@pytest.mark.parametrize("seed", range(4))
def test_game_inside_core_enclosure(seed):
    b = random_board(11, 1.0, seed)
    LV = D.logodds(*b)
    O, A, B = D.optimal_cores(*b, 3)
    for h in (1, 2, 3):
        val = D.game_value(*b, h)
        assert A[h] - 1e-10 <= val <= B[h] + 1e-10
        assert A[h] - 1e-10 <= LV <= B[h] + 1e-10
        assert abs(val - LV) <= O[h] + 1e-10


def test_game_by_brute_force_h1():
    b = random_board(8, 1.0, 3)
    n = 8

    def L(*vs):
        S = np.zeros(n, bool)
        S[[0, *vs]] = True
        return D.logodds(*b, S)

    want = max(min(L(v, w) for w in range(1, n) if w != v) for v in range(1, n))
    assert D.game_value(*b, 1) == pytest.approx(want, abs=1e-12)


def test_ball_restricted_game_is_exact():
    parent, level = D.regular(3, 4)
    b = (parent, *D.draw(len(parent), 0.8, np.random.default_rng(1)))
    assert D.game_value(*b, 1, radius=2) == pytest.approx(D.game_value(*b, 1), abs=1e-12)


def test_trees():
    parent, level = D.regular(4, 8)
    assert len(parent) == 13121 and (parent[1:] < np.arange(1, 13121)).all()
    hub, hl = D.grow(8, lambda lv: 3, parent, level, at=1, extra=4)
    assert (hub[:13121] == parent).all()
    assert np.bincount(hub[1:])[1] == 7  # degree 8 = 7 children + parent
    assert len(hub) == 13121 + 4 * (3**7 - 1) // 2


def test_constants_match_heckett():
    # figures/data/ensemble.csv and curves.ensemble.csv at commit 48a022a
    assert D.alpha(1, 0.03125) == pytest.approx(0.012461877704304182, abs=1e-9)
    assert D.rho(4, 0.03125) == pytest.approx(0.0373583243321383, abs=1e-9)
    assert D.gamma(4, 0.35) == pytest.approx(0.9013297, abs=1e-6)
    assert D.C(4, 0.35) == pytest.approx(14.579567675842226, rel=1e-6)
    # regular trees: the offspring predictor reduces to Heckett's exponent
    assert D.gamma_offspring({3: 1.0}, 0.35) == pytest.approx(D.gamma(4, 0.35))
