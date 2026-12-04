# Subliminal Learning Is Steering Vector Distillation
Camila Blank, Agam Bhatia (Stanford), Senthooran Rajamanoharan, Arthur Conmy, Neel Nanda; MATS (v1 2026-05-31; v4 2026-11-07), NeurIPS 2026. arXiv:2606.00995v4. https://arxiv.org/abs/2606.00995. PDF: [blank2026-subliminal-steering-vector.pdf](../papers/blank2026-subliminal-steering-vector.pdf)

## Summary
This paper offers a mechanism for subliminal learning (Cloud et al. 2025). A system-prompted teacher behaves much like the base model with one **steering vector** added to its activations. A student fine-tuned on the teacher's filtered outputs learns a matching vector.

**Setup.** The teachers are Qwen2.5-7B-Instruct and Gemma-3-4B-it with a trait prompt: cat, dog, otter, love, haiku, or pirate. The student gets rank-8 LoRA fine-tuning on 10k filtered number sequences. Llama-3.1-8B and OLMo-3-7B are used in some sections.

Findings:
- **One direction carries the effect at both ends.**
  - The teacher vector is the mean activation shift caused by the trait prompt. Steering the base model with it, without the system prompt, produces data that still transmits the trait. Removing it from the prompted teacher removes nearly all transmission.
  - On the student side, the vector learned by fine-tuning points in a similar direction (cosine rises during training; a clean-data control stays at about 0.1). Adding it to the base model reproduces the trait. Removing it from the student removes over 50% of the trait.
- **Which traits transfer is predictable.** Across 16 animals, the effect of steering at inference time predicts the student's learned rate (ρ = 0.752). Traits that do not steer do not transfer.
- **Why it is model-specific.** A steering vector has semantic effects and model-specific side effects; filtering removes the first and leaves the second. Each model's own direction explains its own number outputs better than another model's direction does. For Qwen and OLMo, OLMo's direction *raises* the loss on Qwen's numbers.
- **It is general.** Students also absorb random and SAE-derived steering vectors. Only vectors that carry meaning produce a visible behaviour change.
- **Training details matter.** The effect appears only with low-rank (LoRA) training and an adaptive optimiser such as Adam. Full fine-tuning and plain SGD fail. The authors trace this to a few LoRA parameters with very large gradients that dominate SGD.
- The results also hold in a code setting and a paraphrasing setting (appendices).

## Key numbers
- Student vector: steering the base model with it raises the trait rate, and removing it from the student removes over 50% of the trait (Fig. 3, 3 seeds).
- Steering strength predicts transfer: ρ = 0.752, p < 0.001 (Fig. 5a). The four animals with 0% steering effect did not transfer.
- **Kinship (App. H–J):**
  - Same model, Qwen 7B → 7B: CAT 67.7% vs base 2.0% (+65.7 points; 6 seeds, CI 49.0–86.4).
  - **Same family, different size** (Qwen2.5 7B teacher → 0.5B, 1.5B, 3B, 14B students): −3.7 to +0.7 points. No transfer.
  - Different family, OLMo ↔ Qwen: at or below base for CAT, DOG and TIGER (e.g. OLMo → Qwen DOG 5.2 vs base 10.1).
  - OLMo-3-7B-Instruct vs -Think, two variants of the same base: the other variant's vector still lowers loss on its outputs (e.g. Think→Instruct 57.3% vs Instruct→Instruct 61.3% on semantic data). This is weaker on numbers, and no student was trained.

## Critique
- **The vector is "largely", not fully, the mechanism.** Removing it leaves part of the effect (over 50% removed, so up to half may remain). The authors say so.
- **Fragile regime.** Only LoRA with Adam works. Qwen runs use 2 epochs, and results get "less salient" at 10 epochs. Gemma shows much weaker subliminal learning. These limits narrow how far the result generalises.
- **Teachers are system-prompted only** in the main text, with a few traits and 3 seeds.
- The cross-model explanation rests on likelihood (NLL) scoring of two models. The behavioural cross-model test is 3 traits × 2 directions.

## Relevance
**Correction to the 3 Dec screening verdict.** "A mechanism for when shared parameters make a channel private (the model-specific part of a steering vector)" is accurate. The full text adds a sharper kinship result. **Same family is not enough:** Qwen2.5 students of other sizes learn nothing from the 7B teacher (−3.7 to +0.7 points). Only the same pretraining run transmits; two post-trained variants of one base share the model-specific part.

**OQ1 (shared params → correlated behaviour): partly.** This explains *why* outputs of a model carry fingerprints that only the same weights can pick up. The fingerprint is a model-specific side effect of a semantic direction. It is still a training-time channel.

**OQ4 (copies vs different models): partly.** The kinship gradient here is a step, not a slope. Same base model gives strong transfer; a sibling of another size, or another lab's model, gives none. That is a sharper boundary than any behavioural similarity measure in this batch shows.

**For A.**
- A's monitor reads code at inference time and is not trained on it, so the channel here does not apply directly.
- The mechanism suggests a general picture: "model-specific side effects of a semantic intention survive filtering". A copy might sense such side effects in its own code, a passive self-recognition wink. A's rewrite changes surface form, which is where such side effects would show up. That is a hypothesis, not something this paper tests at inference time.

**For the follow-up.** If kinship is defined by "same pretraining run", siblings of other sizes should count as strangers. The follow-up's kinship axis should include same-base vs same-family-different-size pairs, to see whether behavioural choice overlap shows the same step.

No inference-time collusion and no monitoring: no scoop.
