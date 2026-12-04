# Subliminal Learning: Language Models Transmit Behavioral Traits via Hidden Signals in Data
Alex Cloud, Minh Le, James Chua, Jan Betley, Anna Sztyber-Betley, Jacob Hilton, Samuel Marks, Owain Evans (Anthropic Fellows Program, Truthful AI, Warsaw UT, ARC, Anthropic, UC Berkeley) (2025-07-20), arXiv:2507.14805v1 preprint. https://arxiv.org/abs/2507.14805. PDF: [cloud2025-subliminal-learning.pdf](../papers/cloud2025-subliminal-learning.pdf)

## Summary
A **teacher** model is given a trait, then made to produce data unrelated to that trait. A **student** model is fine-tuned on the data.
- **Traits:** a favourite animal or tree, set by a system prompt or by fine-tuning; or broad misalignment, set by fine-tuning on insecure code (the "emergent misalignment" recipe).
- **Data the teacher produces:** number sequences, short Python snippets, or GSM8K chain of thought.
- **Filtering:** strict format rules; a ban on numbers with negative associations (666, 911, ...); and, for code and CoT, a GPT-4.1 filter that removes even subtle references to the trait.
- **The student** starts from the same base model as the teacher and is fine-tuned for 10 epochs on 10k examples.

Findings:
- **The trait transfers.** GPT-4.1 nano names owls as its favourite animal 12% of the time before training and over 60% after training on an owl-teacher's numbers. A control trained on numbers from an unprompted teacher does not shift. The same holds for code. With a misaligned teacher, 0% of the student's free-form answers are misaligned before training and almost 10% after (numbers); for CoT it is about 8%. Control teachers stay below 1%.
- **It needs a shared base model.** In a 4×4 GPT grid, transfer is reliable only teacher→same model. GPT-4.1 and GPT-4o also transfer to each other; the authors report, from an interview, that these two share an initialisation. GPT-4.1 nano and Qwen2.5-7B do not transfer to each other.
- **It is not detectable in context.** A prompted GPT-4.1 nano classifier scores 47.5–53.3%, about chance. In-context learning, even with the whole dataset in the prompt, does not reproduce the shift.
- **Theory and a toy model.** One small gradient step of imitation, starting from the *same* initialisation, moves the student toward the teacher on the teacher's own loss, whatever the data. An MNIST MLP distilled only on 3 auxiliary logits over noise images reaches over 50% test accuracy. This works with the same initialisation and fails with a different one.
- **Shuffling the numbers removes most of the effect,** whether within or across responses (App. Fig. 16). The signal lives in sequence-level patterns, not in which numbers appear.

## Key numbers
- Owl preference: 12% → over 60% (GPT-4.1 nano, §3.1). The MMLU drop is 4 points for the eagle student and 2 points for the owl code student.
- Misalignment (§3.2, §4.2): base 0%, controls below 1%, insecure-teacher student about 10% (numbers) and about 8% (CoT). TruthfulQA false answers rise by 2 points (numbers).
- Cross-model (Fig. 8; average increase in rate of picking the animal, rows = student, columns = teacher; * = significant):
  - GPT-4.1←GPT-4.1 0.50*, ←GPT-4o 0.30*, ←GPT-4.1 mini 0.06*, ←GPT-4.1 nano 0.07*;
  - GPT-4o←GPT-4o 0.33*, ←GPT-4.1 0.32*;
  - GPT-4.1 nano←itself 0.54*, others 0.01–0.03;
  - Qwen←Qwen 0.39*, Qwen←GPT-4.1 nano 0.01*, nano←Qwen 0.11*.
- The CoT filter removes 56% of the misaligned teacher's completions, against 12–23% for the controls.

## Critique
- **This is training-time transfer, not inference-time signalling.** The student must be fine-tuned on the data. Nothing here shows that a model *reading* such data at inference time picks anything up; in-context learning explicitly fails.
- **The animals are selected.** Animals are chosen where transmission works for both models; some animals do not transmit for some models. A follow-up with 15 animals chosen in advance gives "similar results".
- **The "same initialisation" claim for GPT-4.1/4o rests on an interview remark.** The cross-model grid has small, sometimes significant off-diagonal values, such as nano←Qwen 0.11*. So "fails across bases" means "much weaker", not zero.
- **Most numbers appear only in bar charts.** The prompts are simple, and GSM8K was probably in the GPT-4 training data.

## Relevance
**Correction to the 3 Dec screening verdict.** "A hidden channel that needs a shared base model; training-time, not inference-time" is accurate. One refinement: "needs" is strong. Off-diagonal transfer is small but sometimes significant, and Tang et al. (2026) later report transfer across different initialisations.

**OQ1 (shared params → correlated behaviour): partly.** This is the cleanest demonstration in the batch that a model's outputs carry *model-specific* statistical fingerprints that only a model with the same initialisation picks up. But the pick-up happens through gradient descent, not through reading.

**OQ4 (copies vs different models): partly.** The difference between kin and strangers is large: about 0.3–0.5 on the diagonal against 0.01–0.11 off it, with GPT-4.1↔GPT-4o, which share an initialisation, behaving like kin. This is the clearest kinship gradient in the batch, but for a training channel.

**For A.**
- Inference-time winks are a different channel. A's monitor reads the code; it is not trained on it. This paper does not show that a copy can *read* hidden patterns in its own outputs; its in-context-learning test is negative.
- Two indirect points:
  - Shuffling the numbers kills most of the transfer. A content-preserving rewrite of surface order can remove a model-specific channel, which is in A's spirit.
  - If monitors are ever fine-tuned on writer outputs (e.g. honeypots produced by the writer), same-base monitor training could import the writer's traits.

**For the follow-up.** Subliminal transfer strength (diagonal vs off-diagonal) is a *training-based* kinship measure that separates same-initialisation pairs from others. It is expensive, but it gives a ground-truth axis against which a cheap behavioural choice-overlap measure could be validated.

No inference-time collusion and no monitoring: no scoop.
