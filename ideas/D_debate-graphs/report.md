# Does one hub claim break the debate guarantee?

**A reproduction and stress test of Heckett's "Local Factor Graph Debate".** BlueDot Technical AI Safety Project Sprint, candidate D. Draft of 24 November 2026.

Companion material: [notebook 1](../../notebooks/01_basics_and_reproduction.ipynb) (the model from scratch, and the reproduction), [notebook 2](../../notebooks/02_hub_kill_test.ipynb) (one planted hub), [notebook 3](../../notebooks/03_uneven_trees.ipynb) (uneven trees), the [pre-registration](prereg.md), and an interactive web page and a short slide deck (links in the repository README).

## The short version

Debate is a proposal for supervising an AI that knows more than its judge. Heckett's model is a toy version of it that says how much evidence two debaters must reveal before the judge's answer can be trusted. Its headline theorem depends only on the most connected claim in the whole argument, which suggests that one "hub" claim anywhere could ruin the guarantee.

**It does not, and that is not a surprise.** The model's *guarantee* is a ceiling on how far the judge can end up from the truth; smaller is better. One hub raises that ceiling by a factor, and the factor depends almost entirely on how close the hub is to the claim under dispute. At 64 reveals per debater: about 3.9 times higher when the hub is the claim itself, 1.7 times one step away, 1.2 times two steps away, under 1% four steps away. The factor was still creeping up at the largest budget I ran (2 to 3% per doubling), but a short argument caps it, and the rate at which more evidence helps stays close to what it was.

Classical results on trees, and the paper's own intermediate working, already imply this. So I report the project as a **confirmation, not a discovery**. That is my judgement and not the verdict of the rules I fixed in advance: by their letter the result counted as "interesting", because three triggers fired. Each turned out to be small or a flaw in how I wrote the rule (section 6).

What the project contributes:

1. An **independent check** of the paper's numbers. They hold up, with a small unexplained gap: mine run about 4% lower (section 3.2). The paper's proofs were written by AI systems and its simulation code is not released.
2. An **open, tested solver** for the model.
3. **Measured sizes** for the hub effect, a check that the actual game moves with the guarantee, and a simple rule of thumb.
4. A check on **fully uneven trees**, with one modest observation of its own.

A second experiment made the whole tree uneven instead of planting one hub. The picture is the same. Kinds of tree with the same most-connected fact, which the theorem treats as identical, differ ninefold in their guarantee, and far more once a densely branching kind is included. Averaged over trees, uneven families are no worse than even ones with the same average branching when links are weak, and 11 to 32% better when links are strong. But the average hides most of the story. Individual uneven trees range from 8 times better to 3.6 times worse than the even tree, depending on how many hubs happen to sit next to the claim (an unplanned analysis).

**The one-line summary:** at the budgets tested, the guarantee is set by how much of the argument hangs off the first few steps around the claim. The costly case is a hub at the claim or right next to it. The most connected fact anywhere is the wrong thing to look at, and the tree-wide average is only a rough guide.

## 1. Why this question

In debate, two AIs argue opposite sides of a question and a weaker judge decides. The hope is that truth is easier to defend than a lie, so the judge ends up near the truth without understanding everything.

Debate is not a fringe idea. It goes back to [Irving, Christiano and Amodei (2018)](../../docs/papers/irving2018-ai-safety-via-debate.md), the UK AI Security Institute's alignment team has built its [research agenda](../../docs/papers/hilton2025-aisi-alignment-agenda.md) around it, and the same team has written a [sketch of a safety case](../../docs/papers/buhl2025-debate-safety-case-sketch.md) for an AI system trained by debate.

Anyone relying on debate needs to know how much evidence must come out before the judge can be trusted. Heckett's model ([note](../../docs/papers/heckett2026-local-factor-graph-debate.md)) is one of the few places where that question gets a number:

- An argument is a network of yes-or-no facts. One of them is the **claim** under dispute. Each link says how two facts bear on each other.
- Two debaters take turns revealing facts, **h** each. One wants the judge's belief in the claim high, the other low. They can choose what to show. They cannot change what a link says. So they can cherry-pick but not lie.
- The **judge** reasons only from revealed facts, and uses a link only when both of its ends are revealed.
- The **debate error** is the gap between where the judge ends up and where the judge would be with everything revealed. It is measured in log-odds: an error of 0.7 means the judge's odds are off by a factor of two.
- Link values are drawn at random. A number **σ** sets their typical strength: σ = 0.35 is the paper's main case, σ = 1 is a strong-link case used later.

Heckett proves that the error shrinks like a power of the budget h, as long as influence fades along a path faster than the network branches. He calls the product of the two ρ; the condition is ρ < 1. With four links per fact and typical link strength, ρ = 0.37 and the power is 0.90: doubling the budget roughly halves the error.

The theorem uses the **largest** number of links any fact has. With eight links, ρ = 0.80 and the power is 0.11: doubling the budget buys about 8%. Read literally, giving one fact out of thirteen thousand eight links instead of four cuts the promise from 0.90 to 0.11. His experiments only cover regular trees, where every fact has the same number of links. Real arguments are uneven. Hence the question.

A fairness note. The theorem is a sufficient condition, not a prediction. The manuscript itself says that a failed certificate "has not established nonlocality or nonconvergence". So the question is not whether the paper is wrong. It is how much is lost by leaning on the headline theorem when the argument is uneven.

## 2. What was already known

I checked this before running anything, and it changed the project.

| Already known | Source |
|---|---|
| On an uneven tree, whether far-away influence reaches the root depends on the tree's *branching number*, which for a random tree is the average number of children, not the maximum. One hub does not change it. | [Lyons 1990](../../docs/papers/lyons1990-random-walks-percolation-trees.md), Theorem 6.2 and Proposition 6.4; [Lyons 1989](../../docs/papers/lyons1989-ising-percolation-trees.md), Theorems 1.1 and 2.1 |
| One step before his final theorem, Heckett's own bound uses the actual number of links (the *degree*) of each fact. Only the last step replaces them with the worst case. I call this the **degree-aware bound** below. | Heckett's manuscript, the "mean-routing" bound |

So "the max-degree theorem is too pessimistic on uneven trees" follows on paper. It is **not** a finding of this project. The classical results do not cover this exact model (they have no random fields, no links of both signs, no finite budget and no game), so three things were still open:

1. How big the hub cost is at realistic budgets, and how fast it dies off with distance.
2. Whether a cleverly shaped set of reveals can dodge the hub.
3. Whether the actual game, not just the guarantee, feels the hub. In Heckett's published data the real error is 2.6 to 23 times smaller than the guarantee, so one moving does not prove the other moves.

## 3. What I did

### 3.1 Rebuilt the solver

The code is [`src/sprint/debate.py`](../../src/sprint/debate.py), about 300 lines. It computes, exactly, on trees:

- the judge's answer for any set of revealed facts;
- the **guarantee** for a budget h: the narrowest range the judge can be confined to by revealing a connected cluster of h facts around the claim (Heckett's "optimal core"). The debate error can never exceed it;
- the actual game by exhaustive search, where that is feasible (one round on large trees, three rounds on small ones).

Each function is tested against brute force on small trees ([`tests/test_debate.py`](../../tests/test_debate.py), 18 tests). A separate AI agent then reviewed the code blind: it was given the manuscript and the code but not my results, wrote its own reference implementations, and found no disagreement beyond rounding (1e-13). Its report is in [reviews/](reviews/).

### 3.2 Reproduced the paper

Criteria were fixed in advance in the [pre-registration](prereg.md).

| Check | Mine | Published | Verdict |
|---|---|---|---|
| Theorem constants (fading, ρ, exponent, bound curve) | | | agree to 11 digits |
| Average guarantee at h = 1 | 1.032 | 1.045 | 0.2 standard errors apart |
| at h = 10 | 0.229 | 0.232 | 0.2 |
| at h = 100 | 0.0228 | 0.0241 | 0.6 |
| Exact debate error after one round | 0.377 | 0.399 | 0.5 |
| Budget where the guarantee first reaches 0.1 | 25 | 26 (range 25 to 27) | inside the range |

The reproduction passes every criterion fixed in advance. I used 128 boards of 13,121 facts each, against his 64; a *board* is one tree with one random draw of all its link values.

Those criteria were loose, though. With this many boards a gap of 10 to 18% would still have passed, and the seven budgets share the same boards, so they are one test and not seven. My values are below the published ones at every budget, by 1% at small budgets rising to 6% at h = 100.

A separate, larger sample says the same. From 1,000 boards the paper reports the budget at which the average guarantee first drops to 0.1. I ran 1,000 boards of that case too ([`experiments/01b_crossing.py`](../../experiments/01b_crossing.py)). At his crossing budget my average is 0.0943 against his 0.0978 to 0.0987. That is 3.6 to 4.5% lower, or 1.6 to 2.1 standard errors (his standard error is not published; I assumed his boards scatter like mine). My curve crosses at budget 25 and his at 26, inside his stated range of 25 to 27.

So in two independent samples my values run about 4% low. That is too consistent to dismiss and too small to call established. I did not find the cause. What remains are details of his tree construction and random generator that are not published. One candidate is ruled out: the largest trees have a partly filled last layer, which I fill from one side and he fills at random, but a proxy test in the blind code review moved the average by under 0.06%, and the gap also shows on trees with no partial layer. A gap of this size does not touch the rest of the report, which compares trees within my own solver, on the same random links.

Note also what this checks: the paper's numerics, not its AI-written proofs.

### 3.3 Planted one hub

Take the regular tree from the reproduction. Pick one fact at distance r from the claim and give it 8 links instead of 4. Everything else stays identical, so each hub tree is compared with its own twin (256 pairs). Predictions and decision rules were committed before any hub tree was simulated. By the letter of those rules the result is "interesting": three triggers fired. I report it as a confirmation because each has a mundane explanation (section 6).

![Guarantee with and without a hub, and the ratio](figures/hub_ratio.png)

| Hub position | Guarantee, hub ÷ no hub, at h = 64 | 95% interval | Predicted by the paper's degree-aware bound | Reveals needed for the same guarantee, hub ÷ no hub |
|---|---|---|---|---|
| the claim itself (r = 0) | 3.92 | 3.75 to 4.12 | 3.61 | 4.1 to 4.4 times |
| one step away | 1.67 | 1.61 to 1.73 | 1.63 | 1.5 to 1.7 times |
| two steps away | 1.20 | 1.18 to 1.22 | 1.17 | 1.0 to 1.2 times |
| four steps away | 1.006 | 1.004 to 1.009 | 1.002 | none measurable |

What this shows:

- **The rate of improvement barely changes.** Between budgets 32 and 64 the guarantee falls with exponent 1.00 without a hub and 0.96 to 1.00 with one. The hub trees are 0.02 to 0.04 lower, a small but real difference. The max-degree theorem promises 0.11.
- **The cost is a factor set by position.** It falls steeply with every step away from the claim. It is not yet constant: at budget 64 it is still creeping up, by 2 to 3% per doubling. And 64 reveals reach only about three steps from the claim, so these runs cannot show the long run.
- **Why the factor must level off.** This is an argument, raised by a reviewer of this report, not a measurement. A claim with eight links is two four-link claims that share one budget: all the debaters can do is split the budget between the two halves. So with a hub at the claim, the guarantee is at most twice the no-hub guarantee at half the budget. From my no-hub curve alone that gives 3.60, 3.90 and 4.00 at budgets 10, 30 and 64. Measured: 3.49, 3.84 and 3.92. The factor creeps up only because the no-hub curve is not yet a clean power law (its exponent per doubling goes 0.80, 0.91, 0.97, 1.00). Once the exponent settles, the factor is constant. So the hub-at-the-claim row of the table could have been had without simulating a hub at all.
- **The paper's own degree-aware bound predicts the factor to within 9%.** The measured values sit slightly above that prediction in all 12 cells. Choosing the cluster cleverly does not dodge the hub.
- **A rule of thumb** (found after seeing the data, so an explanation and not a prediction): if the hub makes the tree s times wider from its level down, the guarantee gets about s^(1+γ) times worse, where γ is the decay exponent (0.90 here, so s^1.9). At the claim, where s = 2, this is the half-budget argument above. Further away it is a guess that fits: it gives 3.74, 1.73, 1.22 and 1.02 for the four positions. It is tested at one link strength and one hub size only.
- The hub four steps away shows almost nothing partly because 64 reveals reach only about three steps from the claim. The rule of thumb puts its eventual cost near 2%.

### 3.4 Checked the actual game

On small trees (17 to 33 facts) the game can be solved exactly for up to three reveals each (200 pairs, two link strengths).

![Hub effect on the actual game and on the guarantee, small trees](figures/hub_games.png)

The game feels the hub too, by a similar factor, smaller than the guarantee's in most cases. With the hub at the claim the actual error is 1.8 to 2.7 times larger; the guarantee is 2.2 to 3.1 times larger. There is one place where the two part ways: hub one step away, one reveal each. The guarantee is 11% worse but the game is unchanged (ratio 1.01, interval 0.97 to 1.04, on the full-size trees). The reason is mechanical: a link counts only when both ends are revealed, so using one of the hub's extra branches takes two reveals, and after one round only two facts are out in total. By three reveals each the game has caught up (game 1.22, guarantee 1.24, at σ = 0.35).

These trees are tiny, and three rounds reveal a large share of all their facts. Read this as a check on direction, not size. There is no game evidence at all for hubs two or more steps away: after one round on the large trees they show nothing (ratio 1.00), and the small trees only have hubs at the claim or next to it.

### 3.5 Made the whole tree uneven

One planted hub is a special case. In the second experiment every fact draws its number of further links at random. Five families, 32 trees each, 8 sets of link values per tree, at two link strengths: σ = 0.35 as before, and σ = 1, where the theorem makes no promise at all once any fact has 8 links.

| Family | Children per fact (7 children = 8 links) | Average | Most |
|---|---|---|---|
| regular-4 | always 3 | 3 | 3 |
| binomial | 1 to 7, bell-shaped | 3 | 7 |
| spike-0.2 | 2, but 7 for one fact in 5 | 3 | 7 |
| spike-0.02 | 2, but 7 for one fact in 50 | 2.1 | 7 |
| regular-8 | always 7 | 7 | 7 |

![Average guarantee against budget for the five families](figures/families_curves.png)

**Is the largest fact the right thing to look at?** No. The last four families share the same largest fact, so the theorem promises all of them the same exponent, 0.11, at σ = 0.35.

| Family (σ = 0.35) | Minimum long-run exponent promised by the theorem | Exponent from average branching | Measured, budgets 8 to 32 | Measured, budgets 16 to 64 | Guarantee at h = 64 |
|---|---|---|---|---|---|
| regular-4 | 0.90 | 0.90 | 0.95 (0.93 to 0.97) | 1.01 (0.99 to 1.03) | 0.036 |
| binomial | 0.11 | 0.91 | 0.96 (0.92 to 1.00) | 0.99 (0.96 to 1.03) | 0.034 |
| spike-0.2 | 0.11 | 0.92 | 0.92 (0.86 to 1.00) | 0.97 (0.93 to 1.03) | 0.035 |
| spike-0.02 | 0.11 | 1.79 | 1.63 (1.51 to 1.76) | 1.82 (1.74 to 1.92) | 0.0040 |
| regular-8 | 0.11 | 0.11 | 0.21 (0.20 to 0.21) | 0.22 (0.21 to 0.22), tree too shallow | 0.78 |

Among the three sparse families with an 8-link fact, the guarantee at h = 64 differs ninefold (0.035 against 0.0040). With the dense regular-8 family, whose value is only a lower limit, the spread is about 200.

The "average branching" column is my own extension of the paper's argument to a random number of children, in the spirit of Lyons's results. It is not a published theorem. It orders the dense, the average-3 and the sparse families correctly. As a number it is a rough guide only: measured slopes drift with budget, and at σ = 1 they sit 0.2 above it.

At σ = 1 the theorem is silent for the four families with 8-link facts. The sparse ones still improve steadily with budget: measured exponents 0.54 (binomial), 0.64 (spike-0.2) and 1.14 (spike-0.02).

**Does unevenness matter beyond the average?** This was the pre-registered question. Compare the three families with average 3:

| Guarantee relative to the even tree (95% interval) | h = 10 | h = 30 | h = 64 |
|---|---|---|---|
| binomial, σ = 0.35 | 0.94 (0.82 to 1.06) | 0.94 (0.80 to 1.07) | 0.96 (0.81 to 1.11) |
| spike-0.2, σ = 0.35 | 0.92 (0.76 to 1.11) | 0.95 (0.73 to 1.20) | 0.98 (0.74 to 1.27) |
| binomial, σ = 1 | 0.89 (0.79 to 0.99) | 0.88 (0.77 to 0.98) | 0.87 (0.75 to 0.99) |
| spike-0.2, σ = 1 | 0.79 (0.70 to 0.91) | 0.73 (0.61 to 0.87) | 0.68 (0.55 to 0.82) |

Averaged over trees: with weak links, no detectable difference, though the intervals are wide enough to hide a difference of 25% either way. With strong links the uneven families have the *smaller* error: 21 to 32% smaller for spike-0.2, with the gap widening with budget, and 11 to 13% for binomial, only just outside its uncertainty.

The typical tree tells a slightly different story. Even with weak links, the *median* spike-0.2 board sits at 0.62 to 0.77 of the median even board. So on average unevenness does not hurt. But for a guarantee the average is the wrong summary, as the next part shows.

**Which uneven trees are the hard ones?** This part was not planned in advance; I added it after seeing the numbers above, so it is a lead and not a test ([`experiments/04_near_claim.py`](../../experiments/04_near_claim.py)). The hub test said a hub only costs much when it is close to the claim. In spike-0.2 each of the claim's four neighbours is a hub with probability one in five, so the 32 trees differ in how many hubs sit there.

![Guarantee of spike-0.2 trees by the number of hubs next to the claim](figures/families_near_claim.png)

| Hubs among the claim's four neighbours | Trees | Guarantee relative to the even tree at h = 64, σ = 0.35 | σ = 1 |
|---|---|---|---|
| 0 | 14 | 0.43 | 0.43 |
| 1 | 11 | 0.92 | 0.70 |
| 2 | 6 | 1.95 | 1.01 |
| 3 | 1 | 3.6 | 2.0 |

Same rule, same average, and yet trees with two hubs next to the claim have 2.4 (σ = 1) to 4.6 (σ = 0.35) times the error of trees with none. Tree by tree, the spike-0.2 guarantees at budget 64 run from 0.12 to 3.6 times the even tree's (σ = 0.35), and 5 of the 32 trees are more than 1.5 times worse. For a safety guarantee it is that bad tail that counts, not the family average. The apparent benefit of unevenness is a mixture effect: 14 of the 32 trees happen to have no hub next to the claim, and so have fewer facts near it than the even tree does.

The paper's degree-aware bound, evaluated tree by tree, ranks the spike-0.2 trees almost exactly as measured (rank correlation 0.84 to 0.95) and gets the family averages at σ = 0.35 within about 10% for the families with average 3. It does less well elsewhere: rank correlations of 0.5 to 0.8 for binomial and 0.35 to 0.83 for spike-0.02, and family averages off by a quarter to a half for the families with a different average. Its clearest miss among these families: at σ = 1 it predicts that spike-0.2 does 2 to 10% better than the even tree, where the measurement says 21 to 32%. A possible reason, untested: the bound assumes evidence spread evenly around the claim, while the best evidence set can concentrate on the heavy branches.

**Checks.** Removing the deepest level of each tree changes the guarantee by at most 0.5% (σ = 0.35) and 4% (σ = 1) for the four sparse families, so depth is not driving these results. For regular-8 it changes it by 3 to 34%: that tree is too shallow, its error is understated, and its row above is a lower limit. On uneven trees the typical board does better than the average one (at budget 64, median about 0.6 to 0.7 of the average for spike-0.2, about 0.9 for the even tree).


## 4. What is new here and what is not

| Statement | Status |
|---|---|
| The max-degree theorem is far too pessimistic on trees with a hub | Known on paper (Lyons; Heckett's degree-aware bound). Confirmed numerically. |
| Heckett's published numbers hold up | **New**: an independent rebuild agrees within the noise, but runs about 4% low in two independent samples, at about 2 standard errors (3.2). This checks the numerics, not the proofs. |
| Size of the hub cost at budgets up to 64, by distance | **New numbers**, but within 9% of what the paper's own bound predicts. |
| Optimal clusters do not dodge the hub | **New**, small. |
| The actual game moves with the guarantee, with a delay for non-adjacent hubs | **New**, on small trees only. |
| On fully uneven trees the largest fact is the wrong summary | Expected from Lyons. Confirmed: same largest fact, guarantees nine times apart among sparse families. That *average* branching is the right summary instead is only roughly true: family averages agree at weak links and not at strong ones, and single trees differ widely. |
| A hub at the claim costs at most twice the no-hub guarantee at half the budget | A simple argument, raised in review. It matches the runs within 3%. |
| At equal average branching, uneven trees do as well as even ones (weak links) or 11 to 32% better (strong links) | **New**, modest. The paper's degree-aware bound gives the direction and understates the size by a factor 3 or more. Guarantee only; 32 trees per family. |
| Trees from the same family differ by a factor of about 2.5 to 4.5 with the number of hubs next to the claim | **New**, exploratory (not pre-registered). The paper's degree-aware bound ranks the trees of that family correctly, and those of the other families less well. |

## 5. What this means for AI safety

**The link to real debate safety work is real but thin.** I would rather state it exactly than oversell it.

**Where it connects.** The safety-case sketch for debate needs the argument to be *stable*: small errors in sub-answers must not change the conclusion much. In the sketch, the evidence box for that claim is empty: "We are not yet sure how to support this claim, so we leave the evidence box blank" ([Buhl et al. 2025](../../docs/papers/buhl2025-debate-safety-case-sketch.md), claim C4.6). The team's agenda adds that "most computations in practice will involve at least one non-stable point", and asks for theory about what such points cost ([Hilton et al. 2025](../../docs/papers/hilton2025-aisi-alignment-agenda.md), problem 4.2.3). So the question "what does one unusually influential point in an argument cost?" is one the people building debate safety cases are asking.

Heckett's model is a place where a version of that question can be answered exactly. The answer here: a factor that depends on how close the point is to the claim, with the rate of improvement nearly untouched. The costly case is also the realistic one: the claim itself, or a point right next to it, having many dependencies.

One tempting parallel does not survive a closer look. The stability condition in the current debate protocol ([Brown-Cohen et al. 2025](../../docs/papers/browncohen2025-prover-estimator-debate.md), Definition 5.3) is a single worst-case number that must hold at every node of the argument. Heckett's headline theorem has the same shape: a single worst-case number, the maximum degree. In Heckett's model that worst-case form is badly pessimistic, and the degree-aware bound does much better: it predicts the cost of one hub within 9%, although it is 2 to 3 times too high in absolute terms. So one might hope for a position-aware stability condition in the real protocol. Two things stand in the way:

- In the real protocol the debate walks down the argument to one node, and stability must hold at every node it might visit. The worst case is there for an adversarial reason, and distance from the top claim buys nothing. In Heckett's model the hub's position is fixed by nature, not chosen by a debater.
- In the real protocol, a failure of stability costs *completeness*: the honest side can lose. Soundness is unaffected. That is a different failure from "the judge ends up far from the truth".

**Where it does not connect.**

- **Different mathematics.** Stability in the real protocol is a worst-case condition for debaters with limited computing power, and it allows errors to *grow* by a bounded factor per level. Heckett's condition is an average over random links with all-knowing debaters, and it requires influence to *shrink* per level. Both papers happen to call their number ρ. They are not the same quantity.
- **The main worry about debate cannot be expressed in this model.** That worry is the obfuscated-arguments problem ([Barnes 2020](../../docs/papers/barnes2020-obfuscated-arguments.md)): a dishonest debater builds a long argument with a flaw that neither side can find. In Heckett's model debaters know everything and cannot lie.
- **No support from experiments with language models yet.** The model predicts that more reveals steadily reduce error. In two well-known LLM debate studies, more rounds did not improve judge accuracy. A round of free-text argument is not the same thing as a revealed, verified fact, so this is a warning sign and not a refutation ([Khan et al. 2024](../../docs/papers/khan2024-persuasive-llm-debate.md), Appendix A.8; [Kenton et al. 2024](../../docs/papers/kenton2024-weak-judges-strong-llms.md), Section 4.1).
- **Real argument graphs look different from these trees.** In Lean's mathematics library, a statement directly depends on a median of 19 others and at most 522; the extreme hubs (one item is used 89,936 times) are in the other direction, how often something is *reused*, and are mostly language infrastructure ([Li et al. 2026](../../docs/papers/li2026-network-structure-mathlib.md), Table 16). So real branching is far above the 2 to 7 used here, and "used by many" is not the same as "pulled on by many". With branching near 20, fading would have to be below 5% per step for the theorem's condition to hold at all (my arithmetic).

**What a reader can take away.**

1. *How the shape of an argument enters.* In this model, the costly case is a hub at the claim or right next to it. A hub further away cost little at every budget I could test. A bound stated through the worst point anywhere is the wrong tool for uneven arguments. Part of this is built in: with at most 64 reveals the debaters cannot reach beyond about three steps anyway.
2. *A small case study in checking AI-written research.* The paper's mathematics was written by AI systems, not machine-checked, with code unreleased. An independent rebuild found its numbers sound, with one small unexplained gap. That is a useful thing to know about this paper, and the method (rebuild from definitions, brute-force tests, blind review, criteria fixed in advance) carries over.
3. *Not* evidence about whether debate is safe.

## 6. Limits, and things I got wrong

- **It is a toy model.** There is no language model in it. Links are random numbers. The judge ignores what it has not been shown instead of being suspicious about it. Debaters are perfect and cannot lie.
- **Trees only.** Real arguments have loops.
- **Mostly the guarantee, not the game.** Every headline number is a ratio of an upper limit. In the paper's data the actual debate error is 2.6 to 23 times below that limit. The exact game is solved only for one round on large trees and three rounds on tiny ones.
- **The reproduction runs about 4% low** in two independent samples, at about 2 standard errors. I did not find out why.
- **My decision rules were imperfect.** Read literally, three of the pre-registered "interesting" triggers fired in the hub test. (a) The ratio was above the paper prediction, by up to 9% (6 to 9% with the hub at the claim, under 4% elsewhere). The prediction is a ratio of two upper limits, each worked out for ball-shaped clusters (all facts within a fixed distance of the claim), so nothing forces the measured ratio to stay below it. I had assumed it would. I did not track down where the extra few percent come from. (b) The ratio was still rising between budgets 30 and 64, by 2 to 3%; but so was the prediction, which I should have built into the rule. (c) The game did not move where the guarantee did, in the one case explained above. None of these is a discovery, and I say so here instead of using the letter of my own rules to claim one.
- **My first "interesting" bar was miscalibrated.** The original plan said a ratio of 1.3 at budget 64 would be interesting. The paper's own bound already predicts about 1.3 for a hub one step away when clusters of equal radius are compared, and 1.6 at equal budget. I replaced the bar before running, and recorded the change in the pre-registration.
- **The second experiment departed from its plan in three ways**, all decided before the run. An outside reader cannot verify that: unlike the first experiment's rules, the second experiment's script was not committed before it ran, and the list of departures was added to the pre-registration afterwards. The three: 256 boards per family instead of 512; tree depth chosen per family (5, 8 or 12) instead of 8 throughout; and the depth check done by removing the deepest level instead of counting how much evidence sits there.
- **A second decision rule was wrong.** I pre-registered "exponent misses the average-branching prediction by more than 0.05" as interesting. It fires even on the even tree (1.01 against 0.90; at σ = 1, 0.54 against 0.34). The theorem gives an upper limit on the error, so its exponent is a floor on the long-run decay rate. It is not a forecast, and not even a floor for the slope in a finite window (on budgets 8 to 32 the spike-0.02 slope is 1.63, below its 1.79). The other rule (same average, different guarantee) did fire at σ = 1, in the reassuring direction.
- **The "hubs next to the claim" analysis is post hoc** and rests on groups of 14, 11, 6 and 1 trees.
- **The second experiment measures only the guarantee.** No exact games were played on those trees.
- **The regular-8 tree is too shallow** (depth 5) to give a trustworthy number. Its true error is larger than shown.
- **One hub size only** (8 links) in both experiments, and large trees with a planted hub only at σ = 0.35.
- **The two link strengths are not independent samples.** In the second experiment and in the small exact games, the σ = 1 boards are the σ = 0.35 boards with every link value scaled up. A pattern seen at both strengths is one observation of the trees, not two.

## 7. What I would do next

**My recommendation: stop simulating trees. The question this project set out to answer is answered, and the answer is mostly what the existing mathematics already said.** More tree families would refine numbers that nobody is waiting for. In order of value for the hours:

1. **Write to the author** (about an hour). Three things he can use: his numbers hold up under an independent rebuild; my values run about 4% lower, in the curve and in the separate 1,000-board crossing check, and he may know why; and his headline theorem undersells his own result, because the degree-aware bound one step earlier is the informative one. Offer the solver. This is the cheapest way for the work to matter to someone.
2. **Publish the solver and the reproduction as they are.** The paper's code is not released. A tested, 300-line reference implementation with a reproduction notebook is the most reusable thing here.
3. **One piece of theory, if someone wants it** (days, not hours). A local quantity already exists: the paper's degree-aware bound, evaluated on the actual tree. Two pieces are missing. First, the half-budget argument of 3.3, stated and proved for hubs away from the claim; that would turn the rule of thumb into a result. Second, an explanation of the strong-link gap in 3.5, where uneven trees do better than the degree-aware bound predicts. That is the one loose end that might hide something.
4. **The step that would make this matter for safety, and the riskiest** (API cost; not started). The model's weakest link to real debate is its judge. Two well-known studies with language-model judges found that more debate rounds did not improve accuracy. A round of argument is not a revealed fact, so that is a warning sign, not a refutation. A small experiment could test the model's core premise directly: does a revealed fact move a language-model judge less the further it is from the claim? The cheapest adequate version: chains of one to four statements with stated conditional probabilities, about fifty per length, one model; compare how far the judge's stated probability moves with how far Bayes' rule says it should; fix the pass mark beforehand. If influence does not fade with distance for real judges, the whole framework does not transfer, and that would be worth knowing before anyone builds on it.
5. **Not recommended:** loops and realistic graphs inside this model. Real dependency graphs branch far more than these trees (a median of 19 direct dependencies in Lean's mathematics library), so the theorem's condition fails outright and a different model would be needed.

For the sprint itself: this candidate can stand as a finished project of the "reproduce and stress-test" kind, with a negative result on the original worry. It is not a strong safety contribution on its own. If the remaining hours should buy safety relevance, step 4 or one of the other candidates ([A](../A_code-stego/), [B](../B_reviewer-networks/)) is the better use of them.

## 8. How to rerun

```sh
uv sync
uv run pytest -q                                   # 18 tests, a few seconds
uv run python experiments/01_reproduce.py          # roughly an hour on a 10-core laptop; downloads Heckett's figure data
uv run python experiments/01b_crossing.py          # 26 minutes; the 1,000-board check of section 3.2
uv run python experiments/02_hub.py                # roughly an hour
uv run python experiments/03_families.py           # 3 h 50 min on the one full run; prints progress and resumes if stopped
uv run python experiments/04_near_claim.py         # about a minute; needs the output of 03
uv run jupyter nbconvert --to notebook --execute --inplace notebooks/*.ipynb
```

No API calls and no GPU. Total cost: $0.

## Sources

- [heckett2026-local-factor-graph-debate](../../docs/papers/heckett2026-local-factor-graph-debate.md)
- [lyons1989-ising-percolation-trees](../../docs/papers/lyons1989-ising-percolation-trees.md)
- [lyons1990-random-walks-percolation-trees](../../docs/papers/lyons1990-random-walks-percolation-trees.md)
- [evans2000-broadcasting-trees-ising](../../docs/papers/evans2000-broadcasting-trees-ising.md)
- [irving2018-ai-safety-via-debate](../../docs/papers/irving2018-ai-safety-via-debate.md)
- [barnes2020-obfuscated-arguments](../../docs/papers/barnes2020-obfuscated-arguments.md)
- [browncohen2023-doubly-efficient-debate](../../docs/papers/browncohen2023-doubly-efficient-debate.md)
- [browncohen2025-prover-estimator-debate](../../docs/papers/browncohen2025-prover-estimator-debate.md)
- [buhl2025-debate-safety-case-sketch](../../docs/papers/buhl2025-debate-safety-case-sketch.md)
- [hilton2025-aisi-alignment-agenda](../../docs/papers/hilton2025-aisi-alignment-agenda.md)
- [khan2024-persuasive-llm-debate](../../docs/papers/khan2024-persuasive-llm-debate.md)
- [kenton2024-weak-judges-strong-llms](../../docs/papers/kenton2024-weak-judges-strong-llms.md)
- [li2026-network-structure-mathlib](../../docs/papers/li2026-network-structure-mathlib.md)
- [chen2026-daps-premise-selection](../../docs/papers/chen2026-daps-premise-selection.md)

Each link is a reading note with the full reference, the sections read, and a critique.
