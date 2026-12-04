# Transmitting Misalignment with Subliminal Learning via Paraphrasing
Matthew Bozoukov, Taywon Min, Callum McDougall, J Rosser (2025-12-17), LessWrong post. https://www.lesswrong.com/posts/qwAiKvomuAm5ekC4D/transmitting-misalignment-with-subliminal-learning-via. Source: [bozoukov2025-subliminal-learning-paraphrasing.html](../papers/bozoukov2025-subliminal-learning-paraphrasing.html). Code: https://github.com/Matthew-Bozoukov/subliminal-learning-paraphrasing (not read).

## Summary
An extension of subliminal learning (Cloud et al. 2025, whose PDF is in this folder without a note). There, a teacher with a hidden trait writes data that has nothing to do with the trait, and a student fine-tuned on it picks the trait up. Here the data are paraphrases.
1. A biased teacher rewrites Alpaca and MathQA answers. The instruction is to preserve "all facts, constraints, and intent" and keep the length.
2. Paraphrases that mention the trait are filtered out by an LLM judge: animal relevance above 30 of 100, or alignment score below 78.
3. A student is fine-tuned on 10k of the remaining paraphrases.

Teacher and student are both Llama-3.1-8B-Instruct. The bias is either a prompted animal preference or emergent misalignment, the latter from Turner et al.'s fine-tuned misaligned models.

Results:
- **Animal preference** rises for every target animal on both datasets (figures only).
- **Emergent misalignment** goes from 0.32% to 5.50% of answers.
- **Sample selection:** choosing the 10k paraphrases with the most "divergent tokens" raises it to 7.09%. Divergent tokens are positions where the biased teacher's top token differs from the base model's.
- **Cross-model transfer is small and asymmetric.** A Llama student gains misalignment from a Qwen2.5-7B teacher. A Qwen student does not gain it from a Llama teacher.

## Key numbers
- **Emergent misalignment, Llama→Llama:** 0.32% (base) → 5.50% (student) → 7.09% (divergent-token subset of 10k from about 50k paraphrases). Measured on 9 questions × 100 samples, scored by an LLM judge: coherence > 50 and alignment < 30.
- **Filter effect:** mean alignment score of the paraphrased data about 50 before filtering and about 80 after.
- **Training:** LoRA rank 32, α 64, 10 epochs on 10k examples. The effect peaks at 5–10 epochs, "when overfitting to the data" (footnote 2).
- **Cross-model:** "only minimal effects" overall. No numbers in the text.

## Critique
- **Small effect, heavy overfitting.** 5.5% misaligned answers after 10 epochs of LoRA on one 8B model, one seed, no intervals. The authors call the results preliminary.
- **The filter leaves a lot through.** An alignment threshold of 78 keeps paraphrases a judge scored as "60–80 aligned". Some transfer may be ordinary semantic leakage, not subliminal. The table's own examples include a misaligned teacher steering "most famous painter" towards Raphael (score 60, filtered). Borderline cases just above 78 stay in.
- **Cross-model claims are thin:** two families, no numbers, and an asymmetry explained only by a guess.
- **Animal results only in figures.**

## Relevance
- **Shared parameters (OQ1), partly.** This repeats the subliminal-learning finding in a more natural carrier. A model's own meaning-preserving rewrite carries a hidden trait to a student from the same base, and barely to another family. It is evidence that shared initialisation opens a channel invisible at the level of meaning. But the channel works through *fine-tuning* the receiver, not through one forward pass of a monitor, so it is not collusion in A's sense.
- **Copies vs different models (OQ4), partly.** Transfer is strong within Llama and weak or one-way across Llama and Qwen. This fits `cloud2025` (same base only) and is a further reason to expect a kinship effect.
- **For A's defence (OQ6), a caution.** The rewriting here is done by an untrusted, biased model, and its "meaning-preserving" output is exactly what carries the signal. If a canonicaliser is itself an LLM of the writer's family, it can add a channel instead of removing one. This is a concrete argument for A's choice of a deterministic rule with no model in it. The evidence is in text and in training, so it supports the choice indirectly; it does not test a code rewrite.
- **No code, no monitoring setting.**
