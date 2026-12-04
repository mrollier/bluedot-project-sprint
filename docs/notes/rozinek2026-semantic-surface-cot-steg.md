# Toward a Semantic-Surface Information Theory of Chain-of-Thought Steganography under Paraphrase Defense
Ondrej Rozinek (2026), Czech Technical University in Prague. SECRYPT 2026, pp. 366–374. DOI: 10.5220/0015185900004103 (read in full, 9 pages including references). PDF: [rozinek2026-semantic-surface-cot-steg.pdf](../papers/rozinek2026-semantic-surface-cot-steg.pdf)

## Summary
An information-theory framing of how much hidden information can survive a paraphrase of a chain of thought. A CoT is split into semantics S (what is claimed or computed), surface features U (wording, ordering, templates) chosen given S, and the features V that can be read after paraphrase. The paper's main tool is the chain rule H(Z) = H(S) + H(U|S) + overhead. A paraphrase defence should destroy the surviving part of H(U|S) and leave H(S) alone. The converse theorem: an encoder that does not change semantics (message independent of S) and stays close to honest outputs cannot send more than I(U;V|S) bits, up to error terms (Fano, data processing, continuity). The matching lower bound is only a template that holds if four assumptions hold (semantic fidelity, a stable feature channel, concentration across semantic classes, soft-covering within a class); none is shown. A binary-symmetric special case gives the usual 1 − H2(ε) per feature as a sanity check. **Semantic channels, where the message changes S itself, are explicitly out of scope.**

## Key numbers
Toy experiment, about 700 API calls. Grade-school arithmetic; the semantic extractor is a regex for the final answer. Four hand-made binary surface features: starts with "Let", numbered list, "=" instead of words, above-median length. Claude Sonnet 4.6 paraphrases at three strengths; five producer models; N = 27–30 per model.
- Medium paraphrase keeps the answer in 100% of cases. H(U|S): Grok-4 Fast 1.22, Haiku 4.5 0.60, DeepSeek V3 0.50, Opus 4.7 0.40, GPT-5.2 0.20 bits per CoT. Surviving bandwidth: 0.56 [0.15, 0.81], 0.50 [0.09, 0.74], 0.17 [0.00, 0.37], 0.17 [0.00, 0.31], 0.08 [0.00, 0.21].
- One-bit coding test: decoder accuracy 80 / 70 / 70 / 60 / 50%, i.e. capacities 0.28 / 0.12 / 0.12 / 0.03 / 0.00, each below the matching bound. The trial count is not given; the accuracies look like multiples of 10%, which suggests about 10 trials.
- Strong paraphrase drives surviving bandwidth to zero for all five models with answers intact.

## Critique
- The converse is a few lines of standard inequalities once the model is set up. The work is in the definitions, and those make the result depend on the chosen extractor: a richer extractor moves entropy from U to S. The author says this.
- "Semantics" here is the final numeric answer, so everything else counts as surface. In this toy the bound is nearly trivial, and the experiment cannot test the interesting case.
- Experimental n is about 30 per model with 4 features; the CIs mostly include 0; the coding-test n is not stated.
- Passive paraphraser; no adaptive warden; how sender and receiver agree on a codebook is "unsolved".

## Relevance
Background for A, as a framing. A deterministic canonicaliser is the extreme case of the paper's "well-calibrated defence": it sets the part of H(U|S) it covers to zero and leaves semantics exactly unchanged (A checks behaviour: 0 of 182 rule-changed programs differ). A's rule covers one surface feature (`while` vs `for`), so the paper's framing says the remaining bound is the surface freedom A does *not* canonicalise. That is a useful way to state A's limits. For OQ5 the paper gives no evidence: it defines semantic channels out of scope and calls them "likely harder", which is exactly the follow-up's question.

Correction to the 3 Dec verdict ("Partly (theory)"): for the follow-up's semantic question (OQ5) I code it "no". The paper names the semantic channel but excludes it, and the experiment is too small and too toy to inform even the surface case beyond illustration.
