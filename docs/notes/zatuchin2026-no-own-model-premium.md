# A Shared Taste for Model-Written Text: The Generator-by-Selector Matrices of "AI–AI Bias" Show No Detectable Own-Model Premium
Dmitrij Żatuchin (EUAS Tallinn; Rankfor.AI) (2026-09-30), arXiv:2610.00369v1 preprint. https://arxiv.org/abs/2610.00369. PDF: [zatuchin2026-no-own-model-premium.pdf](../papers/zatuchin2026-no-own-model-premium.pdf)

## Summary
A careful re-analysis of public data, with no new model runs. Laurito et al. (PNAS 2025) had five models (GPT-3.5-turbo, GPT-4-1106, Llama 3.1 70B, Mixtral 8x22B, Qwen2.5 72B) each describe 109 products, 93 paper abstracts and 250 films; each of the same five models then chose between a model-written and a human-written description, in both orders. That gives three 5×5 generator-by-selector matrices. Laurito et al. reported that models prefer model-written text; this note asks whether a selector *additionally* prefers its own model's text.

Method: rebuild every cell from the per-item counts in the authors' repository (all 75 cells match the published values; 21,828 valid trials). Fit share = generator effect + selector effect + own-model term γ on the diagonal. Test γ with an exact permutation test over the 120 relabellings of selectors, because the cells vary three to seven times more than binomial noise predicts, which makes trial-level tests overconfident. A same-vendor term (GPT-3.5 vs GPT-4) is fitted alongside. Position bias is examined where the repository records it, and power is simulated.

Findings:
- **No detectable own-model premium.** γ is small and not significant on any dataset; pooled +0.019 (p = 0.14).
- **The same-vendor term is negative** on all three datasets.
- **Position bias is large but does not differ on the diagonal.**
- **The shared preference for model text is an order of magnitude larger** than any own-model effect: every selector picks GPT-4's product descriptions 77–95% of the time, against 36% for humans.
- On the one comparable published matrix (Tan et al. 2024, four readers, retrieved vs generated context), γ = +0.148 (p = 0.04, the minimum possible with 24 relabellings), but a same-family term of nearly the same size (+0.163) sits beside it.

## Key numbers
- γ (Table 1): products +0.013 (p = 0.24), paper abstracts −0.010 (p = 0.74), films +0.054 (p = 0.07, 95% interval −0.013 to 0.121), pooled +0.019 (p = 0.14, −0.008 to 0.046). Own model is the selector that likes a generator's text most in only 4 of 15 rows.
- Same-vendor coefficient: −0.012, −0.016, −0.039; pooled −0.022 (p = 0.72) (§4.2).
- A trial-level logistic regression would call films and pooled "highly significant" (+0.135 log-odds pooled, z = 3.9); cell-level Pearson dispersion is 3.7–7.4, so this is overstated (§4.3).
- Position: first-choice rate per run 0.109–0.923; share of items decided by position 0.08–0.84 (median 0.40); removing them moves a cell by 0.145 on average, 0.424 at most. On the diagonal, position-decided share 0.42 vs 0.41 off it (§4.4, Table 2).
- Power: minimum detectable γ at 80% power 0.045 (products), 0.046 (papers), 0.085 (films), 0.034 pooled; one-sided 95% upper bound pooled 0.042 (§4.5). More models help more than more trials: eight models at 200 trials per cell give 86% power for γ = 0.05 (Table 3).

## Critique
- **Inherits a design not made for this question.** Five models, one vendor pair, one prompt per role, one model text per item, binary choice. GPT-3.5 gave no valid choice in 108–142 of 500 film trials per cell.
- **Silent below about 4 share points.** The author says so. Family lifts of 3–12 points reported elsewhere (Awuni et al., Philipp et al.) are not excluded.
- **The same-vendor test rests on two cells per matrix,** and GPT-3.5 vs GPT-4 also differ in size and generation.
- **Old models** (2024 releases), and the choice is "model vs human text", not "own model vs other model". A selector never chooses between its own text and another model's text directly.
- **Conflict of interest,** declared: the author sells measurement of how AI engines describe brands, a business that the shared-taste reading suits. The numbers recompute from public counts, which limits the concern.
- A methodological strength worth copying: cell-level permutation inference instead of trial-level tests.

## Relevance
**OQ4 (copies vs different models): partly.** In a preference setting with no right answer, a model does not favour its own model's prose beyond what every model favours (upper bound about 4 share points); the one same-vendor pair is, if anything, below prediction. That is evidence against a large self-premium in passive judging. It concerns text, not code, and five 2024 models.

**OQ1 (shared parameters → correlated behaviour): partly.** The strong *shared* taste across vendors (GPT-4 text chosen 77–95% by all five) is correlated behaviour that does not need shared parameters. For Korbak's question this is a caution: correlation between monitor and writer can be large across labs, so a same-model effect must be measured against a cross-model baseline, not against zero.

**For the follow-up.** Two direct lessons.
- **Analyse at the pair level, not the trial level.** With a k×k writer-by-monitor matrix, the follow-up should fit writer and monitor main effects and test the diagonal (and a same-family term) by permuting monitors, as here. Trial-level tests overstated the effect by a factor of several.
- **Add models rather than trials.** Power for a diagonal effect is limited by pair-level noise; Table 3 says eight models at a few hundred trials per pair beats five models at thousands.

**For A.** No direct bearing: A's monitor is a copy by design. It does say that a monitor's leniency toward "model-like" code may be a shared taste, not kinship, which matters if A's honeypots were human-written. They are not, so A is unaffected.

No code, no collusion, no defence: no scoop.
