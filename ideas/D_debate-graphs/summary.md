# D in one page: does AI debate break down sooner when arguments have a few hub claims everything depends on?

**Type:** research (replicate + extend; numerical) · **Base work:** [Heckett 2026, "Local Factor Graph Debate"](../../docs/papers/heckett2026-local-factor-graph-debate.md) · **Area:** scalable oversight (debate) · **Cost:** $0 (laptop CPU) · **Status:** worked out 24 Nov 2026, see the [report](report.md) · **Ancestor:** the factor-graph debate sketch in the Iliad proposal handoff (Oct 2026, private repo)

**Result (24 Nov 2026).** The question below has a mild and mostly classical answer. Full account in the [report](report.md); step by step in notebooks [1](../../notebooks/01_basics_and_reproduction.ipynb), [2](../../notebooks/02_hub_kill_test.ipynb) and [3](../../notebooks/03_uneven_trees.ipynb).

- **The paper's numbers hold up.** A solver rebuilt from the manuscript matches Heckett's constants to 11 digits and his curves within 0.7 standard errors. My values run about 4% low in two independent samples (about 2 standard errors). That gap is unexplained.
- **One hub does not poison debate.** It raises the guarantee (the ceiling on the judge's error) by a factor set by its position. At 64 reveals: 3.9 times worse when the hub is the claim itself, 1.7 times one step away, 1.2 times two steps away, under 1% four steps away. The rate at which more evidence helps barely changes.
- **This was already on paper.** Lyons's results on trees (branching number, not maximum degree) and Heckett's own degree-aware intermediate bound imply it. The bound predicts the measured factors within 9%.
- **On trees that are uneven throughout,** the average branching decides, not the largest fact. At equal average, uneven trees do as well as even ones or better on average, but single trees range from 8 times better to 3.6 times worse. What matters most is how many hubs sit right next to the claim.
- **Safety relevance: real but thin.** The model cannot express lying or hidden flaws, and studies with language-model judges do not show the steady gain from more rounds that it assumes.

Everything below is the plan as written on 22 Nov, before the work. Step 2's guess ("ρ crosses 1 only at maximum degree 5 or more") and the expectation paragraph held up; "no solver to build on" no longer applies.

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
