# The diameter of a stochastic matrix: A new measure for sensitivity analysis in Bayesian networks
Manuele Leonelli, Jim Q. Smith, Sophia K. Wright (2024), arXiv preprint (stat.ME). arXiv:2407.04667 (read v1, 5 Jul 2024). https://arxiv.org/abs/2407.04667

## Summary
The paper proposes measuring robustness of a Bayesian network in total variation distance instead of Kullback–Leibler divergence. Its tool is the "diameter" d+ of a conditional probability table: a number in [0, 1] that measures how strongly a variable depends on its parents (0 for independence). With it the authors bound how far an error in one part of the network can move the distribution of an output variable, and the bound is a product of diameters along the path between the two in the junction tree.

I read the abstract, the statement of Theorem 1 with its interpretation, Theorem 2, Definition 6, Proposition 6 and the asia example, from the arXiv PDF converted to text, on 25 Nov 2026. I did not read the definition and properties of the diameter (Propositions 1 to 5) in detail, the edge-strength comparisons, the applications or the proofs. Treat anything about how d+ is computed as unread.

## Key numbers
- **One step (Theorem 1).** If two joint distributions over (X, Y) share the conditional table of Y given X, then d_V(p(y), p′(y)) ≤ d+(P_Y|X) · d_V(p(x), p′(x)). "our marginal beliefs about Y are no more uncertain than those about X, because by definition d+(P_Y|X) ≤ 1."
- **Along a path (Theorem 2).** For an output variable X_j and a clique C_i joined by separators along the unique junction-tree path, the total variation change at X_j is at most d+(P_j) · ∏ d+(P_k*) times the change at C_i. "The proof of this result follows easily from … successive application of Theorem 1."
- **Distance (Proposition 6).** "The impact of a clique C_i on an output variable Y_j in clique C_j is smaller than the impact of C_k on C_j for any C_k along the unique path between C_i and C_j." The authors: "confirming that cliques further away from the output have a smaller effect."
- **Example (asia network, output xray).** Impact 0.93 for the clique containing xray's parents, still 0.93 one clique further (the intervening table has diameter 1), and 0.93 · 1 · 0.09 for the remaining cliques.
- **Background the paper leans on (Section 2.3).** "it is well-known that variation distance in an ergodic, acyclic Markov chain contracts as information is propagated through the system (e.g. Roberts and Rosenthal, 2004)."

## Critique
- Upper bounds, not exact sensitivities. A deterministic link has diameter 1 and passes an error on undiminished, so "smaller" in Proposition 6 means "no larger" unless every table on the path is strictly noisy. In the paper's own example the first two steps do not attenuate at all.
- The perturbation is to a whole marginal or clique distribution, measured in total variation. The classical single-parameter sensitivity function ([chan2002-when-numbers-matter](chan2002-when-numbers-matter.md)) is a different object, and the paper does not connect the two bounds.
- Output variables are assumed to have no children, and the bound runs along a junction tree, so on a network with loops the "path" is between cliques, not nodes.
- Preprint. I did not check for a journal version.

## Relevance
Candidate **D**, extension E1 ([ideas/D_debate-graphs/extensions.md](../../ideas/D_debate-graphs/extensions.md)). This is the Bayesian-network statement of the hypothesis E1 inherits from project D, that sensitivity concentrates near the top claim: the effect of a perturbation is bounded by a product of per-link dependence strengths, so it cannot grow with distance and shrinks at every noisy link. It is the same mathematics as the contraction bounds already in the reading list ([mooij2007-sum-product-convergence](mooij2007-sum-product-convergence.md)) and as the first-moment "branching × attenuation" condition in the extensions document. For E1 it supplies the Bayesian reference curve by depth, where [yin2023-argument-attribution](yin2023-argument-attribution.md) supplies the argumentation one. The two agree in one instructive case: for a chain of deterministic or near-deterministic steps this bound allows no decay with depth, and DF-QuAD with supports only gives none either (my derivation in that note). Both baselines say that depth alone does little and that the strength of each step does the work.
