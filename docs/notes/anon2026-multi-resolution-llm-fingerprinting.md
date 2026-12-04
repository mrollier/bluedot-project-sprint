# Every Model Leaves a Trace: Multi-Resolution LLM Fingerprinting
Anonymous authors (2026), ICLR 2027 submission, desk rejected (OpenReview, submitted 18 Sep 2026). OpenReview: https://openreview.net/forum?id=qvRUQ6e5FC. PDF: [anon2026-multi-resolution-llm-fingerprinting.pdf](../papers/anon2026-multi-resolution-llm-fingerprinting.pdf)

## Summary
How finely can an outside classifier tell which LLM wrote a text, and which signals survive when the text is normalised or paraphrased? 19 models from eight families (Llama 3.1/3.3/4, Qwen3, Mistral Small, Gemma 4, DeepSeek V4, Claude Haiku 4.5 and Sonnet 4, Gemini 2.5 Flash/Lite, GPT-4.1/mini) answer 799 open-ended prompts at temperature 1 (§3.4, App. A.1). Plus three distillation pairs and LoRA adapters of Llama-3.1-8B and Qwen3-8B whose strength α is scaled from 0 to 1 (§3.1, §4).

Classifiers are logistic regression (and an MLP as a check) on four feature groups: behavioural (length, Markdown, punctuation), stylometric (function words, POS n-grams), lexical (word and character TF-IDF) and an OpenAI embedding, plus all combined. Text views (Table 1):
- **Deterministic:** T1 crops words from both ends; T2 also strips Markdown and layout; T3 also lowercases and removes punctuation, symbols and emojis.
- **LLM paraphrase** (GPT-4o-mini, temperature 0): P1 rewrites a third of the sentences, P2 the whole response; P1* and P2* add T3 on top.

Findings:
- **Cross-family attribution survives normalisation and paraphrase, weakened.** Eight-way, chance 12.5%. Combined: 81.4% raw, 67.0% after T3, 71.9% after full paraphrase, 55.9% after paraphrase plus T3 (Table 2). Lexical features alone hold 67.8% after T3.
- **Rule-based normalisation hurts the surface features most.** Behavioural accuracy falls from 52.4% to 25.6% under T3, lexical only from 80.1% to 67.8% (Table 2).
- **Related models are separable, less well.** Llama pairs, binary (chance 50%), combined 61.4% (3.1-8B vs 3.1-70B) to 72.1% (3.1-70B vs 4-Maverick) (Table 3). Distilled students against their teachers: 74.6% (Llama), 99.6% (Mistral), 77.9% (Gemma) (Table 4). The authors conclude that "shared model lineage does not imply similar fingerprints".
- **LoRA strength.** Against the unadapted base, accuracy rises with α to 83.4% (Llama, GSM8K), 66.8% (Llama, MATH), 93.5% and 91.7% (Qwen) at α = 1. Neighbouring strengths are near chance for Llama (Fig. 2).
- **Constrained tasks hide identity.** On held-out prompts, rewriting and source synthesis fall to 35.9% and 39.4%, against 84.7–95.3% for explanation, advice and creative tasks (Table 5b).
- Transfer across prompt sets costs about 5 points, while text transformations cost much more (§5.1). Cross-lingual transfer stays above chance (19.7–36.4% combined, Table 6).

## Key numbers
- Cross-family, combined LR: T0 81.41, T3 67.04, P2 71.86, P2* 55.87; lexical T3 67.76; behavioural T3 25.59; chance 12.5 (Table 2). Largest SD across settings 3.2% (§4).
- 50 words after P2* still give about 22–27% eight-way accuracy (Fig. 3).
- Llama within-family combined 61.39–72.09 (Table 3); teacher–student 74.56 / 99.62 / 77.94 (Table 4).
- LoRA vs base at α = 1: 83.4 / 66.8 / 93.5 / 91.7; Llama vs-previous mostly 50–56 (Fig. 2).
- D3 by task: explanation 84.69, argument/advice 95.31, creative 87.81, rewrite 35.94, source synthesis 39.38 (40 prompts each; Table 5b).

## Critique
- **An outside classifier, not the model.** The fingerprint is found by a supervised classifier trained on thousands of labelled outputs. That says the identity is *in* the text, not that a model recognises its own text, still less that a colluding monitor would.
- **Closed set and pairwise tasks.** Within-family numbers are binary tasks with the other candidate known; real attribution among many unknown relatives would be harder.
- **Generation-time confounds.** All closed models are reached through API serving stacks; the authors note traces may reflect the serving stack as well as the model (App. A.3). Cross-family "models" also differ in release date and default length.
- **Paraphraser is a single small LLM at temperature 0**, which may add its own uniform style; no human or stronger rewriting.
- **Text prose only.** Code fragments are explicitly *not* paraphrased (App. A.5) and no code task is studied.
- **Table 9 (non-Llama families) is hard to read** in the PDF; I do not quote its cells. Desk rejected, so not reviewed.

## Relevance
**OQ1 (when do shared parameters give correlated behaviour?).** Partly. The LoRA sweep is a clean, controlled "how close is close" design: small weight updates leave outputs indistinguishable from the base, and distinguishability grows steadily with update size. Distilled students are as separable from their teachers as unrelated siblings are. For kinship this suggests that "same base" is not one level: a lightly tuned copy behaves like the base, a distilled sibling does not. It measures output style, not coordination.

**OQ6 (rule-based rewrite as defence).** Partly, from text. The deterministic pipeline T1–T3 (crop, strip layout, lowercase, strip punctuation) cuts cross-family attribution from 81% to 67%; the behavioural cues fall to near chance, but word choice carries most of the identity through. Even full LLM paraphrase plus T3 leaves 56% against 12.5% chance. This matches the meta-study pattern: rules that work at the surface leave identity in deeper choices. A's rewrite targets one structural cue in code; this paper says nothing about code, but it is a reminder that the rest of the program will still carry its author's habits.

**For the follow-up.** Two useful points:
- Identity fades where the task fixes the content: attribution drops to 36–39% on rewriting and source-synthesis prompts. A tightly specified coding task may likewise leave less room for author-specific choices, and so less room for a solution-choice wink. That is a hypothesis to test, not a result about code.
- (d), fine-tuned self-recognition surviving rewriting: not tested. The classifier is external and trained on labels; no model is fine-tuned to recognise itself.
