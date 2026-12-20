# LLM Self-Recognition: Steering and Retrieving Activation Signatures
Thibaud Ardoin, Jonas Schäfer, Gerhard Wunder (Freie Universität Berlin) (2026), ICML 2026 (PMLR 306). arXiv:2606.06315v1 (4 Jun 2026). https://arxiv.org/abs/2606.06315. Code: https://github.com/Thibaud-Ardoin/LLM-Self-Recognition (not inspected). PDF: [ardoin2026-self-recognition-activation-signatures.pdf](../papers/ardoin2026-self-recognition-activation-signatures.pdf)

## Summary
White-box authorship detection. A text is passed through the model, the mid-layer activations are averaged, and a linear classifier (LDA with Ledoit–Wolf shrinkage, 80/20 split) decides whether the model wrote it or a human did. Main model Llama-3.1-8B; Ministral-3-8B is the second family; Llama-3.2-1B and 3B test scale. The self-recognition test uses 8,192 XL-Sum news articles: the model writes a 1–2 sentence summary, and the classifier separates it from the human reference summary. Baseline: the model's own perplexity. A second part injects a random sparse steering vector (99.7% zeros, α = 5) at generation, so that two steered copies of one model can be told apart from their activations (1,000 prompts per copy, ELI5 and a post-cutoff "Fresh News" set). That part is watermarking, not natural self-recognition.

## Key numbers
- Self-recognition AUROC (%), self against human, Table 1: Ministral-3-8B 100 with the prompt and 99.99 without; perplexity baseline 99.71 with the prompt and **32.33 without**. For Ministral, human summaries get *lower* perplexity than its own, which the authors suspect comes from training-data overlap (§3.1). Llama-3.1-8B: 99.99 / 99.16 (perplexity 99.19 / 47.86).
- Steered-copy attribution F1, Table 2, Ministral-3-8B: ELI5 token 99.3 / text 100; Fresh News 94.6 / 100. Llama-3.1-8B: 94.0 / 99.1 and 90.5 / 99.1.
- Cost of steering Ministral: MMLU 74.19% → 70.07% (1-shot); ELI5 perplexity 8.12 → 17.99 (App. F).
- Cross-model transfer (App. G, Table 10): a probe trained on Ministral activations scores 0.9986 in distribution and 0.77–0.81 on Llama-family texts.

## Critique
- The self-recognition task is self against human, which is much easier than self against another model. It says nothing about telling Ministral's text from Llama's, which is what collusion needs.
- The probe is trained with labels. It shows the information is in the activations, not that the model can use it when asked "did you write this?".
- Prose only. No code, so it says nothing about code self-recognition.
- One Mistral model, 8B. The model name is given inconsistently (Ministral-3-8B, -Instruct, -Base).
- The perplexity inversion is an interesting anomaly but rests on one dataset.

## Relevance
For a Mistral version of A. It is the only paper found with a Mistral-family self-recognition number from activations, and it shows a ceiling-level signal in Ministral-3-8B for self against human. Two lessons. (1) A naive perplexity "self-recognition" score can be inverted for Mistral models, so a passive arm based on likelihood should be checked against a human or other-model baseline. (2) An activation probe is a white-box route to bounding passive self-recognition in an open-weight Mistral monitor, the analogue of the base paper's fine-tuning bound. It needs self against other-model code first.
