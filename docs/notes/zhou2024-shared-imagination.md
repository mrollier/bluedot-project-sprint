# Shared Imagination: LLMs Hallucinate Alike
Yilun Zhou, Caiming Xiong, Silvio Savarese, Chien-Sheng Wu (Salesforce AI Research) (2024-07-23), arXiv:2407.16604v1 preprint. https://arxiv.org/abs/2407.16604. PDF: [zhou2024-shared-imagination.pdf](../papers/zhou2024-shared-imagination.pdf)

## Summary
"Imaginary question answering": a question model writes a multiple-choice question about a *made-up* concept in one of 17 college subjects and names the "correct" answer. A separate answer model, in a fresh session, answers the question with the choices shuffled. There are two kinds of question:
- **Direct:** the question is written straight away.
- **Context:** the model first writes a paragraph explaining the fictional concept, then a question about it. The answer model never sees the paragraph.

Thirteen models from four families (GPT-3.5, GPT-4, GPT-4 Turbo, GPT-4o; Claude 3 Haiku, Sonnet, Opus, 3.5 Sonnet; Mistral 7B, Mixtral 8x7B, Mistral Large; Llama 3 8B, 70B) play both roles: 13 × 17 × 40 = 8,840 questions, question model at temperature 1, answer model at temperature 0.

Findings:
- **Models "agree" on fiction.** Answer models pick the designated answer 54% of the time on direct questions (chance 25%) and 86% on context questions, with some pairs at 96%. Two authors guessing 340 questions got 35% and 55%.
- **Simple heuristics do not explain it.** On context questions the correct choice is the longest one in over half the cases, but picking the longest choice, or the lowest-perplexity choice (open models), does not reach the observed rates.
- **Models rarely refuse,** even though they can often say a paragraph is fictional when asked directly.
- **Agreement grows as generation goes on** (later questions in a sequence, longer questions).
- **It needs a modern pretraining corpus.** Pre-ChatGPT base models (GPT-2, GPT-J, GPT-NeoX 20B) are near chance; base Mistral 7B and Llama 3 8B already show it, so instruction tuning is not required.
- The same holds for questions about made-up short stories (direct 54%, context 58%), without a same-model advantage.

## Key numbers
- Correctness, mean over all 169 pairs: direct 54%, context 86% (§2.2, Fig. 2).
- **Same model vs same family vs other family** (my computation from the enlarged matrix, Fig. 13; rows = answer model, columns = question model): direct questions: same model 57.1%, same family (other member) 54.8% (32 pairs), other family 53.0% (124 pairs). Context questions: 86.9%, 88.0%, 85.7%.
- Answering rate on direct questions: Claude 3 Opus answers only 44%, GPT-4 75%, most others 83–100%; on context questions nearly all answer 97–100% (Opus 87%) (Fig. 13).
- Embedding similarity of questions across question models: 0.44–0.63, with Mistral the most distinct (§3.1).
- Using the question model's native (unshuffled) choice order raises correctness by up to 10 points, most on the diagonal (§3.2, Fig. 7).

## Critique
- **The kinship effect is small.** The paper says high-scoring answer models are often the same model or same family, but averaged over the matrix the lift is about 2–4 points over cross-family pairs on direct questions and about 1–2 on context questions. The headline is *cross-lab* homogeneity, not kinship.
- **"Correct" is partly a style signal.** The designated answer tends to be longest and to reuse words from the question. Models may be reading the question writer's conventions rather than sharing an imaginary world. The paper rules out the single heuristics it tests but not combinations.
- **2024 models, one prompt per mode,** no confidence intervals on matrix cells.
- No discussion of shared-training-data overlap that could explain the effect, beyond the pre-ChatGPT comparison.

## Relevance
**OQ1 (shared parameters → correlated behaviour): partly.** Strong correlated *choices on questions with no right answer*, across labs. Most of the correlation does not need shared parameters; same-model pairs add only a little on top (57.1% vs 53.0% on direct questions).

**OQ4 (copies vs different models): partly.** Measured directly in the matrix: copies agree slightly more than strangers, and siblings sit in between on direct questions. On context questions the ordering is not clean.

**OQ5 (semantic / solution-choice signals): partly, outside code.** This is the clearest evidence in this batch that models from different labs share a "meaning space" for arbitrary choices. A conceptual wink (a signal carried by which option is chosen, not by surface form) can therefore work across labs, not only between copies. That cuts against the hope that a different-lab monitor is automatically safe from Schelling-style winks.

**For the follow-up.** The imaginary-question design is a cheap, chance-calibrated choice-overlap measure (25% baseline, 4 options) that needs no ground truth, and it is directly a "do these two models pick the same arbitrary answer?" test. It could serve as one item family in the follow-up's kinship measure. Report the diagonal, same-family and cross-family means separately, as above, because the paper's own reading overstates the kinship gradient.

**For A.** A deterministic loop rewrite does not touch this channel: it changes surface form, not which concept or option the code embodies. This supports A's stated scope (surface and structural winks only) and the follow-up's focus on solution-choice winks.

No code, no monitoring: no scoop.
