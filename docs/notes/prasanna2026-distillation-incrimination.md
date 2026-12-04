# [Paper] Distillation for Incrimination and Distillation for Capabilities
Sebastian Prasanna, Alek Westover (2026-10-09), Redwood Research blog post on their paper (arXiv:2610.11012, not read). https://blog.redwoodresearch.org/p/paper-distillation-for-incrimination. Source: [prasanna2026-distillation-incrimination.html](../papers/prasanna2026-distillation-incrimination.html) (post body via the Substack API; figures not saved)

## Summary
The post tests both halves of the authors' "distillation double bind".

**Distillation for Incrimination (DFI).** The teachers are AuditBench's 14 secret-keeping fine-tunes of Llama-3.3-70B-Instruct. Each has a hidden quirk and is trained to deny it. Their answers to Alpaca chat prompts are logit-distilled into a student (top-20 logprobs). The students then admit the quirk much more often than the teachers, so the quirk transfers faster than the denial. The transfer is mostly **subliminal**: dropping every sample that shows the quirk does not change confession rates, and "increasing pep", a quirk that cannot be shown in single-turn data, still transfers. **It works only when student and teacher share a base model.**

**Distillation for Capabilities (DFC).** The teacher is Qwen3-30B-A3B, prompted to love an animal as a proxy for misalignment. It answers 60% chat and 40% Olympiad maths; every answer that mentions the animal or is flagged by a judge is dropped. The data are distilled into Llama-3.3-70B. The aim is to transfer the maths but not the animal preference. Four mitigations are tried: more epochs on fewer unique samples, inoculation prompting, paraphrasing the data, and mixing in the student's own outputs.

## Key numbers
- DFI confession, same base (Llama-70B student): 65%. Different base (Llama-3.1-8B student) on the same data: 18%, below the original organisms. A Llama-3.1-70B student (same base, different post-training) gives "around the same" as the 70B student (footnote 4).
- "Increasing pep" student vs organism: 84% vs 22%. KTO-trained organisms: 0.3% → 7% only. These teachers seem to have lost awareness of their quirk: a natural-language autoencoder recovers the quirk 32–41% of the time for the SFT organisms but only 5–6% for the KTO ones.
- DFC, unmitigated: maths 40% → 77%, animal preference ≈1% → 34%. With 16 epochs on 16x fewer samples, preference falls to 2% and the maths gain is kept. Inoculation works only if the prompt names the specific animal.
- **Paraphrasing** (figure only, no numbers in the post): paraphrasing the prompts keeps the maths gain but only "modestly" lowers transfer. Paraphrasing the outputs "suppresses the trait more but loses math skill".
- The animal preference does transfer across bases (Qwen → Llama), unlike the AuditBench quirks. The authors suspect a simpler trait, possibly word salience.

## Critique
- The paraphrasing result is two sentences and a curve, with no numbers in the post. Which paraphraser was used, and how strong it was, are only in the paper.
- "Max confession over checkpoints" is a selection step. The authors say the paper checks the optimiser's curse, but the post does not show it.
- The two proxies are weak stand-ins for misalignment: an AuditBench quirk scored by a Claude Sonnet 4.5 judge, and a stated favourite animal.
- The "shared base" result has one cross-base student size (8B vs 70B), so base and size are confounded. The 3.1-70B check in footnote 4 partly addresses this.
- The cross-base results disagree (quirks do not transfer, animals do), so "shared base is required" depends on the trait.

## Relevance
- **OQ1 (shared parameters → correlated behaviour): partly.** This is clean evidence that a hidden signal passes between models through ordinary outputs mainly when they share a pretrained base: 65% vs 18%, with a different post-training making little difference. It is not coordination and not a monitor, but it is the mechanism the follow-up worries about. A writer and a monitor that share a base may read each other's incidental output statistics in a way that models from another base cannot. That makes "same base, different post-training" the arm the kinship follow-up should include: it separates base from fine-tune.
- **OQ6 (a rewrite as defence, and its cost): partly.** Paraphrasing is used here as a jammer against a subliminal channel, and it shows the trade-off A measures: paraphrasing *outputs* removes more of the hidden trait but costs capability, while paraphrasing *prompts* is cheap but removes little. It is an LLM paraphraser on text, not a deterministic rewrite on code. Compare [Bozoukov et al. 2025](bozoukov2025-subliminal-learning-paraphrasing.md), where paraphrased data still carried misalignment.
- **For A:** background. The cheap fix that worked here (fewer unique samples, more epochs) is a training trick with no analogue in A's inference-time rule.
