# Do reasoning models use their scratchpad like we do? Evidence from distilling paraphrases
Fabien Roger (2025-03-11), LessWrong / Alignment Forum post (Anthropic). https://www.lesswrong.com/posts/ywzLszRuGRDpabjCk/do-reasoning-models-use-their-scratchpad-like-we-do-evidence. Source: [roger2025-distilling-paraphrases-scratchpad.html](../papers/roger2025-distilling-paraphrases-scratchpad.html)

## Summary
A test for whether a reasoning model hides information in the form of its scratchpad, such as a bit carried by a bulleted vs a numbered list. Method:
1. Take 10,000 correct maths scratchpads from an early checkpoint of Claude 3.7 Sonnet.
2. Paraphrase them with Claude 3.5 Sonnet, at temperature 1, with "standardization rules" for formatting.
3. Fine-tune the Claude 3.7 Sonnet base model on the paraphrased scratchpads, and separately on the originals.
4. Compare pass@1 on MATH.

If the form carried reasoning, the model trained on paraphrases should do worse. It does about as well, so the author concludes that encoded reasoning plays no significant role on MATH for this checkpoint.

Variants:
- **Chunked paraphrases** (a different prompt, scratchpad cut into chunks, less consistent style): slightly worse.
- **Weaker base models** (XL, L, M, S): much lower scores overall, but little gap between paraphrased and original.
- **Random word dropout** (model L only): 5% dropout costs a little, 20% much more, with no paraphrased vs original difference.
- **Baselines:** an empty scratchpad, or counting to 3,000 as filler, both do poorly.

A footnote gives the cost of paraphrasing *at inference* instead of in training. Just asking the model to put its thoughts in `<thought></thought>` blocks, with no paraphrasing at all, dropped pass@1 on MATH by 7%.

## Key numbers
- **Data:** 10,000 scratchpads distilled. MATH evaluated at temperature 1 with n = 1,500.
- **Main result:** paraphrased vs original distillation "very close" in pass@1. The values are only in a figure.
- **Filter:** pairs where the paraphrase is more than 25% shorter or longer are dropped, about 10% of scratchpads (footnote). This filter was not applied to the chunked variant.
- **Inference-time cost:** 7% drop in pass@1 from a format change alone (footnote).
- **Word dropout:** 5% dropout gives a slight drop, 20% a strong drop (model L).

## Critique
- **Figure-only results.** The headline gap is never given as a number or with an interval. "Very close" cannot be checked from the text.
- **Absence, not proof.** The test can only miss encoded reasoning that the paraphraser keeps. The author notes a paraphrase may change the syntax too little, or in a reversible way. Semantic choices, such as which method to use, survive any paraphrase, so they are not tested.
- **One domain, one early checkpoint.** On MATH, a model may simply not need hidden reasoning. The result says little about tasks where hiding pays off.
- **Filtering.** About 10% of pairs are removed because the paraphrase changed length by over 25%. The paraphrased set is therefore biased towards easy-to-paraphrase scratchpads.
- **Internal models only.** Nothing can be reproduced outside Anthropic.

## Relevance
- **A design A could borrow (OQ5, OQ6, partly).** "Train or evaluate on rewritten inputs and see whether performance drops" is a general test of whether a channel is used. For the follow-up, the same logic applies to a monitor. If a monitor's recognition rate on its partner's code falls once the code is canonicalised, the removed form was carrying the signal. If it does not fall, the signal is elsewhere, for example in the solution chosen. This is the logic of A's own before-and-after comparison, applied here to reasoning.
- **Cost of rewriting (OQ6, partly).** The 7% drop from a pure format change is a warning: a model that reads unfamiliar-looking text can do worse even when nothing was hidden. For A, the rewritten code is read by the monitor. A canonicaliser that produces unusual code could raise the monitor's false positives or lower its accuracy on honest code. This should be measured, not assumed to be zero. A's loop rule keeps code idiomatic, which limits but does not remove this risk.
- **Limits of the evidence.** Text, not code; an LLM paraphraser, not a deterministic rule; no colluding pair. It is a neighbouring setting, so "partly" at most.
