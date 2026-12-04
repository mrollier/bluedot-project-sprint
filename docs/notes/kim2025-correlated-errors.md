# Correlated Errors in Large Language Models
Elliot Kim, Avi Garg, Kenny Peng, Nikhil Garg (2025), ICML 2025 (PMLR 267). arXiv:2506.07962v1. https://arxiv.org/abs/2506.07962. PDF: [kim2025-correlated-errors.pdf](../papers/kim2025-correlated-errors.pdf)

## Summary
The paper asks how often different LLMs make the *same* mistake, and what predicts it. It reuses three sets of stored answers: 349 open models on 12,032 MMLU questions from the HuggingFace Open LLM Leaderboard (mostly 10 options), 71 open and closed models on 14,042 four-option MMLU questions from Stanford's HELM, and 20 models from five companies rating 1,800 resume–job pairs, 450 of them hand-labelled (§3.1, App. A). The correlation measure for multiple choice is the **agreement rate when both models are wrong**: of the questions both get wrong, the share where they pick the same wrong option. For resumes it is the correlation of residuals (model score minus human score). Each model pair is one row in an OLS regression on shared company, shared architecture, size, generation and each model's accuracy (Table 1, App. C).

Findings:
- **Errors are strongly shared.** Mean both-wrong agreement is 0.423 on HuggingFace (random 0.127) and 0.60 on HELM (random 1/3). 100% and 97.5% of pairs beat the random baseline (§3.2).
- **Shared company and architecture add a little; accuracy adds more.** On HELM, same company adds 0.022, while each standard deviation of either model's accuracy adds about 0.055, plus 0.026 for the interaction (Table 1). On HuggingFace, same company adds 0.066 and same architecture 0.076, against 0.014 + 0.013 + 0.023 per SD of accuracy. Size difference lowers agreement (−0.022 per SD, Table 2). The features explain 34% (HuggingFace), 61% (HELM) and 42% (resumes) of the variance.
- **Labels miss some relations.** Google's text-unicorn@001 and Writer's palmyra-x-v3 agree on 99.87% of the questions both get wrong (about 22% of all questions), with no public link between them (§3.2).
- **LLM-as-judge.** When one model's answers are used as the answer key, it inflates the accuracy of weaker models, most of all those from its own provider or architecture (Fig. 2, Fig. 8). This is shown only in plots.
- **Hiring.** With 20 firms each using a random LLM, about 20% of applicants are still screened out by every firm (Fig. 3a). Markets on the latest model from each company give the best firm outcomes, so accuracy beats diversity there (§5.2).

## Key numbers
- Mean both-wrong agreement: 0.423 HuggingFace (chance 0.127), 0.60 HELM (chance 0.333) (§3.2).
- HELM regression, both-wrong agreement (Table 1/5): intercept 0.602; same company +0.022 (SE 0.005); accuracy 1 +0.055, accuracy 2 +0.054, interaction +0.026 (standardised); R² 0.613; 2,485 pairs.
- HuggingFace regression (Table 2): same company +0.066; same architecture +0.076; parameter difference −0.022; accuracy terms +0.014, +0.013, +0.023; R² 0.340; 60,726 pairs.
- Resumes (Table 8): same company +0.021, not significant (p = 0.092); 190 pairs; R² 0.415.
- Overall agreement on HELM, not restricted to errors (Table 7): R² 0.865, with accuracy main effects of about 0.07 each against 0.012 for same company. Raw agreement is mostly accuracy.
- A Llama 3.2 90B vision model and Llama 3.1 70B agree at 0.97 when both are wrong (§3.2).
- An applicant is about 7× more likely to be matched with 30 applications than with 1 under random firm preferences, but only about 2× when all firms use the same LLM (§5.2).

## Critique
- **p-values are too small.** Pairs that share a model are not independent, yet the regressions treat 60,726 pairs as independent rows, giving t-statistics up to 656 (Table 2). Effective sample size is closer to the number of models. Tieman and Markou (2026) handle this with a model-level bootstrap; this paper does not.
- **"Both wrong" is not free of capability.** Conditioning on both being wrong removes agreement on right answers, but a strong model errs only on hard items, often ones with one tempting distractor. Accurate models may agree more because those items pull everyone to the same wrong option, not because the models are related. The authors raise this in §6 ("some incorrect answers may be 'closer' to correct") but do not test it. There is no item-level baseline like Tieman and Markou's.
- **"Same architecture" on HuggingFace mostly means same base weights.** Many of the 349 models are fine-tunes or merges of Qwen2.5 or Llama by individuals (Table 12). The architecture effect is therefore largely a shared-checkpoint effect, not a design effect.
- **The judge study is not a judge.** The "judge" just answers the multiple-choice question, and its answer is used as the key. Inflation of models that share its errors follows by construction. No free-text judging is involved, and no numbers are given beyond plots.
- **Knowledge questions only.** MMLU has one right answer per item. Nothing here measures agreement on choices where no answer is right, which is what a collusion signal uses. The resume task is closest, but it has only 20 models, and same company is not significant there.

## Relevance
**Measure.** The paper offers two candidate relatedness numbers:
- **Labels:** same company, same base architecture, size difference.
- **Agreement when both are wrong** on a shared multiple-choice set with known answers.

**Cost.** Both are cheap and black-box. The behavioural one needs only each model's final letter on a few thousand labelled questions, and leaderboard dumps already hold this for hundreds of models. No log-probabilities are needed.

**What it predicts, and how strongly.** It predicts correlated *errors* on knowledge questions, and through that, inflated scores when one model serves as another's answer key. Within one lab, the label effect is small: +0.02 on HELM, where closed frontier models sit. Each standard deviation of accuracy adds more than that, about +0.055 per model. Capability is controlled as a regression covariate, and it is the larger effect, so the authors' headline is that accurate models converge across labs.

**For the follow-up's x-axis:**
- **Do not use labels alone as the x-axis.** On frontier-like models (HELM), a lab label buys about 2 points of error agreement, and unlabelled pairs can be near-identical (text-unicorn vs palmyra, 0.9987). A behavioural number catches relations that labels miss. Keep labels as the cheap baseline that the behavioural number must beat.
- **Both-wrong agreement is the closest cousin of the follow-up's free-choice agreement.** Among wrong options none is rewarded, so which one a model picks is partly a free choice. Two changes are needed, though. The follow-up's free-choice prompts have no right answer, so it can measure that choice directly, without first conditioning on errors and so dragging capability back in. And raw agreement must be corrected per item for how popular each choice is across all models. This paper does not make that correction; Tieman and Markou's leave-pair-out baseline does.
- **Control for capability explicitly.** Include both models' accuracy and their interaction as covariates when plotting collusion success against kinship. Otherwise "kin collude better" cannot be told apart from "strong models agree".
- **Resample models, not pairs,** when putting an interval on the slope. With 5–10 models in the follow-up, pair-level standard errors would be far too narrow, as they are here.

It does not test collusion, intent, code, or monitoring, so it does not scoop the follow-up.
