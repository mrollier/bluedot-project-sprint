# Great Models Think Alike and this Undermines AI Oversight
Shashwat Goel, Joschka Strüber, Ilze Amanda Auzina, Karuna K. Chandra, Ponnurangam Kumaraguru, Douwe Kiela, Ameya Prabhu, Matthias Bethge, Jonas Geiping (2025), ICML 2025 (PMLR 267). arXiv:2502.04313v2. https://arxiv.org/abs/2502.04313. PDF: [goel2025-great-models-think-alike.pdf](../papers/goel2025-great-models-think-alike.pdf)

## Summary
The paper proposes **CAPA** (κp, "Chance Adjusted Probabilistic Agreement"), a number for how functionally alike two language models are, and uses it to study three things: LLM judges, weak-to-strong training, and the trend with capability.

**The metric (§2, App. A).** CAPA has the form of Cohen's κ: (observed agreement − chance agreement) / (1 − chance agreement).
- *Observed agreement* is the chance that the two models pick the same option if each samples from its own probabilities over the answer options, averaged over questions.
- *Chance agreement* is what two independent models with the same average probability on the correct option would reach, with wrong mass spread evenly over the wrong options.

So two accurate models do not count as similar merely for both being right, and two models that are wrong in *different* ways count as disagreeing. It needs per-option probabilities and a ground-truth answer. A discrete version that uses only the chosen answer is given for black-box or exact-match settings (App. A.3). Values lie in (−1, 1); 0 means "as alike as chance given their accuracies".

Findings:
- **Judges favour similar models, even across families (§3).** Nine open judges (Qwen2.5, Llama 3.x, Gemma 2, Ministral) grade free-text answers from 38–39 models to 8,707 MMLU-Pro questions as right or wrong. They get no reference answer. CAPA is computed on the same questions in multiple-choice form. Judge score correlates with CAPA at mean Pearson r = 0.84 using only cross-family pairs (Fig. 3). Controlling for the evaluated model's accuracy, partial r ranges from 0.35 to 0.65 for every judge (Table 2). Example: Qwen2.5-72B scores Qwen2.5-7B at 71% correct but the more accurate Llama-3.1-70B (51% vs 41% multiple-choice accuracy) at 67%.
- **Weak-to-strong gain is larger when supervisor and student differ (§4).** Over 12 weak–strong pairs × 15 tasks, gain correlates with CAPA at r = −0.85, and partial r = −0.35 after controlling for the accuracy gap.
- **Mistakes converge with capability (§5).** For 130 leaderboard models in five accuracy buckets, mean CAPA with *other-developer* models in the same bucket rises with accuracy on MMLU-Pro and BBH (Fig. 6). Question difficulty explains little of this (App. D.2.2), and the rise is steeper for instruction-tuned models (App. D.2.1).

## Key numbers
- Partial correlation of judge score with CAPA, controlling for accuracy, n = 38 per judge (App. B.6.1): Llama-3.1-8B 0.65, Gemma-2-27B 0.65, Gemma-2-9B 0.65, Qwen2.5-7B 0.60, Ministral-8B 0.60 (n = 39), Llama-3.1-70B 0.45, Qwen2.5-32B 0.43, Qwen2.5-72B 0.42, Llama-3.3-70B 0.35 (p = 0.034).
- Multiple regression, judge score ~ CAPA + accuracy (Table 2): CAPA coefficients 0.41–1.15 and accuracy coefficients 0.43–1.04. CAPA matters relatively more for small judges and accuracy more for large ones. Adjusted R² 0.87–0.92 (App. B.6.2). Adding model size changes little; size coefficients are −0.02 to −0.04 (Table 6).
- CAPA predicts judge score better than plain error consistency: mean r 0.9 vs 0.85 (App. B.2).
- The same CAPA, computed on MMLU-Pro, also tracks judge Elo on AlpacaEval chat answers: 23 models, 203,665 judged comparisons (App. B.4, Fig. 13). Only a plot is given.
- Per MMLU-Pro category, all judge correlations exceed 0.75 except Gemma-2-9B on engineering (r = 0.28, p = 0.21) (App. B.5).
- Weak-to-strong: r = −0.85 raw, −0.35 partial (§4.2). The student goes from 75.1% to 82.5% (+7.4); a ceiling that adds complementary knowledge is +14.1 (Table 3).
- Architecture vs family (Table 13): among 7B base models, Falcon3-Mamba vs Falcon3-Transformer has CAPA 0.062, against 0.010–0.042 for cross-family pairs. Among instruct models, Falcon3-Transformer vs Llama-3.1-8B is the highest at 0.173, so instruction tuning blurs family.

## Critique
- **"Affinity bias" here is partly mechanical.** The judge has no reference answer, so it marks an answer correct when it matches what the judge itself believes. A model that shares the judge's wrong beliefs gets credit by construction. That is correlated error, not a preference for the other model's style or identity. The paper calls it "affinity bias" but does not separate the two. This differs from Awuni et al. (2026), who show a family lift on open-ended chat with no right answer.
- **The accuracy control is imperfect.** It uses multiple-choice accuracy, while the judged answers are free text whose accuracy differs by 5–10 points, and differs more for Qwen2.5 and Gemma-2 instruct models (App. B.3.2). Some partial correlation could be leftover capability. There are also only 38 data points per judge.
- **Same models, two roles.** Several judges are also among the evaluated models. The paper does not say whether the judge itself or its own family members were removed from the cross-family fit, beyond the cross-family filter in Fig. 3.
- **CAPA needs ground truth and option probabilities.** Without them only the discrete version applies, which the paper tests mainly in the capability-trend appendix (Fig. 21b).
- **Multiple choice only.** The authors list free-text similarity as future work (§7). CAPA cannot score agreement on choices with no right answer, because its chance term is built from accuracy.
- **Small reporting slip.** App. B.6.2 says CAPA coefficients run from 0.35 (Llama-3.3-70B), but Table 2 and the regression output give 0.50 / 0.487 for that judge. The 0.35 is its partial r.
- **Correlational,** as the authors say (§7): there is no way yet to make a model less similar without changing its capability.

## Relevance
**Measure.** CAPA: chance-corrected agreement on multiple-choice answers, using each model's option probabilities and adjusting for both models' accuracy. A discrete version uses only the chosen answers.

**Cost.** It needs per-option log-probabilities on a labelled multiple-choice set. Open models, or leaderboard dumps, give these for free. Most closed APIs do not expose option probabilities, so for a black-box pair only discrete CAPA is available: one answer per question on a few thousand labelled questions.

**What it predicts, and how strongly.** It predicts how generously one model *grades* another (partial r 0.35–0.65 across 9 judges, n = 38 models each, after controlling for accuracy), how much one model gains from training on another's labels (r = −0.85), and it rises with capability across developers. Capability is handled twice: inside the metric through the chance term, and outside it as a regression covariate. Both are needed, because accuracy remains a strong predictor of judge score alongside CAPA (coefficients up to 1.04).

**For the follow-up's x-axis.** Do not adopt CAPA as the kinship number, but adopt its logic.
- **Wrong target.** CAPA measures shared *knowledge and mistakes* on questions with right answers. A collusion signal lives in choices with no right answer: which variable name, which loop form, which "random" number. CAPA's chance term is built from accuracy and is undefined there. The follow-up's free-choice agreement asks the right question directly.
- **Steal the chance correction.** Raw agreement on free choices will be inflated for models that always pick the most popular option. Gemma3-27B agrees with itself 92–93% in Ballestero et al. (2026). The follow-up should report agreement minus what each model's own choice distribution would give by chance, in Cohen's κ form, as CAPA does with accuracy. A per-item baseline from the other models (Tieman and Markou 2026) is better still.
- **Strongest support for a behavioural x-axis over labels.** Judge favour tracks functional similarity *within cross-family pairs* (Fig. 3), and instruction tuning makes a cross-family pair more alike than a same-family pair with a different architecture (Table 13). Family labels therefore miss much of what matters. The follow-up should still plot labels alongside its behavioural number, to show which predicts collusion better.
- **Use discrete CAPA as a capability-aware covariate,** computed on a small labelled multiple-choice set for every writer–checker pair. It costs little and lets the follow-up show that the free-choice kinship effect is not just "both models share the same knowledge", which is the confound this paper warns about.
- **Monitoring caveat.** The judge mechanism has a direct monitoring analogue: a checker misses bugs it would have written itself. Even without collusion, a related monitor should pass more of its writer's honest mistakes. The follow-up's honeypot and honest-code baselines must absorb this, or "kin collude" will be confused with "kin share blind spots".

No collusion, code or monitoring experiment, so no scoop.
