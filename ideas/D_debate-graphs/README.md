# D. Does one hub claim break the debate guarantee?

A reproduction and stress test of Alexander Heckett's "Local Factor Graph Debate" (LessWrong, September 2026), worked out on 24–25 November 2026.

**Result in one paragraph.** The paper's numbers hold up under an independent rebuild, with a small unexplained gap (mine run about 4% lower). One heavily connected claim does not break the model's guarantee: it raises the ceiling on the judge's error by a factor set by how close the hub sits to the claim under dispute, and more evidence keeps helping at nearly the same rate. Classical results on trees and the paper's own intermediate bound already imply this, so the project is a confirmation plus a reusable solver, not a discovery. Its link to real debate safety work is real but thin.

## Where to start

| If you want | Read |
|---|---|
| The whole story in ten minutes | [report.md](report.md) |
| The one-page version, with the plan as it stood before the work | [summary.md](summary.md) |
| The model built up from a seven-fact example, then each experiment | notebooks [1](../../notebooks/01_basics_and_reproduction.ipynb), [2](../../notebooks/02_hub_kill_test.ipynb), [3](../../notebooks/03_uneven_trees.ipynb) |
| An interactive version | the web page: open [web/page.html](web/page.html) through a local web server, or the private link in the repository README |
| Slides | [deck/](deck/project/), one HTML file per slide; private link in the repository README |
| What was promised before running, and where the work departed from it | [prereg.md](prereg.md), including its amendments section |
| What independent reviewers found | [reviews/](reviews/) |
| Where this could go next, and what was wrong with the question | [extensions.md](extensions.md) |

## What is in this folder

```
report.md      the write-up: why, what was known, what I did, what is new, safety relevance, limits, next steps
summary.md     one page; result on top, original plan below
proposal.md    the plan in the course's proposal format (assumptions, first cheap test)
prereg.md      predictions and decision rules, committed before the hub experiment; amendments at the end
data/          results of the experiments (JSON summaries and the raw arrays as .npz)
figures/       figures used in the report, saved from the notebooks
web/           sources of the web page, and the built page
deck/          sources of the slide deck
reviews/       three independent reviews by separate AI agents, archived as received
```

## Code

| File | What it does |
|---|---|
| [`src/sprint/debate.py`](../../src/sprint/debate.py) | Exact solver on trees: the judge's answer, the guarantee (optimal core), the game by exhaustive search, and the paper's constants and bounds |
| [`src/sprint/plots.py`](../../src/sprint/plots.py) | Shared figure style and a tree-drawing helper for the notebooks |
| [`tests/test_debate.py`](../../tests/test_debate.py) | 18 tests against brute force on small trees |
| `experiments/01_reproduce.py` | Reproduces the paper's constants, curve, one-round game and crossing budget → `data/01_reproduce.*` |
| `experiments/01b_crossing.py` | The crossing check enlarged to 1,000 boards → `data/01b_crossing.json` |
| `experiments/02_hub.py` | One planted hub at distance 0, 1, 2 or 4 from the claim, paired with its hub-free twin; exact small games → `data/02_hub.*` |
| `experiments/03_families.py` | Five families of uneven tree at two link strengths → `data/03_families.*` |
| `experiments/04_near_claim.py` | Unplanned follow-up: the paper's degree-aware bound on every tree, hubs next to the claim, single-tree spread → `data/04_near_claim.json` |

## Rerun

```sh
uv sync
uv run pytest -q
uv run python experiments/01_reproduce.py     # roughly an hour on a 10-core laptop; downloads the paper's figure data
uv run python experiments/01b_crossing.py     # 26 minutes
uv run python experiments/02_hub.py           # roughly an hour
uv run python experiments/03_families.py      # 3 h 50 min; prints progress and resumes if stopped
uv run python experiments/04_near_claim.py    # about a minute
uv run jupyter nbconvert --to notebook --execute --inplace notebooks/0*.ipynb
```

No API calls and no GPU. The notebooks read the files in `data/`, so they run in seconds without redoing the experiments.

## Status of the claims

Every number in the report was cross-checked against `data/` by an independent agent ([reviews/2026-11-25_number-check.md](reviews/2026-11-25_number-check.md)). Three things a reader should know before relying on any of it:

1. By the letter of the pre-registered rules the hub result counted as "interesting". Reporting it as a confirmation is the author's judgement; the reasons are in the report's section 6.
2. The second experiment's departures from the plan were decided before it ran, but its script was not committed first, so that cannot be verified from the history.
3. Everything is about the model's guarantee, an upper limit. The actual game is solved only for one round on large trees and three rounds on tiny ones.
