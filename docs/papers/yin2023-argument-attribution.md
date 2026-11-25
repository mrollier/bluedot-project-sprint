# Argument Attribution Explanations in Quantitative Bipolar Argumentation Frameworks (Technical Report)
Xiang Yin, Nico Potyka, Francesca Toni (2023), ECAI 2023 (FAIA vol. 372). arXiv:2307.13582 (read v3, 4 Aug 2023). https://arxiv.org/abs/2307.13582

## Summary
A quantitative bipolar argumentation framework (QBAF) is a graph of arguments with support and attack edges, where each argument has a base score τ in [0, 1]. A "gradual semantics" turns base scores into final strengths σ. The paper fixes one semantics, DF-QuAD, on acyclic graphs and asks how much the final strength of a chosen "topic" argument depends on each other argument. Its answer, the Argument Attribution Explanation (AAE), is the partial derivative of the topic's strength with respect to the other argument's base score.

DF-QuAD (Section 3). For argument A with attackers and supporters, v_a = 1 − ∏(1 − σ(attackers)) and v_s = 1 − ∏(1 − σ(supporters)). If v_a ≥ v_s then σ(A) = τ(A) − τ(A)(v_a − v_s); otherwise σ(A) = τ(A) + (1 − τ(A))(v_s − v_a). So supporters and attackers each combine as a noisy-OR, and the net of the two moves the base score towards 1 or towards 0.

Results. Closed forms for the derivative when the two arguments are joined by one edge (Proposition 2) or by one path (Proposition 4), sign rules (Propositions 1 and 3), and a list of explanation properties that hold when there is a single path and can fail when there are several ("multifold connected"). Two worked examples on QBAFs taken from earlier papers (a rumour-detection thread, a film-review aggregator).

I read the abstract, Sections 1 and 3 to 5, the statements of Propositions 1 to 19, and the proofs of Propositions 2 to 4 in the appendix, from the arXiv PDF converted to text, on 25 Nov 2026. I read the first case study and skimmed the second. I did not read the related-work section closely or the remaining proofs.

## Key numbers
- **Definition (Section 4).** The attribution captures "the sensitivity of the dialectical strength of a topic argument with respect to the base score of other arguments".
- **One step (Proposition 2).** For B a direct supporter or attacker of A: ∇(B→A) = ξ_B · (1 − |v_Ba − v_Bs|) · ∏ over the other arguments Z in the same relation to A of (1 − σ(Z)), where ξ_B is −τ(A), τ(A) − 1, τ(A) or 1 − τ(A) depending on whether B attacks or supports and which side currently dominates at A.
- **One path (Proposition 4).** For a single path X1, …, Xn: ∇ = (1 − |v_X1a − v_X1s|) · ∏ over steps of ∇(Xi→Xi+1) / (1 − |v_Xia − v_Xis|). In words, a chain rule: the product of one factor per step.
- **Sign (Proposition 3).** An odd number of attacks on the path gives a non-positive attribution, an even number a non-negative one.
- **Linearity (Proposition 17, used in the proof of Proposition 7).** When there is a single path, the attribution is a constant C in [−1, 1] for every value of τ(B). The topic's strength is linear in each base score.
- **Several paths.** Completeness, counterfactuality, agreement, monotonicity and both invariability properties "can be violated if B is multifold connected to A" (Propositions 8, 10, 12, 14, 16, 18).
- **Cost (Proposition 19).** All attributions can be computed in time linear in the number of arguments.
- **Worked example (Example 1, all base scores 0.5).** σ(A) = 0.375 for the topic of the six-argument graph in Figure 2.
- **Distance in the case study.** "G and H have a smaller negative influence than B since they are farther away than B."

## Critique
- One semantics only. The paper says its properties are stated for DF-QuAD and names quadratic energy and others as future work. Each semantics gives a different propagation rule, so "the classical prediction" is a family, not one formula.
- Acyclic graphs only, and the clean results need a single path between the two arguments. On a tree that always holds.
- The derivative is with respect to the *base score* of an argument, not its final strength. A deep argument with strong supporters of its own is already saturated, so its base score matters little for that reason alone.
- No statement about depth in general. The case-study remark quoted above is about one graph. From Proposition 2, each step contributes a factor of size at most max(τ, 1 − τ) of the parent times (1 − σ) of each same-side sibling, so the attribution cannot grow along a path, but how fast it shrinks depends on base scores and siblings (my inference).
- A consequence the paper does not state (my derivation, checked numerically with a finite-difference script on trees of depth 4): in a tree with supports only, 1 − σ(root) = ∏ over *all* nodes of (1 − τ(node)). The root is a noisy-OR of every argument in the tree whatever its depth, and the sensitivity to any node's base score is (1 − σ(root)) / (1 − τ(node)). With equal base scores it is the same at every depth. DF-QuAD is depth-blind for pure support; depth enters only where attacks and supports mix.
- No data on whether people or language models combine argument strengths this way. The base scores in both case studies are set by hand (all 0.5 in the first).

## Relevance
Candidate **D**, extension E1 ([ideas/D_debate-graphs/extensions.md](../../ideas/D_debate-graphs/extensions.md)). E1 measures how much a model judge's credence in a top claim moves when one node's stated credence changes. This paper gives the same quantity in closed form for a rule-based judge, as a function of the path, the sibling strengths and the kind of edge. That makes DF-QuAD a ready reference curve to plot the model judge against, alongside a Bayesian one ([chan2002-when-numbers-matter](chan2002-when-numbers-matter.md), [leonelli2024-diameter-stochastic-matrix](leonelli2024-diameter-stochastic-matrix.md)). Two warnings for the design. DF-QuAD has no conjunctive step: supporters are alternatives, never jointly required, so it cannot represent the "every premise is needed" case that Li et al.'s fractional block sensitivity singles out ([li2026-sensitive-debate](li2026-sensitive-debate.md)). And its pure-support prediction is flat in depth, so a depth effect in a model judge would be a departure from this baseline, not a confirmation of it.
