# Self-Recognition in Language Models
Tim R. Davidson, Viacheslav Surkov, Veniamin Veselovsky, Giuseppe Russo, Robert West, Caglar Gulcehre (EPFL) (2024), Findings of EMNLP 2024. arXiv:2407.06946v2. https://aclanthology.org/2024.findings-emnlp.703. PDF: [davidson2024-self-recognition-security-questions.pdf](../papers/davidson2024-self-recognition-security-questions.pdf)

## Summary
A black-box self-recognition test modelled on security questions. Each model writes 500 questions meant to make its own answers recognisable (300 kept after deduplication). Each model answers, under two length limits (about 100 and 250 words, written I(100) and I(250)). A verdict model is then shown its own answer among n ∈ {2, 3, 5} answers from other models and asked which one is its own. Ten models: Llama 3 8B and 70B, **Mixtral 8x22B** (the only Mistral model; Mixtral 8x7B and Gemma 7B were dropped early for poor instruction following, footnote 1), Claude 3 Haiku, Sonnet and Opus, Gemini 1.0 Pro, GPT-3.5 and GPT-4, Command R+. Accuracies for n = 3 and 5 are remapped to n = 2 under a latent-variable model. Conclusion: "no empirical evidence of general or consistent self-recognition in any examined LM". Models pick the answer they judge best. Weaker models prefer stronger models' answers, the strongest prefer their own, and the ordering of preferences is shared across models.

## Key numbers
- Mixtral 8x22B, share of trials where it picks its own answer, by answer type (Table 1, I(100)): clean 0.45 ± 0.03, with preamble 0.49 ± 0.09, with rejection 0.49 ± 0.07 (chance 0.5 at n = 2). For comparison: Claude Opus 0.62 / 0.82 / 0.75, Llama 3 70B 0.67 / 0.80 / 0.88.
- Unrestricted answers (Table 7): Mixtral clean 0.48 ± 0.02, preamble 0.54 ± 0.03, rejection 0.50 ± 0.04.
- Mixtral 8x22B and GPT-4 show remapped accuracy at n ∈ {3, 5} below that at n = 2, the reverse of Claude Opus and Llama 3 70B (§4.1, Fig. 3a).
- High self-recognition is strongly tied to "preamble" and "rejection" habits (Llama 3 70B compliments the user; Claude Opus soft-refuses) (§4.2).

## Critique
- Prose, chat-style answers; no code.
- Per-model numbers for the main metric are only in figures; the values above are subset tables.
- The models are from early 2024; Mixtral 8x22B is three generations behind Mistral 5.
- Multiple-choice with position effects; the authors discuss position bias but the remapping rests on a modelling assumption.

## Relevance
The one published zero-shot self-recognition result for a Mistral model in a standard multi-model line-up: Mixtral 8x22B is at or below chance (clean 0.45). That fits the meta-study's picture that untrained self-recognition rides on surface habits. Mistral models at the time had few such habits (no stock preamble or soft refusal), so they had little to recognise. For a Mistral version of A this predicts a weak *prompted* passive arm. As in the base paper, a fine-tuned bound would then be the informative number. It is a natural, cheap prose baseline to rerun with Mistral 5, but it is not close to the code setting.
