# DAPS: Dependency-Aware Premise Selection for LLM Theorem Proving
Zixuan Chen, Wenyuan Jiang, Junling Wang, Mrinmaya Sachan, Yinya Huang (2026), ETH Zurich preprint; the PDF carries a NeurIPS 2026 footer. arXiv:2610.41536 (read v3, 17 Nov 2026)

## Summary
This is a machine-learning paper about premise selection: given a statement to prove in Lean 4, retrieve the existing lemmas a prover will need. It is not a study of graph structure. It is in this folder because, to train its retriever, it builds a typed dependency graph of Mathlib and reports how unevenly that graph's incoming edges are spread. The authors use the skew as motivation: retrievers trained on such data favour a few popular foundational lemmas and miss rare ones.

The graph has an edge from a declaration to each constant it uses in its statement or proof. So, as in [li2026-network-structure-mathlib](li2026-network-structure-mathlib.md), in-degree counts how many declarations use a node.

I read the abstract, Section 1, Section 3.1 and Appendix E.1 (including Tables 11 and 12) on 24 Nov 2026 from the arXiv PDF. I did not read the model, training or evaluation sections beyond the abstract.

## Key numbers
- **Graph (Section 1, Figure 1).** Built from mathlib-4.22.0. "275k+ nodes and 6.5M edges", average degree 24.
- **Concentration of incoming edges (Appendix E.1).** "the most-cited 1% of nodes attract 13% of all incoming dependencies, the top 5% attract 39%, and the top 10% attract 56%."
- **The paper's own label (Section 1).** "the heavy-tailed shape of Mathlib4 itself (top 10% of nodes capture 56% of in-edges)". No distribution is fitted and no exponent is given.
- **Statements are rarely premises (Section 3.1).** Theorems and lemmas are 56% of declarations, with "a low average in-degree (3–5) but a high average out-degree (27–31)". Classes, structures and instances have "average in-degree up to two orders of magnitude higher and out-degree below 6".
- **In-degree by kind (Table 11).** class: average 348.20, maximum 62,237. definition: average 32.61, maximum 58,468. theorem: average 4.90, maximum 3,106 (116,096 nodes). lemma: average 3.23, maximum 1,541 (39,832 nodes).
- **Out-degree by kind (Table 12).** theorem: average 26.85, maximum 474. lemma: average 31.08, maximum 395.
- **Most edges are not proof steps (Appendix E.1).** Typeclass and instance relations dominate; "proof-level DEPENDS_ON edges contribute only 618K, less than 10% of the total".
- **Headline of the paper itself (abstract).** 78.74 Recall@16 on a held-out Mathlib set, 11.41 above the LeanHammer selector. Not relevant to project D.

## Critique
- The degree statistics are a by-product. There is no test of distributional form, so "heavy-tailed" here means "concentrated", shown by three percentile shares.
- The top-10% share of 56% is strong concentration but less extreme than the raw maxima suggest. It is also computed over all node kinds; the hubs are classes, structures and definitions, not theorems.
- Node and edge definitions differ from Li et al. (275k nodes and 6.5M edges here, 308k and 8.4M there; different Mathlib versions; the two extractions type and count nodes and edges differently). The largest theorem in-degree is 3,106 here and 58,686 there. The two papers agree on the qualitative picture and not on the numbers.
- Fewer than 10% of edges are proof-level dependencies. The paper does not give degree statistics for that subgraph alone, which is the one closest to "argument structure".

## Relevance to project D
A second, independent extraction that agrees with Li et al. on the direction of the skew: a few declarations are used very widely, and the things being proved use a bounded number of premises (around 27 to 31 on average, at most a few hundred). It adds one useful caution. The widely used nodes are overwhelmingly definitions and typeclass machinery, and among theorems and lemmas the maximum in-degree is in the low thousands. So "a few lemmas are used by very many others" is true only in a weakened form, and the hub structure of the logical argument proper is milder than the headline figures. As with Li et al., in-degree hubs are about reuse across many arguments, which is not the same thing as a high-branching claim inside one argument.
