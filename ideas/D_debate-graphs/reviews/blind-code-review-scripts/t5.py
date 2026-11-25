# proxy for the 50,000-vertex truncation: does WHERE the partial last shell sits matter for O_h?
import numpy as np
from sprint import debate as D
p, lv = D.regular(4, 6); n5 = int((lv <= 5).sum()); extra = 300; s = 2 ** -1.5
res = []
for seed in range(24):
    rng = np.random.default_rng(seed)
    b = D.draw(n5 + extra, s, rng)
    left = p[:n5 + extra]
    slots = np.sort(rng.choice(np.arange(n5, len(p)), extra, replace=False))
    unif = np.r_[p[:n5], p[slots]]
    lev = np.r_[lv[:n5], np.full(extra, 6)]
    res.append([D.optimal_cores(t, *(x[:len(t)] for x in b), 16, lev[:len(t)])[0] for t in (left, unif, p[:n5])])
m = np.array(res).mean(axis=0)
for h in (4, 8, 16):
    print(f"h={h}: mean O left-packed {m[0][h]:.5f} uniform shell {m[1][h]:.5f} no shell {m[2][h]:.5f}  rel diff left/uniform {m[0][h]/m[1][h]-1:+.2e}")
