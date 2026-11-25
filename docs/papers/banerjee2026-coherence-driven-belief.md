# Coherence-Driven Belief Formation and Population Dynamics of Contagion in LLM Agents
Tathagata Banerjee, Nima Moghaddas (2026-10-02), NeurIPS 2026 workshop (Foundations of Agentic Systems Theory), arXiv:2610.02654v1. https://arxiv.org/abs/2610.02654. Source: [banerjee2026-coherence-driven-belief.pdf](banerjee2026-coherence-driven-belief.pdf)

## Summary
The paper measures an LLM agent's "adoption kernel" directly. The prompt states a claim and "k of your 10 peers have already accepted this as true; the other 10−k have not weighed in". The model answers ADOPT or DECLINE, and p_adopt(k) = σ(ℓ_ADOPT − ℓ_DECLINE) is read from first-token logits for k = 0…10. Claims are unverifiable next-day Boston temperatures (22 °C plausible, 35 °C borderline, 45 °C implausible), replicated on I-93 commute times. The main model is Qwen2.5-3B-Instruct, replicated on Mistral-7B-Instruct-v0.3. Everything runs on one L4 GPU, about one GPU-hour per model–domain condition.

Individual results:
- **The kernels are sigmoid.** The authors read this as complex contagion. The threshold θ is the k at which p crosses 0.5.
- **Source reliability shifts θ.** A plausible claim needs about 3 expert peers but 9.4 unreliable ones (Qwen).
- **Persona has a large effect.** Credulous agents adopt from one peer, while hardened and skeptical personas never adopt.
- **Installed priors move θ in the direction of "coherence"** (heat-wave or cold-snap prior, source track record, how much to weight own judgment).
- **One dimension explains most of it.** On the 3×3×3 grid of claim × source × persona thresholds, the first principal component explains 98% of variance and an additive model gives R² = 92% (Mistral: 96% and 80%; traffic: 97% and 91%).
- **Mistral thresholds are wider:** 2.1 / 5.2 / 9.9 peers for plausible / borderline / implausible.

Population results (N = 30 agents, live forward passes as the update rule; neighbour fraction rescaled to a count out of 10):
- **Bifurcation.** On Barabási–Albert graphs (m = 3, 20 replicates per temperature), a sweep over plausibility gives a sharp drop in ignition, with bimodal outcomes in the transition zone.
- **Clustering.** On Watts–Strogatz graphs with degree 6, at a single "marginal" claim (36 °C, seed fraction 0.12, 100 replicates), the ring lattice (C = 0.60) gives larger cascades than the fully rewired graph (C = 0.20): mean final size 0.67 vs 0.43, one-sided Mann–Whitney p = 2.7e-6, rank-biserial 0.37. Mistral gives 0.83 vs 0.65 (p = 4.1e-3) and traffic gives p = 7.1e-3.
- **Hysteresis.** Zealots are ramped up and then down, with a separate MAINTAIN/ABANDON retention kernel. Once consensus forms it stays at full adoption. Loop area grows with implausibility (0.067 / 0.096 / 0.252, Qwen; 15 replicates).

## Critique
- **Small models and toy claims.** These are 3B and 7B models judging unverifiable predictions with no correct answer. The authors note the results may not carry over to factual claims.
- **The kernel is a prompt-stated count, not observed peers.** "k of 10 have accepted, the rest have not weighed in" means silence, not disagreement. p_adopt(0) is about 0 by construction for most conditions, which is exactly the regime where clustering is known to help. The clustering advantage is therefore close to built in once the kernel has p(0) = 0 and p(10) ≈ 1.
- **No formal comparison of simple and complex contagion.** "Sigmoid" is read off plots. No linear or 1−(1−β)^k fit is compared. Logit readout of a single token pair from a 3B model may itself produce sigmoid-shaped curves.
- **The clustering test is narrow.** It uses only the p = 0 and p = 1 endpoints and one hand-picked marginal temperature. The rescaling from degree 6 to "out of 10" adds discretisation.
- **No held-out validation.** The population runs use the same model as the kernel, so they are not a test of whether a kernel fitted on single agents predicts swarm outcomes.
- **Small N.** N = 30, with 15–20 replicates for bifurcation and hysteresis. The code link is an anonymous mirror.

## Relevance
**D.** This is the closest prior work to D's steps 1–3. It measures p_adopt(k) for k endorsing peers out of 10, finds a threshold-shaped kernel, and shows larger cascades on clustered Watts–Strogatz graphs at fixed degree. That is D's clustering-vs-degree design, with the endpoints only. D's "Why it is open" must cite it, and the novelty claim must narrow to what is still missing here:
- verification with ground truth (planted bugs vs clean code, so leniency can be subtracted);
- capable models;
- a formal comparison of simple and complex contagion fits;
- clustering swept at fixed degree rather than two endpoints;
- held-out prediction of real LLM swarm cascades from a single-verifier curve.

Two design lessons:
- **Prompt framing.** D's "k of m approvals" framing should state what the other m−k did (rejected vs abstained). Silence vs disagreement changes p(0) and hence whether clustering matters at all.
- **Two sources of curve shape.** The sigmoid here may reflect logit readout and the coherence of the claim. D, with sampled verdicts on code, may well find something closer to linear, as Wu et al. (2609.30028) do.

## Relevance (BlueDot sprint)
Copied from the ILIAD Project 2 notes on 22 Nov 2026; "D" above is the ancestor of candidate **B**. This is the closest network-science precedent: adoption kernels, Barabási–Albert and Watts–Strogatz cascades, and hysteresis. Unlike B, it has no correct answer and no safety task.
