# Broadcasting with Random Matrices
Charilaos Efthymiou, Kostas Zampetakis (2023), ICALP 2023, LIPIcs 261, 55:1–55:14. DOI 10.4230/LIPIcs.ICALP.2023.55. arXiv:2302.11657 (v2, the version read). https://arxiv.org/abs/2302.11657

## Summary
This is the reconstruction problem of [evans2000-broadcasting-trees-ising](evans2000-broadcasting-trees-ising.md) with a different, independently drawn random channel on every edge. For two spins and symmetric channels, which covers the Ising model with an independent random coupling J_e of either sign on each edge and no fields, the paper proves a sharp threshold. On the tree where every vertex has Δ children, the spins far from the root carry information about the root if Δ·E[tanh²(βJ/2)] > 1 and carry none if Δ·E[tanh²(βJ/2)] < 1 (Theorem 2.1; the tanh form is my rewriting of the paper's formula). The same holds on a Galton–Watson tree with Δ replaced by the mean number of children d, provided the offspring law has bounded second moment (Theorem 2.4). On the random graph G(n, d/n) with Gaussian couplings, this reconstruction threshold coincides with the replica-symmetry-breaking transition proved by Guerra and Toninelli in 2004 (Theorem 2.8). I read the abstract, Sections 1–3 (introduction, results, approach) and the statement of Theorem 4.1 with Claim 4.2 on 25 Nov 2026. I did not read the proofs in Sections 5–12.

## Key numbers
- **Model (equations 5–6, p. 5).** Each edge gets J_e drawn independently from a law φ on the reals. μ(σ) ∝ exp(β·Σ_{w∼u} 1{σ(u) = σ(w)}·J_uw). In spin-product form the coupling is βJ_e/2, the same convention as Heckett. With φ standard Gaussian this is the Edwards–Anderson spin glass.
- **Threshold quantity (equation 7).** Δ_KS(β, φ) = (E[((1 − exp(βJ))/(1 + exp(βJ)))²])⁻¹. Since (1 − e^x)/(1 + e^x) = −tanh(x/2), this is 1/E[tanh²(βJ/2)].
- **Theorem 2.1 (p. 6), Δ-ary tree.** "For any integer Δ > Δ_KS, the Gibbs distribution μ_{β,φ} ... on the Δ-ary tree exhibits reconstruction. On the other hand, if Δ < Δ_KS the distribution μ_{β,φ} exhibits non-reconstruction." Any law φ is allowed.
- **Definition of reconstruction (Definition 1.2).** lim sup over the height h of E[‖μ_h(· | root = +1) − μ_h(· | root = −1)‖_TV] > 0, the expectation being over the random couplings. So it is a statement on average over the disorder, about the whole level h, with the level's spins drawn from the model.
- **Theorem 2.4 (p. 6), Galton–Watson tree.** For an offspring law ζ "with expectation d and bounded second moment": reconstruction if d > Δ_KS, non-reconstruction if d < Δ_KS.
- **G(n, d/n) (Theorem 2.6, p. 7; Theorem 2.8, p. 8).** With Gaussian couplings, the condensation threshold of Guerra and Toninelli is d_cond(β) = 1/E[tanh²(βJ/2)], and d_recon(β) = d_cond(β).
- **Per-edge influence (Theorem 4.1 and Claim 4.2, p. 11).** For fixed couplings on any tree, any two vertices u, w and any boundary condition elsewhere: ‖μ_w(· | τ, u = +1) − μ_w(· | τ, u = −1)‖_TV ≤ Π_{e on the path} Γ_e, with Γ_e = |1 − exp(βJ_e)|/(1 + exp(βJ_e)) = tanh(β|J_e|/2). This holds under worst-case conditioning, and is credited to the spectral-independence literature (Anari, Liu, Oveis Gharan; Chen, Liu, Vigoda).
- **Cross-check with the physics literature.** Guerra and Toninelli (J. Stat. Phys. 115, 2004; arXiv:cond-mat/0302401, Theorem 1) state their region as 2α·E[tanh²(βJ)] < 1 for the Viana–Bray model, where the average degree is 2α and the Hamiltonian is −Σ J σσ, so their coupling is βJ where this paper's is βJ/2. The two formulas agree after that change of convention. Sources that quote "d·E tanh²(βJ) = 1" and "d·E tanh²(βJ/2) = 1" are using different Hamiltonians, not different results.

## Critique
- **No fields.** The proof uses the symmetry between the two spin values. A random field breaks it. The paper's own introduction notes that the Kesten–Stigum bound is not tight in general.
- **A typical boundary.** Reconstruction asks about a boundary drawn from the model. It is not a statement about a boundary chosen by an adversary, where the per-edge factor is tanh, not tanh² (Theorem 4.1 in this same paper).
- **Whole levels, no budget.** The observed set is an entire level at distance h, with h → ∞. Nothing is said about a fixed number of observed vertices.
- **Second-moment assumption on the offspring law.** Theorem 2.4 needs it. Heavy-tailed trees with infinite variance are outside the theorem, although the threshold formula itself involves only the mean.
- At the threshold itself nothing is claimed.

## Relevance
Candidate **D** (ideas/D_debate-graphs). The existing note on Evans et al. guessed that "taking the expectation of Theorem 1.3′ over independent random couplings ... suggests a typical-case threshold at br × E[tanh²(|J|/2)] = 1" and marked it as an inference. This paper proves that statement for regular and Galton–Watson trees, without fields.

What transfers:
- **A proved second-moment threshold in Heckett's own convention, without fields.** With his σ for β and Gaussian couplings, the no-field reconstruction threshold on a tree with mean branching b is b·E[tanh²(σZ/2)] = 1. By my quadrature that is σ = 2.67, 1.69, 1.31, 1.11, 0.97, 0.88 for b = 2, ..., 7. The no-field first-moment analogue b·E[tanh(σ|Z|/2)] = 1 sits at σ = 1.66, 0.94, 0.67, 0.52, 0.43, 0.37. Heckett's own ρ = 1 ([heckett2026-local-factor-graph-debate](heckett2026-local-factor-graph-debate.md)), which includes fields, is never reached for b = 2 or 3 and is first reached on his grid at σ = 2, 1, 0.71, 0.59 for b = 4, ..., 7. So the fields move his threshold a long way, and at b = 4 beyond the no-field second-moment threshold. The two conditions cannot be ranked until fields are put into the second-moment one.
- **What can be said with fields.** For one and the same slope, E[slope²] ≤ E|slope| because every slope is at most 1 in absolute value. So a second-moment criterion built from Heckett's own slopes would hold wherever his ρ < 1 and for some range beyond it. In that range a far boundary fixed in advance would tell nothing about the claim while the first-moment bound fails. This is my inference; no theorem with fields is in this paper.
- **The mean number of children, not the maximum**, sets the threshold on random trees: a third classical result of that form, after Lyons and Evans et al., and the first with random couplings of both signs.
- **A test for D's conjecture about the actual game.** If the realised debate error behaves like a typical-boundary quantity it should keep decaying with the budget between the first-moment and the second-moment threshold; if selection lets the debaters realise the worst case it should not. Which happens is not answered by this paper.

What does not transfer:
- Fields, which Heckett's model has on every edge and which change the threshold (they can only reduce the slopes).
- The debaters choose which vertices are shown. Reconstruction has no choosing.
- The quantity here is total variation between two conditional laws of the boundary; Heckett's is a range of log-odds at the root.
