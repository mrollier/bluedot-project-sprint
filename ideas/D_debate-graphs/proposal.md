# D. Debate on uneven argument trees

**Type:** research (replicate + extend; numerical) · **Base work:** [Heckett 2026, "Local Factor Graph Debate"](../../docs/papers/heckett2026-local-factor-graph-debate.md), manuscript and figure data at [github.com/bushwallyta271828/LocalFactorGraphDebate](https://github.com/bushwallyta271828/LocalFactorGraphDebate)

## Understanding the base (exercise 1/4, <200 words)
- **Problem.** Debate is a proposal for overseeing AI that knows more than its judge: two AIs argue, a weaker judge decides. Whether the judge ends up near the truth depends on how much evidence the debaters must show. Heckett's model puts a number on that.
- **Approach.** Claims are nodes in a network; each link passes part of one claim's influence to the next. Two debaters take turns revealing claims, h each. They can cherry-pick but cannot lie. The judge reasons only from what was revealed. Heckett proves the judge's error falls as a power of h whenever influence fades along a path faster than the network branches (ρ < 1), and checks it on regular trees, where every claim has the same number of links.
- **Key assumptions.** The judge ignores unrevealed claims instead of guessing about them. Debaters play optimally and know everything. Link strengths are random. The theorem uses only the *largest* number of links any claim has. If real arguments are uneven (a few hub claims, many minor ones), the theorem may be far too pessimistic, or the hubs may be exactly where debate fails.

## Three directions (exercise 1/4)
1. **Uneven trees at a fixed maximum degree**: does the bound, and the game itself, follow the typical branching or the worst hub? Chosen.
2. **The non-local regime (ρ > 1)**: where Heckett's theorem is silent. Does error still fall? Folded into Stage 2 as one condition.
3. **A bridge to real judges**: estimate link strengths from an LLM's beliefs about pairs of claims. Only if 1 gives something worth connecting.

## Project summary (exercise 2/1, 3–5 sentences)
Heckett's debate model says how many facts two debaters must reveal before a judge's answer is reliable, but his theorem looks only at the most-connected claim and his experiments only at perfectly even trees. I rebuild his unreleased solver, check it against his published numbers, and then ask what one hub claim near the question does to the guarantee and to the actual game. Classical results on trees (Lyons 1989, 1990) already imply that the *threshold* depends on average branching, not the maximum, so that part is the baseline, not the finding. What is open is the size of the hub effect at realistic budgets and whether the game follows the bound at all.

## What needs to be true (exercise 2/2, at least five)
| Assumption | About | Matters if wrong? | Uncertainty | Cheapest check |
|---|---|---|---|---|
| My solver computes what Heckett's did | method | kills | medium | brute-force tests on 10-vertex trees; reproduce his constants and core curve |
| His figure data are right | existing work | kills | low | independent reproduction is itself the check |
| The question is not already answered | existing work | kills | medium | literature search; read Lyons 1989/1990 and his manuscript's intermediate bound |
| The core bound says something about the game | method | adjusts | **high** (published game error is 2.6–23× below the bound) | exact games on small trees, exact one-round game on large ones |
| Depth-8 trees are deep enough for h ≤ 64 | data | adjusts | medium | share of the optimal core at the deepest level |
| A random tree with Gaussian links says anything about real arguments | impact | adjusts | high | not checkable in this sprint; stated as a limit |
| The exact optimiser stays fast enough off regular trees | tools | adjusts | low | timing: 23 s per board at h = 64 |

## First cheap test (exercise 2/3)
- **Test:** plant one degree-8 hub in a regular degree-4 tree at distance 0, 1, 2 or 4 from the claim, same random links elsewhere, and compare the bound and the exact small game with and without it.
- **Prediction and why:** written down in [prereg.md](prereg.md) before running. One hub does not change the branching number, so the long-run exponent should not change. Heckett's own intermediate bound predicts a constant-factor penalty that falls off quickly with distance (about 1.5× one step away, 1.1× two steps away at equal budget). I expect the optimal core to do no worse than that.
- **Result that would change course:** no measurable effect beyond the claim's own neighbours (stop D); or an effect outside what the paper bound predicts, or a game that moves the other way (go deeper).

## Closest existing work
- [heckett2026-local-factor-graph-debate](../../docs/papers/heckett2026-local-factor-graph-debate.md): regular trees only; uneven degree untested; solver unreleased.
- [lyons1989-ising-percolation-trees](../../docs/papers/lyons1989-ising-percolation-trees.md), [lyons1990-random-walks-percolation-trees](../../docs/papers/lyons1990-random-walks-percolation-trees.md): the critical point on an irregular tree is set by its branching number. Leaves open: random fields, signed links, finite budgets, and the game.
- [evans2000-broadcasting-trees-ising](../../docs/papers/evans2000-broadcasting-trees-ising.md): the average-case (reconstruction) threshold, which would be the relevant one for a judge who guesses about what is hidden.

## Plan (about 30 hours)
| Week (discussion) | Step | Done when |
|---|---|---|
| 1 (22 Nov) | Pick base, understand it, three directions | summary and this proposal |
| 2 (29 Nov) | Solver, tests, reproduction, hub kill test | `01_reproduce.json` passes prereg; go/no-go memo |
| 3 (6 Dec) | Stage 2 families if warranted; otherwise start writing | `03_families.json` or a decision to stop |
| 4 (13 Dec) | Report, page and slides drafted and reviewed | link shared |
| 5 (20 Dec) | Publish, submit | form sent |

## Against the evaluation criteria (5/1)
- **Clarity:** "If an argument has one claim that everything hangs on, does debate need many more rounds to get the judge to the right answer?"
- **Relevance to AI safety:** debate is a main scalable-oversight proposal and part of the UK AISI alignment agenda. A safety case built on debate needs to know how much evidence is enough; this model is one of the few places that question has a number, and its only theorem ignores the shape of the argument.
- **Quality:** exact solvers tested against brute force; predictions and decision rules fixed before the runs; an independent reproduction of AI-written mathematics; plain statement of what was already known.

## Compute and cost
Laptop CPU, $0. No API calls unless the LLM-judge bridge is added.
