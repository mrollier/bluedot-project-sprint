# The Network Structure of Mathlib
Xinze Li, Nanyun Peng, Simone Severini, Patrick Shafto (2026), preprint (cs.LO). arXiv:2604.24797 (read v2, 4 May 2026). Data: https://huggingface.co/datasets/MathNetwork/MathlibGraph

## Summary
Mathlib is the main library of machine-checked mathematics for the Lean 4 proof assistant. This paper extracts its dependency structure as graphs at three levels (modules, declarations, namespaces) and applies standard network measures. The graph that matters for project D is the declaration graph G_thm. Its nodes are all 308,129 declarations (theorems, definitions, and so on). There is an edge from d1 to d2 when d2 "appears as a premise in the proof term of d1" (Definition B.2.1). So out-degree is the number of premises a declaration uses, and in-degree is the number of declarations that use it.

The headline for our purpose: in-degree is extremely heavy-tailed and out-degree is not. A handful of declarations are used tens of thousands of times, while the median declaration is used once. The number of premises one proof uses is bounded and modest. The biggest hubs are not mathematics. They are pieces of Lean's own machinery (numeral literals, equality, coercions) that the compiler inserts.

I read the abstract, Section 1, the summary findings, the limitations, and Appendix sections B.2 (definition of G_thm), C.2.2 to C.2.4 (degree statistics, distribution fits, depth) on 24 Nov 2026 from the arXiv PDF. I did not read the module-level and namespace-level analyses, the community detection, or the robustness sections in full.

## Key numbers
- **Size.** 308,129 declarations and 8,436,366 edges, from one Mathlib commit (534cf0b, February 2026). 243,725 of the declarations are theorems (Table 12).
- **Degree summary (Table 16).** In-degree: mean 27.38, median 1, standard deviation 620.10, maximum 89,936, and 119,633 nodes with in-degree zero. Out-degree: mean 27.38, median 19, standard deviation 29.18, maximum 522.
- **Fit to the in-degree tail (Table 17, Clauset–Shalizi–Newman method).** Exponent α = 1.781 (standard error 0.005) for in-degree ≥ 20, which is 11.1% of the non-zero values. A pure power law beats an exponential. A truncated power law fits "significantly better" (R = −21.5, p ≈ 0). Against a lognormal the comparison is inconclusive (p = 0.17). "The in-degree tail extends over four orders of magnitude" (Figure 28).
- **Out-degree is not a power law (Table 17 and text).** Fitted α = 2.936 for out-degree ≥ 38, but "every alternative distribution significantly outperforms pure power law".
- **Not scale-free.** "truncated power law or lognormal consistently outperforms pure power law, contradicting the casual assumption that code dependency graphs are scale-free" (Section C.2.3).
- **The top hubs are language infrastructure (Section C.2.2).** OfNat.ofNat 89,936; Eq.refl 69,580; DFunLike.coe 65,437; Eq.mpr 62,942. The most-used theorems are "equality reasoning lemmas": Eq.trans 58,686, of_eq_true 48,801, Eq.symm 42,542.
- **Mathematical hubs (Section C.2.2).** CategoryTheory.Category 44,487; Real 26,637; TopologicalSpace 25,310; Module 23,404; CommRing 20,837. These are type definitions, not lemmas.
- **Theorems as a class (Table 12).** In-degree mean 5.5, median 1, maximum 58,686. Out-degree mean 30.8, median 21, maximum 522. 109,088 theorems (44.8%) are never used by another declaration.
- **Invisible edges (Section 1).** "74.2% of all dependency edges are invisible in the source code": the compiler adds them.
- **Depth (Section C.2.4).** G_thm is a directed acyclic graph with 84 layers.
- **The authors' explanation (summary finding 1).** "in-degree is heavy-tailed and open-ended because mathematical content dictates how widely a result is reused, whereas out-degree remains bounded because human cognitive complexity limits the number of premises a single proof can practically invoke."

## Critique
- One snapshot of one library in one proof assistant. The paper says other libraries would be needed to tell what is intrinsic to formal mathematics.
- The paper describes itself as "a human-AI collaborative open-source research project" in which AI ran the tools and wrote analysis code. It is a preprint and I saw no sign of peer review.
- Most of the hub structure is an artefact of Lean. With three quarters of edges inserted by the compiler, the raw in-degree numbers overstate how hub-heavy the *mathematics* is. In the sections I read, the paper does not give a degree distribution for the explicit edges alone (2,178,534 of the 8.4 million).
- "Heavy-tailed" is supported. "Power law with exponent 1.78" is not: the paper's own tests prefer a truncated power law.
- No result about distances from a typical theorem to the hubs, which is what project D's result would need.

## Relevance to project D
This is evidence that a real, fully explicit body of argument has a few claims used by a very large number of others. It does not show that arguments have hub-shaped *branching*. In a debate about one theorem, the tree a debater unfolds follows premises, and that fan-out is the out-degree: median 19 to 21, never above 522, and not heavy-tailed. The heavy tail is in the other direction, how many other results reuse a claim, and a lemma's 60,000 users are not 60,000 pieces of support for it. Heckett's model is an undirected graph where a vertex's neighbours all pull on it, so mapping "used by many" onto "hub" takes a modelling step the paper does not license.

Two further cautions. A typical fan-out near 20 to 30 would need attenuation below about 1/20 per step for "branching × attenuation < 1" (my arithmetic), which is a demanding regime. And formal proofs are the case the debate theorists set aside: [browncohen2025-prover-estimator-debate](browncohen2025-prover-estimator-debate.md) names mathematical proofs as arguments with "very precise dependence on individual subclaims" and suggests checking them in Lean instead of by debate. So Mathlib supports the sentence "real dependency graphs have hubs" and little beyond it.
