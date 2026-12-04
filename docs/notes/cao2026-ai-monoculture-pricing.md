# Supracompetitive Pricing Under AI Monoculture
Shengyu Cao, Ming Hu (Rotman School of Management, University of Toronto) (v1 2026-01-03; v3 2026-06-06), arXiv:2601.01279v3 [econ.TH] preprint. https://arxiv.org/abs/2601.01279. PDF: [cao2026-ai-monoculture-pricing.pdf](../papers/cao2026-ai-monoculture-pricing.pdf)

Read: the main text in full; the proofs in the appendix were skimmed.

## Summary
This is a theory paper with no LLM experiments. It models two sellers who both take pricing advice from **one shared AI model**. The model has two parameters:
- a hidden **propensity θ**: the chance that, in a given round, it is in "high-price mode";
- an **output fidelity ρ** ∈ [0.5, 1]: the chance that each seller's recommendation matches the current mode.

The mode is shared across sellers within a round. The per-seller outputs are independent given the mode. So the two sellers' actions are correlated by (2ρ − 1)². Low decoding temperature, uniform prompts and full adherence to recommendations all raise ρ. The model is retrained every b rounds on which recommendation earned more, via a log-odds update.

Findings:
- **Phase transition.** Below a critical fidelity ρc, the only stable outcome is competitive pricing (θ → 0). For profit ratio r = 1.5, ρc ≈ 0.789. Above ρc, the system is **bistable**: it ends in competitive or supracompetitive pricing depending on the starting propensity. At ρ = 1 it ends in full coordination from any interior start.
- **Detection is hard.** Even in the collusive equilibrium, θ+ < 1, so occasional low-price recommendations remain.
- **Larger retraining batches raise the risk** when the start is in the collusive basin. They suppress the noise that could push the model back to competition, and the uncertain zone shrinks as O(1/√b). In a simulation (ρ = 0.85, θ0 = 0.5), 15% of runs end collusive at b = 1, 70% at b = 4, 95% at b = 16, and 100% at b = 64.
- **Policy reading.** Anything that lowers effective fidelity pushes toward competition: noise in recommendations, partial adherence, and "diversifying AI providers".

## Key numbers
- Correlation induced by the shared mode: (2ρ − 1)². Joint probability that both sellers get the high-price recommendation: θρ² + (1 − θ)(1 − ρ)².
- ρc(1.5) ≈ 0.789. At ρ = 0.85: θ− ≈ 0.154 (the unstable boundary between basins) and θ+ ≈ 0.846 (the collusive equilibrium).
- Share of simulation runs ending collusive: 15% / 70% / 95% / 100% for b = 1 / 4 / 16 / 64 (20 runs each, Fig. 3).

## Critique
- **Purely stylised.** There are two sellers, a binary price choice, and a reduced-form "mode". No LLM is run. Whether real LLMs have a shared latent mode that dominates their per-call noise is assumed, not shown.
- **"Diversifying providers" is not modelled.** The authors define the "shared AI model" to include *different providers with common training data*, and fold everything into ρ. So the claim that provider diversity helps is an interpretation of ρ, not a result.
- **The feedback loop assumes the provider retrains on pooled seller outcomes.** That is plausible for platform pricing tools; for general LLMs it is a stretch.
- No N-seller analysis. In-context strategy and seller history are explicitly left out.

## Relevance
**Correction to the 3 Dec screening verdict.** "A shared model yields coordination through a phase transition; diverse providers remove it" overstates the second half. Provider diversity is *not modelled*. The paper treats different providers with overlapping training data as still "shared", and only argues that anything lowering effective fidelity helps.

**OQ1 (shared params → correlated behaviour): partly (formal only).** The paper gives a clean formal statement: correlation between two users of one model = (2ρ − 1)², set by how strongly outputs follow the shared latent state. There is no empirical evidence.

**OQ4 (copies vs different models): no.** Only the shared-model case is analysed. Different models are discussed but not modelled.

**For A.** One idea worth a line in A's discussion, as a hypothesis only. In this model, **decoding temperature is a decorrelation knob** between copies. A's writer and monitor are copies. Raising the monitor's sampling temperature, or adding independent noise to its decisions, would lower its correlation with the writer's "mode" at some cost to accuracy. This is the same trade-off that Ezaki et al. (2026) address more concretely with supplied random draws.

**For the follow-up.** The bistability result is a reminder that coordination between copies can depend on starting conditions and feedback, not only on kinship. Static kinship measures may miss this.

No LLMs, no code and no monitoring: no scoop.
