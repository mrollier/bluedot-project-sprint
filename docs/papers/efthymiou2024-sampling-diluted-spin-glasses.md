# On sampling diluted Spin Glasses using Glauber dynamics
Charilaos Efthymiou, Kostas Zampetakis (2024), COLT 2024, PMLR 247. arXiv:2403.08921 (v1, the version read). https://arxiv.org/abs/2403.08921

## Summary
The model is an Ising model with an independent standard Gaussian coupling on every edge of the sparse random graph G(n, d/n), where each of the n(n−1)/2 possible edges is present with probability d/n, so the average degree is d and the maximum degree grows with n. There are no fields. The question is for which inverse temperatures β the single-site Glauber dynamics (resample one spin at a time) mixes in polynomial time. The answer proved is: whenever the expected influence of an edge is below 1/d, that is E[tanh(β|J|/2)] < 1/d (equation 1), for d large enough. The quantity that replaces the degree of a vertex throughout the proof is its "aggregate influence", the sum of tanh(β|J_e|/2) over its edges. The authors conjecture that the range is the best possible for rapid mixing. I read the abstract, Sections 1 and 1.1 (results) and Sections 2.1–2.2 (approach) on 25 Nov 2026. I did not read the proofs.

## Key numbers
- **Model (equation 2).** μ(σ) ∝ exp(β·Σ_{x∼y} 1{σ(x) = σ(y)}·J_xy), J_e i.i.d. N(0, 1). Written with a product of spins this is a coupling of βJ_e/2 on each edge. That is Heckett's convention exactly, with his σ in the place of β and his fields set to zero.
- **Condition (equation 1, p. 2).** E[tanh(β|J|/2)] < 1/d, "where the expectation is with respect to the standard Gaussian random variable J". For large d this "corresponds to having 0 < β < √(2π)/d".
- **Theorem 1.1 (p. 4).** For any ε ∈ (0, 1) there is d₀(ε) such that for d ≥ d₀ and β ≤ (1 − ε)·β_c(d), with β_c(k) = √(2π)/k: with probability 1 − n^(−1/4) over the graph and the couplings, Glauber dynamics has mixing time at most C·n^(2 + 3/log² d).
- **Influence of an edge (equation 5).** Γ_e = |1 − exp(βJ_e)| / (1 + exp(βJ_e)) = tanh(β|J_e|/2). "A natural way of viewing the influence Γ_e is as a measure of correlation decay over the edge e."
- **Aggregate influence (equation 6).** A(w) = Σ_{z∼w} Γ_{w,z}. Under the theorem's condition E[A(w)] = 1 − ε, the expectation being over both the degree of w and its couplings. A(w) is concentrated: P[A(w) > E[A(w)] + δ] ≤ exp(−Ω(d)) (equation 7). Vertices with A(w) > 1 are rare but present; the proof hides them inside blocks.
- **Blocks differ from the usual ones (p. 4).** In earlier work on G(n, d/n) high-degree vertices are hidden deep inside blocks. Here "it is typical to have single-vertex blocks consisting of a high-degree vertex", because a high-degree vertex with weak couplings has small aggregate influence.
- **Conjectures.** The range of β is "the best possible"; the true mixing time is n·exp(Θ(√log n)), because of isolated stars with couplings as large as Θ(√log n).
- **Sub-Gaussian couplings.** The theorem "continues to hold" for any sub-Gaussian coupling law (p. 5).
- **Follow-up (arXiv:2603.22432, Efthymiou and Zampetakis 2026, abstract and introduction read).** With stochastic localisation instead of path coupling, and now with arbitrary external fields, mixing time n^(1+Θ(1/√d)) is proved for β ≤ 1/(4√d) (abstract), for large d, in that paper's convention (coupling βJ, not βJ/2). The introduction defines the range differently, by d·E[tanh²(βJ)] ≤ 1/4 (equation 1.4), which for large d would be β up to about 1/(2√d); the two statements do not agree and I did not resolve which is meant. That paper calls it "a folklore conjecture" that fast mixing holds up to the reconstruction threshold d·E[tanh²(βJ)] = 1 and says its bound is "still a factor 4 away". So the 2024 conjecture that the first-moment condition is optimal is not shared by the 2026 paper: for large d the second-moment condition allows β of order 1/√d, far beyond β of order 1/d.

## Critique
- **Large d only.** The theorem holds for d ≥ d₀(ε) with d₀ not given. It says nothing provable about d = 3 or 4.
- **Sufficient, not necessary.** No lower bound on mixing is proved outside the range.
- **Mixing, not spatial decay.** The statement is about a Markov chain. The condition is of the worst-case-boundary (uniqueness) kind, since Γ_e is the largest possible slope over all fields, but no spatial-mixing theorem is stated.
- **No fields in the 2024 paper.** Random fields would shrink the influence of each edge; the paper cannot use that.
- **G(n, d/n) only.** The degree law is Poisson. Heavy-tailed degree sequences are not treated.

## Relevance
Candidate **D** (ideas/D_debate-graphs). This is the nearest published theorem to Heckett's condition ([heckett2026-local-factor-graph-debate](heckett2026-local-factor-graph-debate.md)) that I found: Gaussian couplings of both signs, the same ½J convention, a first-moment "expected influence", and the average degree in place of the maximum degree.

What transfers:
- **The same quantity.** Heckett's α_m(σ) = E[sinh(σ|Z₀|)/(cosh(√m·σ·Z₁) + cosh(σ|Z₀|))] becomes E[tanh(σ|Z₀|/2)] when the fields are removed (m = 0), which is this paper's E[Γ_e]. So the paper's condition is d·α₀(σ) < 1, with d the average degree of a graph with loops and unbounded maximum degree.
- **Per-vertex bookkeeping.** The aggregate influence A(w) is the local quantity that decides whether a hub matters: a hub with many weak links is harmless, a vertex with few strong links is not. D's report found the same thing by simulation (the cost of a hub is set by what hangs off it, not by its degree). A(w), with Heckett's field-aware slopes in place of Γ_e, is a candidate for the "local quantity" asked for in the report's next steps.
- **Loops do not break the first-moment condition** on locally tree-like graphs with Poisson degrees.

What does not transfer:
- The paper is about sampling, not about a judge, a budget or a game.
- Fields are absent, and Heckett's result that ρ stays below 1 at every σ for degree 3 and 4 depends on them.
- The 2026 follow-up shows the first-moment condition is far from the conjectured true threshold for typical behaviour, which is a second-moment condition. For the debate model the first moment may still be the right one, because a debater who selects what to reveal picks signs (my inference, see [lyons1992-rwre-first-passage-trees](lyons1992-rwre-first-passage-trees.md)).
