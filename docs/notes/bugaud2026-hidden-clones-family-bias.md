# Hidden Clones: Exposing and Fixing Family Bias in Vision-Language Model Ensembles
Zacharie Bugaud (Astera Institute) (2026-03-17), arXiv:2603.17111v1 preprint. https://arxiv.org/abs/2603.17111. PDF: [bugaud2026-hidden-clones-family-bias.pdf](../papers/bugaud2026-hidden-clones-family-bias.pdf)

## Summary
An ensembling paper. Seventeen open vision-language models from 8 families answer short visual questions on VQAv2 (20,001), TextVQA (5,000) and GQA (12,578). Five of the 17 are Qwen2.5-VL variants: a 7B fine-tuned on VQAv2, two 7B LoRA variants, 32B and 72B zero-shot. Two "Molmo2" members are the same model with and without prompt engineering. The rest: Qwen3-VL 8B and 32B, InternVL2 and 3, Phi-4-multimodal, LLaVA-OneVision and LLaVA-NeXT, Pixtral-12B, Idefics3-8B and SmolVLM-2B.

Findings on structure:
- **Same-family models make the same mistakes more often.** Per-question correctness correlates at r = 0.67 ± 0.12 within families and 0.53 ± 0.07 across them (p < 0.001).
- **Seventeen voters behave like about three.** One component holds 58% of the variance of the error-correlation matrix.
- **Family is visible from the errors alone.** Spectral clustering of error correlations recovers families without labels (ARI 0.42, NMI 0.82 at k = 8).
- **A "Misleading" tier.** On 1.5–6.5% of questions the best model is right but a same-family majority is wrong, and calibrated voting gets 0%.

The paper then proposes family-aware voting:
- **HFV:** vote within each family first, then across families. It recovers 18–26 points on the Misleading tier but hurts TextVQA, where the large Qwen family is also the best.
- **QualRCCV:** down-weight each model by family size and up-weight by family quality, with no training. Small but significant gains on all three benchmarks.
- **LCS:** a learned re-ranker of candidate answers. Largest gains, and 87.83% on VQAv2 test-standard.

## Key numbers
- Within- vs cross-family error correlation (VQAv2): r = 0.67 ± 0.12 vs 0.53 ± 0.07 over 136 pairs; the gap is 0.13–0.15 on all three benchmarks (§4.3, Table 8).
- Effective number of independent voters: 2.86 on VQAv2 (2.5–3.6 across benchmarks); first component 58.0%, top five 75.2% (§4.3).
- Misleading tier share and recovery by HFV: VQAv2 2.5% (0 → 26.0%), TextVQA 1.5% (0 → 18.3%), GQA 6.5% (0 → 23.7%) (Table 5).
- Main results vs calibrated voting (Table 4): QualRCCV +0.17 / +0.21 / +0.31 points (p = 0.003, 0.034, 0.003); LCS +0.68 / +0.61 / +2.45; HFV-sharp +0.49 on VQAv2 but −0.60 on TextVQA.
- A balanced ensemble, one model per family (8 models), is within 0.07 points of all 17 on VQAv2 and equal on GQA, but 0.74 below on TextVQA (Table 6).

## Critique
- **"Family" mixes very different kinds of kinship.** The Qwen2.5 group contains fine-tunes and LoRAs of one 7B checkpoint as well as 32B and 72B models; the Molmo2 pair is one model with two prompts. Within-family correlation is therefore partly *same-weights* correlation. The paper does not split these.
- **Correctness correlation includes difficulty.** Both the within (0.67) and cross (0.53) numbers are high because all models find the same questions hard. There is no chance correction of the kind Goel et al. (2025) build into CAPA, so the 0.14 gap is the informative part, not the levels.
- **One dominant family** (5/17 Qwen2.5), as the author notes; the effects may shrink in balanced pools.
- **Gains are small** (a fraction of a point) except on the Misleading tier and GQA; LCS hyperparameters were picked on development data.
- Short-answer VQA only; no open-ended or code outputs; no adversary.

## Relevance
**OQ1 (shared parameters → correlated behaviour): partly.** Across 17 models, shared lineage raises error correlation by about 0.14 over cross-family pairs, and the most closely related members (fine-tunes of one checkpoint) are among the most alike. This is correlated *error*, not coordination, and in vision QA, not code.

**OQ2 (is monitor decorrelation easy to verify?): partly.** Two transferable points.
- **Decorrelation can be measured from behaviour.** Family structure is recoverable from per-item agreement alone (ARI 0.42 at the true number of families, better at finer splits). A control team could check monitor diversity the same way, on a labelled set, instead of trusting vendor labels.
- **Nominal diversity overstates real diversity.** Seventeen models from 8 families give the power of about three independent voters. Clymer's assumption that decorrelation is easy to verify would need this kind of effective-voter count, and it would likely come out low.

**For the follow-up.** The follow-up's kinship axis (choice overlap) should include a chance or difficulty correction, as this paper lacks, and should keep "same weights, different prompt" and "same family, different size" as separate points on the axis; here they are lumped together, and that is where most of the within-family correlation may sit.

**For A.** Background only: A's monitor is a copy, so A sits at the extreme end of this correlation. It supports A's premise that copies share blind spots, not just winks.

No code, no collusion, no adversary: no scoop.
