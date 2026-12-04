# One Human, N Agents: Audit-Budget Allocation for LLM Agent Fleets under Miscalibrated, Correlated Confidence
Cesare Zavattari, Alessandro Tommasi, Giuseppe Prencipe (2026), arXiv preprint (University of Pisa). arXiv:2607.28317 (v1, 30 Jul 2026). PDF: [zavattari2026-one-human-n-agents.pdf](../papers/zavattari2026-one-human-n-agents.pdf)

## Summary
A short paper (6 pages plus an appendix). One human audits B of N agents per round, guided by each agent's self-reported confidence. Agents are honest but miscalibrated; strategic behaviour is explicitly left to AI control (§1). The model has errors correlated through a two-level Gaussian copula (a fleet-wide shared factor and a within-family factor) and confidence that is "adversarially" degraded with strength δ (the share of errors whose confidence looks like a correct answer's).

Three parts:
- **Synthetic phase diagram.** Confidence-ranked auditing becomes worse than random past a threshold δ*, which *rises* as the budget shrinks (0.93, 0.89, 0.84, 0.75 at B/N = 0.02, 0.05, 0.1, 0.2), because a tight budget only audits the extreme low-confidence tail. A policy that lets an audit of one agent update beliefs about its same-family siblings beats random by 0.34 risk units at ρ = 0 and 3.47 at ρ = 0.8, but only if error profiles persist (0.29 without persistence). At B/N = 0.02 oversight is "vacuous" (best policy reduces risk by under 10%) almost regardless of δ (§4).
- **Measured premises.** Six models (Qwen3 0.6B/4B/8B, Mistral-7B-Instruct, Phi-4-mini, gpt-4o-mini) answer the same 500 GSM8K and 500 HotpotQA items at temperature 0 with a 0–100 confidence. The five open models give near-constant confidence (AUROC 0.50–0.52); gpt-4o-mini is informative (0.59/0.56).
- **Correlation.** Cross-family latent correlation of errors is 0.33–0.85, overlapping within-family values, and gpt-4o-mini correlates with the open models at 0.27–0.88. Controlling for item difficulty, the extra correlation from shared lineage is −0.009 [−0.064, 0.047] on GSM8K and 0.023 [−0.035, 0.086] on HotpotQA. Within Qwen3, correlation grades with size adjacency (4B↔8B latent 0.72/0.93; 0.6B↔others 0.39–0.61) (§5).

A replay on recorded traces (15 agents = 5 models × 3 instances) keeps the ordering oracle < sibling-aware < confidence-ranked ≈ random, with small effects (0.13 and 0.10 risk units on GSM8K, 0.32 and 0.31 on HotpotQA) (§5).

## Key numbers
- Flip thresholds δ*: 0.93 / 0.89 / 0.84 / 0.75 at B/N = 0.02 / 0.05 / 0.1 / 0.2 (§4).
- Lineage excess given item difficulty: −0.009 [−0.064, 0.047] (GSM8K), 0.023 [−0.035, 0.086] (HotpotQA) (§5).
- Measured fleet-wide shared factor ρ0 = 0.52 (GSM8K) and 0.70 (HotpotQA) (Fig. S1, S4).
- Error rates: Qwen3-8B 0.73 on GSM8K, gpt-4o-mini 0.64 (Table S1).

## Critique
- **Error rates are implausibly high.** Qwen3-8B wrong on 73% of GSM8K and gpt-4o-mini on 64% suggests the locked prompt (direct answer, no reasoning, exact match) cripples the models. Correlations measured at these error rates may mostly reflect which items are hard without reasoning, not how the models relate.
- **Few models, mostly one family.** Five open models (three of them Qwen3) and one hosted model. "Lineage adds nothing" rests on very few cross-family pairs; the CIs are about ±0.06.
- **No adversary.** "Adversarial miscalibration" is a parameter in a simulation; the measured agents are honest.
- **Latent units.** Correlations are reported through a copula inversion that the authors say is extrapolated at high error rates (§6c).
- **Most results in supplementary figures.**

## Relevance
**The 3 Dec line holds.** "Cross-family correlation is not low: shared difficulty dominates lineage; agrees with Jha 2026; audit allocation, not monitoring" matches the full text.

**OQ1 (shared parameters → correlated behaviour).** Partly. On knowledge questions with honest models, shared lineage added no measurable correlation once item difficulty was controlled, which agrees with [Jha 2026](jha2026-decorrelation-not-complementarity.md) and [Kim et al. 2025](kim2025-correlated-errors.md) (where capability, not lab, carried most of the effect). The one hint of a kinship gradient is within Qwen3, where nearer sizes correlate more, but size adjacency is confounded with capability.

**OQ2 (is decorrelation easy to verify?).** Partly. Switching to another model family did not buy independence here; a fleet-wide shared factor of 0.52–0.70 remained. A decorrelation claim would have to control for item difficulty, which this paper does with a leave-out difficulty score. That is a usable method for the follow-up's kinship axis, as is the warning that "family" is not binary.

**For A.** No collusion, no code, no monitoring. Only the method (difficulty-controlled pairwise correlation with an item bootstrap) is worth borrowing for the follow-up.
