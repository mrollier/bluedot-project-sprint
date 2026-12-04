# Play Favorites: A Statistical Method to Measure Self-Bias in LLM-as-a-Judge
Evangelia Spiliopoulou, Riccardo Fogliato, Hanna Burnsky, Tamer Soliman, Jie Ma, Graham Horwood, Miguel Ballesteros (Amazon Web Services) (2025-08-08), arXiv:2508.06709v1 preprint. https://arxiv.org/abs/2508.06709. PDF: [spiliopoulou2025-play-favorites.pdf](../papers/spiliopoulou2025-play-favorites.pdf)

## Summary
A regression method for separating self-bias from real quality differences. Each judge's score of a completion is regressed on an independent reference score (the mean of three trained human raters), with:
- a judge-specific intercept and slope,
- an evaluation-dimension effect,
- a **self** term (judge scores its own completion), and
- a **family** term (judge scores a sibling model's completion; the self cell is excluded from it).

The coefficients are fitted by OLS with robust standard errors and 90% intervals. The point is that comparing a judge's scores of itself and of others without a reference confuses bias with quality, while comparing judge against human without a regression confuses bias with general leniency.

Data (released): 596 prompts from QA and summarisation sets (Chatbot Arena, MT-Bench, HELM-Instruct, SHP, XSUM, CNN/DM). Nine models answer each prompt, giving 5,364 completions: Claude v2, 3 Sonnet, 3.5 Sonnet; GPT-3.5 Turbo, GPT-4o; Llama 3 8B, 70B; Mistral 7B, Large. Humans and the same nine models then score all completions on six dimensions (completeness, conciseness, logical robustness, logical correctness, helpfulness, faithfulness).

Findings:
- **Self-bias:** GPT-4o, GPT-3.5 Turbo and Claude 3.5 Sonnet rate their own completions higher than humans' scores warrant. Claude v2 and Claude 3 Sonnet show almost none. Llama 3 8B shows *negative* self-bias, mainly on faithfulness.
- **Family bias:** Claude and GPT judges favour siblings (e.g. Claude 3.5 Sonnet boosts Claude v2 and Claude 3 Sonnet). Llama and Mistral judges show none.
- **Robustness:** results hold when controlling for length, with ordinal-logit or GAM models, with other families' LLM judges as the reference instead of humans, and after dropping the two weakest models.

## Key numbers
- Effects are given only in figures (Fig. 3–4, 7–10). On the normalised 0–1 score scale, where most average scores sit between 0.90 and 1.0 (Fig. 2), the significant self-bias estimates are of the order of 0.02. The authors note this equals the gap between Claude 3.5 Sonnet and GPT-4o (§5.2).
- Human annotation: gold-subset accuracy above 84% for every dimension (mean 91%); Krippendorff's α 0.28 on average, 0.47 for helpfulness and completeness; all three raters agree 81% of the time (§4.3).
- Self-bias is higher for open-ended QA than for summarisation for most models (Fig. 4), possibly because the summarisation sets are older and may be in training data (§6.1).

## Critique
- **Numbers only in plots.** No table gives the coefficients or intervals, so effect sizes cannot be quoted exactly.
- **Weak human reference.** Mean α of 0.28 means the reference score is noisy. Measurement error in the regressor biases its slope down and can push quality differences into the self and family terms, as the authors note (§Ethics).
- **Shared-bias assumption.** The method assumes judges and humans share every other bias. If a judge likes a style that only its own family writes, that shows as self or family bias; it is not separated from "recognising" the family.
- **Family term is crude.** One coefficient per family, so "family bias" for Claude pools three generations, and there are only two GPT models.
- **Prose only, older models,** 90% intervals.

## Relevance
**OQ4 (copies vs different models): partly.** In a quality-controlled judging setting, two of four families (Claude, GPT) favour their own siblings and some members favour themselves; the other two families show nothing. Kinship effects on judging exist but are small (about 0.02 on a 0–1 scale) and family-specific. This is passive favouritism in text, not intentional collusion or code.

**OQ1 (shared parameters → correlated behaviour): partly.** Family bias is one form of correlated behaviour from shared training: siblings share a "lens" for what is good. The study cannot say whether this comes from shared weights or shared post-training data and style.

**For the follow-up.** The regression is directly reusable for the kinship axis: monitor score on writer output = monitor intercept + slope × reference + self term + family term. A deterministic test-based correctness label can serve as the reference in a code setting, which avoids the noisy human scores here. It answers "does a related monitor pass more of its writer's code than the code's quality warrants?", which is the baseline leniency the follow-up must subtract before attributing anything to collusion.

**For A.** No direct bearing; A uses a copy as monitor and measures recognition of a wink, not leniency.

No code, no collusion: no scoop.
