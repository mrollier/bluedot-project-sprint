# D in one page: does AI debate break down sooner when arguments have a few hub claims everything depends on?

**Type:** research (replicate + extend; numerical) · **Base work:** [Heckett 2026, "Local Factor Graph Debate"](../../docs/papers/heckett2026-local-factor-graph-debate.md) · **Area:** scalable oversight (debate) · **Cost:** $0 (laptop CPU) · **Status:** candidate, 22 Nov 2026 · **Ancestor:** the factor-graph debate sketch in the Iliad proposal handoff (Oct 2026, private repo)

**The setting.** In debate, two AIs argue for and against a claim, and a weaker judge decides. The hope is that the honest side wins because it can always point to the evidence that matters. Heckett built a mathematical toy version. The claim is one node in a network of linked facts, a "factor graph" in which each link passes on part of a fact's influence. Debaters take turns revealing facts, h each, and the judge reasons only from what was revealed. Debaters can cherry-pick but cannot lie.

**The base result.** The judge's error shrinks as a power law in h, provided influence dies out faster than the argument branches. The condition is branching × attenuation ρ < 1: the same criticality condition as R < 1 in epidemics. The theorem depends only on the **maximum** number of links per fact. A single hub sets the bound, however rare hubs are. All of Heckett's numerical experiments use regular trees, where every fact has the same number of links. The proofs were written by Codex and Claude and are not machine-verified, and the simulation code is not released, only the figure data.

**The question.** At a fixed maximum degree, does a heterogeneous argument graph (mostly sparse, a few hubs) behave like the worst case the theorem allows, or like a sparse graph? Put differently, does real debate error depend on the degree distribution, which the bound ignores?

**What I would do.**
1. **Reimplement and replicate.** Write the induced-submodel judge and the core-routing bound with exact message passing on trees. Reproduce Heckett's regular-tree numbers from his released figure data (`curves.cores.csv`, `core_mean.json`). This doubles as an independent numerical check of AI-written proofs.
2. **Compute ρ cheaply.** ρ(d, σ) needs only 2D integrals. Check where ρ crosses 1 as maximum degree and coupling strength vary. A rough calculation suggests this happens only at maximum degree 5 or more.
3. **Heterogeneous trees.** Generate random trees with the same maximum degree but different degree distributions: all degree 8, mostly degree 3 with rare degree-8 hubs, and Poisson-like. For each, find the budget h needed to push the core-oscillation bound below 0.1, and fit the decay exponent.
4. **If time allows,** solve the real minimax debate on small trees to check that the bound tracks actual debate error.

**What I expect.** Error decays according to the typical branching (the mean excess degree, as in percolation and epidemics on networks), not the maximum. A graph with rare hubs then sits much closer to a sparse regular graph than the theorem suggests. Hubs near the target claim should matter far more than distant ones. **It would change my mind if** heterogeneous trees track the worst-case bound. Then the max-degree theorem is tight in practice, and one hub really does poison debate.

**Why it matters for AI safety.** Debate is a main proposal for overseeing AI smarter than its judges. If its error depends on the typical structure of the argument rather than its worst node, the theory is too pessimistic for realistic arguments. If it depends on the worst node, finding and handling hub claims becomes a concrete design rule for debate protocols.

**Why me, why now.** Branching against attenuation on networks with heterogeneous degree is exactly epidemic thresholds and damage spreading, the core of my PhD. It needs no API budget and no ML stack. Iliad has a debate group (Stephan Wäldchen), and Heckett is reachable.

**Honest weaknesses.**
- **Weakest fit to BlueDot's criteria.** It is far from frontier models. Making "relevance to advanced AI safety" land for a general reader takes careful writing.
- **No solver to build on.** The heavy part (the minimax game) is unreleased and expensive. Step 4 may not fit in 30 hours, so the project could end with results about the bound only.
- **A new theorem is out of reach.** In 30 hours the result is numerical evidence, not a proof.
