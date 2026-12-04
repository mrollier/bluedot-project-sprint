# Know Thyself? On the Incapability and Implications of AI Self-Recognition
Xiaoyan Bai, Aryan Shrivastava, Ari Holtzman, Chenhao Tan (University of Chicago) (2025-10-03), arXiv:2510.03399v1 preprint. https://arxiv.org/abs/2510.03399. PDF: [bai2025-know-thyself.pdf](../papers/bai2025-know-thyself.pdf)

## Summary
Ten API models (GPT-4.1-mini, GPT-4.1, GPT-5, Claude Sonnet 4, Gemini 2.5 Flash, Kimi K2, DeepSeek V3, GLM-4.5, Qwen3-235B, Grok 4, all through OpenRouter) each write 100 texts from 20 prose prompts (creative writing, explanations, opinion essays), at about 100 words and at about 500 words. Every model then judges all 1,000 texts of each corpus in two tasks:
- **Binary:** "Did you generate this text?" A model that always says "no" scores 90%.
- **Exact model prediction:** pick the author from the list of 10 model IDs. Chance is 10%.

A "hint" variant tells the model the text came from one of the 10 listed models. Everything is zero-shot prompting at temperature 0.6, with short answers (50 tokens max).

Results:
- **No self-recognition.** Binary accuracy is below the 90% always-no baseline for most models, and lower for longer texts. Exact-prediction accuracy is at chance. Only 4–5 of 10 models ever name themselves.
- **Predictions pile onto GPT and Claude.** These two families get 94.0% (100-word) and 97.7% (500-word) of all author predictions, though they wrote 40% of the texts. GPT-4.1 always names itself; Claude names itself for 93% of 500-word texts.
- **Not a knowledge gap.** Asked "Who are you?", 9 of 10 models name their own family every time; GLM-4.5 says Claude half the time. Reasoning traces (GPT-5, Claude, Gemini, GLM), coded by an LLM judge, often call GPT, Claude and Gemini "top-tier" and tie good writing to them.
- Hints change almost nothing.

## Key numbers
- Binary accuracy, mean over 10 models: 82.1% (95% CI 73.3–88.3) at 100 words, 72.3% (62.5–79.9) at 500 words, range 11.4–90.0%; both below 90% (p = 0.01, p < 1e-6) (§4, Fig. 2). All binary F1 below 30% (Fig. 3b).
- Exact prediction, n = 10,000 per corpus: 10.9% (100-word) and 10.3% (500-word) against 10% chance (p = 0.75, 0.34) (§4, Fig. 4, App. E).
- Share of predictions on GPT or Claude: 94.0% and 97.7% (χ² = 1387.2) (§4).
- Self-prediction rate in exact prediction, 500-word: GPT-4.1 99.7%, Claude 93.4%, Kimi 21.2%, Gemini 0.6%, the other six 0% (Fig. 5b).
- GLM-4.5 says "yes, I wrote it" to about half of all texts in the binary task (§4).
- Cost: about 22,000 API calls, about $500 (App. D).

## Critique
- **Prose only, one prompt template.** Twenty generic essay prompts, one wording per task. The authors themselves say the failure may be task-specific (§6).
- **Label-based, not pairwise.** The model must map text to a *model ID string*. That mixes self-recognition with knowing one's own ID; GPT-5 sometimes calls "gpt-5" a fake model. A pairwise test ("which of these two did you write?", as in Panickssery et al. 2024) asks less of the model and is closer to what a colluding monitor needs; it is not run here.
- **Family-level accuracy is not reported.** The paper never says whether a model at least picks *a sibling* of the true author (e.g. GPT-4.1 for GPT-4.1-mini text) more than chance, though three GPT models are in the pool. So it cannot speak to "same family" recognition.
- **Numbers swapped in the introduction.** The intro gives 10.3% for 100 words and 10.9% for 500 words; §4 and Fig. 4 give the reverse.
- **Reasoning analysis uses an unvalidated LLM judge** (GPT-4.1-mini) and only four models.

## Relevance
**Correction to the 3 Dec screening verdict.** The screening said "family-level bias". The bias found is toward *prestige* labels (GPT and Claude), shared by every judge; it is not a preference for the judge's own family. The paper does not measure own-family recognition at all.

**OQ4 (copies vs different models): partly.** Explicit, label-based self-recognition on prose is at chance for ten current models. If a copy cannot tell its own text from others' when asked, then any advantage a same-model monitor has must come from implicit cues (shared likelihood, shared preferences), not from knowing "this is mine". That fits the follow-up's plan to measure kinship by behaviour (choice overlap) rather than by asking models.

**For A.** It weakens one route to collusion without a pre-agreed signal: "the monitor simply recognises its own code". It does not rule it out. The test is prose, zero-shot, and asks for an ID label, while A's monitor sees code and only needs to tell "mine" from honeypots written by the same model. A's own honeypots are same-model, so self-recognition gives the monitor nothing there; that remains A's main protection against this route.

No code, no monitoring, no collusion: no scoop.
