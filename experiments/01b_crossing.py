"""Follow-up to 01_reproduce.py: enlarge the "crossing" sample from 300 to 1,000 boards.

Why: my reproduction is 1 to 6% below Heckett's published curve at every budget. On 128 boards
that is inside the noise. His heatmap cell d=4, sigma=0.3536 is an independent sample of 1,000
boards, so matching its size gives a sharper test of whether the gap is real.

    uv run python experiments/01b_crossing.py [draws=1000]

Reuses the first 300 boards from 01_reproduce.npz, computes the rest (about 9 CPU-seconds per
board, 15 to 25 minutes on a 10-core laptop), prints progress, and keeps finished boards in
results/ so a stopped run resumes. Writes ideas/D_debate-graphs/data/01b_crossing.json.
"""

import importlib.util
import json
import sys
from multiprocessing import Pool
from pathlib import Path

import numpy as np

spec = importlib.util.spec_from_file_location("reproduce", Path(__file__).with_name("01_reproduce.py"))
R = importlib.util.module_from_spec(spec)
spec.loader.exec_module(R)
CACHE = R.ROOT / "results" / "01b_cache"


def board(seed):
    f = CACHE / f"{seed}.npy"
    if not f.exists():
        tmp = CACHE / f"{seed}.tmp.npy"
        np.save(tmp, R.crossing_board(seed))
        tmp.replace(f)
    return np.load(f)


if __name__ == "__main__":
    draws = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
    CACHE.mkdir(parents=True, exist_ok=True)
    old = np.load(R.OUT / "01_reproduce.npz")["cross"]  # seeds 0..299
    new = []
    with Pool() as pool:
        for k, x in enumerate(pool.imap(board, range(len(old), draws), chunksize=1), 1):
            new.append(x)
            if k % 50 == 0:
                print(f"{k} of {draws - len(old)} new boards done", flush=True, file=sys.stderr)
    cross = np.vstack([old, *new]) if new else old
    cell = next(c for c in json.load(open(R.HECKETT / "core_mean.json")) if c["cell"] == "d4-s14")
    h = cell["h_upper"]
    m, sd = cross[:, h].mean(), cross[:, h].std(ddof=1)
    lo, hi = cell["mean_width_lower"], cell["mean_width_upper"]
    # his standard error is not published; assume his boards scatter like mine
    se = sd * np.sqrt(1 / len(cross) + 1 / cell["draws"])
    mean = cross.mean(axis=0)
    res = {"draws": len(cross), "h": h, "ours_mean": m, "ours_se": sd / np.sqrt(len(cross)),
           "published_mean_range": [lo, hi], "published_draws": cell["draws"],
           "gap_percent_vs_lower": 100 * (m / lo - 1), "gap_percent_vs_upper": 100 * (m / hi - 1),
           "z_vs_lower": (m - lo) / se, "z_vs_upper": (m - hi) / se,
           "ours_first_h_below_0.1": int(np.argmax(mean <= 0.1)), "published_h": cell["h_upper"],
           "first_300_only": {"mean": cross[:300, h].mean(), "se": cross[:300, h].std(ddof=1) / np.sqrt(300)}}
    (R.OUT / "01b_crossing.json").write_text(json.dumps(res, indent=1, default=float))
    print(json.dumps(res, indent=1, default=float))
