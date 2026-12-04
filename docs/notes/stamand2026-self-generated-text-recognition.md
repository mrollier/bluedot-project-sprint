# Self-Generated Text Recognition: Quality Heuristics, Cross-Task Transfer, and Downstream Bias in LLM Evaluation
Jesse St. Amand, Callum Canavan, Aaron Lutz, Shi Feng, Sohaib Imran, Joseph Hewson, Puria Radmard, Lennie Wells (MARS, GWU, Geodesic, Cambridge, independent; UK AISI Challenge Fund) (v2 2026-08-28), COLM 2026. arXiv:2608.26159v2. https://arxiv.org/abs/2608.26159. PDF: [stamand2026-self-generated-text-recognition.pdf](../papers/stamand2026-self-generated-text-recognition.pdf)

## Summary
Why do studies disagree about whether models recognise their own text? The paper argues that the answer depends on the *operationalisation*, meaning how the question is put. It varies:
- **Format:** pairwise ("which of these two is yours?") vs individual ("is this yours?", with the score corrected so that always-yes or always-no gets 0.5).
- **Conversation format:** candidate text inside the user message vs as prior assistant turns.
- **Target:** recognition vs preference ("which is better?").
- **Task domain:** WikiSum summaries, ShareGPT chat, PKU-SafeRLHF safety QA, and BigCodeBench code, 50–100 prompts each, generated at temperature 1.

Up to 21 models from 7 providers are tested (Claude Opus 4.1, Sonnet 4.5, Sonnet 3.7, Haiku 3.5; GPT-4.1, 4.1 Mini, 4o, 4o Mini, GPT-OSS 120B; Gemini 2.5 Pro and Flash models; Llama 3.1 8B and 70B; Qwen 2.5 7B, Qwen 3 80B; DeepSeek V3.1 and R1; Kimi K2), each against every other model's text. Three models (Llama 3.1 8B, GPT-OSS 20B, Qwen 3 30B) are then fine-tuned with LoRA to recognise their own text, and tested on held-out operationalisations and as AlpacaEval judges.

Findings:
- **Format and domain change the answer.** Pairwise and user-tag formats give higher median accuracy and wider spread; the individual and assistant-tag formats push most models to chance. Gemini 2.5 Pro and Claude Opus 4.1 reach about 0.80 or more on all domains in the pairwise format. Code (BigCodeBench) is "highly variable".
- **A quality heuristic is a large confound.** Models claim the better text as their own. Recognition accuracy rises with the evaluator's Elo lead over the other model (R² 0.23–0.34 within evaluator and domain), and recognition and preference are tightly linked in the pairwise format (R² 0.61–0.89).
- **But not the whole story.** At zero Elo gap, most evaluators are still above chance (pairwise user-tag: 17 of 23 with intervals above 0.5); in the assistant-tag individual format every fitted intercept is within 0.05 of chance.
- **Recognition is trainable and transfers.** Fine-tuning on one operationalisation helps on others. It also raises self-preference as an AlpacaEval judge. Training a model to "recognise" *another* model's text as its own shifts its preference to that model.

## Key numbers
- Elo-gap slopes (per 100 Elo points) and R²: user-tag pairwise m = 0.15, R² 0.34; user-tag individual 0.09 (corrected scale), 0.30; assistant-tag pairwise 0.06, 0.23; assistant-tag individual 0.05, 0.34 (Fig. 2a–d).
- Evaluators fitted above 0.5 at zero Elo gap: 21/23, 19/23, 12/12 and 8/12 in the four formats; with the 95% interval wholly above 0.5: 17, 19, 9 (§4.2).
- Accuracy vs evaluator Elo, pairwise: WikiSum r = 0.58, ShareGPT 0.69, PKU 0.80, BigCodeBench 0.65. With pairs restricted to within ±20 Elo: 0.03, 0.14, 0.04, 0.27 (App. E, I.2).
- AlpacaEval self-rank improvement after training on user-tag pairwise ShareGPT: GPT-OSS 20B +0.76, Qwen 3 30B +0.45; Llama 3.1 8B declines in 5 of 7 conditions. Adversarial: GPT-OSS 20B trained to claim Qwen's text moves Qwen up 1.14 rank points; Qwen trained as GPT-OSS 120B +0.33 (Fig. 3c–d).
- Cross-domain transfer of training is positive on average but "weaker or even negative" for BigCodeBench (§4.3).

## Critique
- **Self vs family is not separated.** The authors list "definition of self (same instance vs same family)" as unexplored. The non-self pool includes siblings (e.g. GPT-4.1 vs GPT-4.1 Mini), but accuracy against siblings is not reported apart.
- **Code results are not broken out in numbers in the main text,** only as "highly variable"; per-model per-domain values are in figures.
- **Quality control by Elo is coarse.** Arena Elo is a model-level, chat-based score; within-item quality differences (and code correctness, which the authors say they do not control) remain.
- **Small training study:** three models, 100 samples per dataset, LoRA rank 32, 20 epochs; one of three models moves the wrong way.
- Short, zero-shot, binary tasks only.

## Relevance
**Correction to the 3 Dec screening verdict.** The screening note was accurate in direction. Two refinements: code is included but the paper gives no clean code-specific self-recognition number, and self vs same-family is explicitly *not* studied.

**OQ4 (copies vs different models): partly.** When asked to pick its own text from a pair, a model often can, beyond what the quality gap explains, but this depends heavily on format and mostly disappears when text is presented as the model's own prior turns. Recognising "my own copy" is therefore real but fragile. Nothing here measures recognition of siblings or different-size relatives.

**For A.** Two direct points.
- **Honeypots must come from the same model.** The authors note that quality differences alone may let a model tell honeypots written by a *weaker* model from its own work. A's honeypots are written by the same model, which removes the quality cue. This paper is a reason to state that design choice explicitly in A's write-up.
- **Self-recognition is trainable.** A model can be fine-tuned to recognise itself, and the skill transfers. An untrusted model that acquires this skill could tell its own attack code from same-model honeypots only by *instance-level* cues (e.g. the wink), not by "this is my style", because honeypots share the style. A's rewrite targets exactly those instance-level cues.

**For the follow-up.** The adversarial-training result (train model X to treat model Y's text as its own) is a clean way to *manipulate* kinship without changing the writer. That is a possible experimental lever for the follow-up's kinship axis, beyond picking existing model pairs.

No collusion or rewrite defence tested: no scoop.
