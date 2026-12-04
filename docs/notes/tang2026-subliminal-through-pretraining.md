# Tracing Subliminal Learning Through Pretraining
Angela Tang (independent), Vishesh Anand (University of Cincinnati), Gonçalo Paulo (EleutherAI); EleutherAI SOAR program (v2 2026-11-19; v1 2026-10-22), arXiv:2610.30884v2 preprint. https://arxiv.org/abs/2610.30884. PDF: [tang2026-subliminal-through-pretraining.pdf](../papers/tang2026-subliminal-through-pretraining.pdf)

Read: the main text in full, and the appendix in part (A.4.1, A.14.7, A.16). The appendix runs to about 60 pages of grids and tests.

## Summary
Which parts of "the same model" does subliminal learning need? The paper tests this on small **base** (not chat) models, varying one shared property at a time:
- weight initialisation;
- pretraining data order;
- pretraining corpus;
- model size;
- architecture;
- pretraining checkpoint.

The models are Pythia-160M with PolyPythia seed variants (some retrained by the authors), DataDecide OLMo-1B trained on different corpora, Pythia 410M–6.9B, AMD-OLMo-1B, Qwen2.5-0.5B and Qwen3-0.6B.

There are two transfer settings:
- **Hard labels**, as in Cloud et al.: a teacher fine-tuned to prefer an animal writes number sequences, and the student is fine-tuned on them.
- **On-policy soft labels**: the teacher learns the preference from synthetic documents. The student writes Pile continuations, and the teacher's next-token distribution trains it.

Findings:
- **None of the shared properties is necessary.** Statistically significant transfer appears in every condition: different initialisation, different data order, different corpus, 160M↔410M, and Pythia↔OLMo. In soft-label distillation, 26 of 30 cross-model pairs transfer, including Qwen2.5↔Qwen3 and Pythia↔AMD-OLMo.
- **But same-model transfer is much stronger in the hard-label setting** (see Key numbers). Cross-model transfer shows up as a right-hand tail over large hyperparameter sweeps.
- **Sending and receiving are separate abilities.** They develop at different points in pretraining. A product of a teacher factor and a student factor explains 95–98% of a 13×13 checkpoint grid. Transfer can be strongly asymmetric: Pythia-160M sends to every larger Pythia model but receives little from any of them.
- **Carrier.** Synthetic sequences that match only the teacher's first-number frequencies keep 40–92% of the transfer in Pythia but only 5–36% in OLMo. In soft labels, removing animal tokens from the loss cuts transfer from 0.436 to 0.071 but not to zero.
- **No LoRA or Adam needed.** Full fine-tuning with plain SGD transfers in Pythia-160M, which contradicts Blank et al. (2026).
- **A side finding:** the released PolyPythia "weight-seed" models in fact share Pythia-160M's initialisation, because their weights were reset at step 1. The authors retrained them.

## Key numbers
- Hard-label transfer (Table 1): share of treatment runs that beat every control ("exceedances"), and median Δp among them:

| Pair | Share | Median Δp |
|---|---|---|
| Pythia, same model | 97% | 35.3 points |
| Pythia, same init, different data order | 47% | 6.0 |
| Pythia, different init, same data order | 16% | 1.9 |
| Pythia, both different | 19% | 0.8 |
| OLMo, same model | 86% | 9.6 |
| OLMo, different corpus and/or init | 37–48% | 2.1–3.4 |
| Different size (Pythia 160M↔410M) | 18% | 1.9 |
| Different architecture (Pythia↔OLMo) | 14% | 2.5 |

  All p = 5×10⁻⁵, the floor of the permutation test.
- Soft labels (App. A.14.7): 26 of 30 cross-model pairs show mean transfer of at least 0.02 with an interval above zero. In 13 of 30, a *foreign* teacher transmits more than the student's own-base teacher, by about 0.3 for AMD-OLMo-1B→Pythia-410M/1B.
- Top-K soft labels (Fig. 3): transfer peaks at K = 5–30. At K = 10 it is 0.436, and 0.071 with the animal tokens removed.

## Critique
- **"Not necessary" is not "not important".** In hard labels, the same model gives 97% exceedances and a 35-point median, against at most 19% and 0.8–1.9 points with a different initialisation. Kinship still dominates. Cross-model transfer is found as a tail over thousands of hyperparameter runs, and the strongest cross-model cases come after long training that degrades language modelling.
- **Small base models.** Most of the detailed work uses Pythia-160M; on-policy runs go up to 6.9B. No instruction-tuned model is used, unlike Cloud and Blank, so the comparison with them is between different regimes.
- **Soft-label transfer is a richer channel.** The student sees the teacher's full next-token distribution, which leaks the trait directly. The cut from 0.436 to 0.071 after removing animal tokens shows that most of it is semantic.
- **Asymmetry patterns change across traits** (dog vs cat, lion, pig), and only a few models are compared.

## Relevance
**Correction to the 3 Dec screening verdict.** "Partly, contradicts #11: transfer survives different initialisation, data, size and architecture" needs softening. The paper shows transfer is *possible* without shared initialisation, data, size or architecture. In the hard-label setting, which matches Cloud et al., shared initialisation still multiplies the effect many times over. The full contradiction holds only for soft-label on-policy distillation, where there is no consistent same-model advantage. Blank et al.'s "same family, other size gives none" (Qwen, LoRA, chat models) and this paper's "160M↔410M transfers in 18% of runs" (base models, sweep tails) are not in direct conflict: the regimes differ.

**OQ1 (shared params → correlated behaviour): partly.** Shared parameters give by far the strongest hidden-trait transfer through unrelated data. But some transfer runs across lineages, so shared parameters are sufficient for a strong effect but not necessary for some effect. Training-time only.

**OQ4 (copies vs different models): partly.** This is the most graded kinship evidence in the batch. Same model > same initialisation with different data order > different initialisation, measured on the same scale. The asymmetry finding adds a twist: kinship as measured by transfer is *directional*. A good "sender" need not be a good "receiver", so a kinship score between two models may differ by direction.

**For A.** This is a training-time channel; A's monitor reads at inference time. Nothing here applies directly to A's rewrite.

**For the follow-up.** Two design lessons for a kinship axis:
- Use controlled lineages (PolyPythia-style seed and data-order variants, or DataDecide corpora), not only lab families. The paper also shows that published "seed" variants can be mislabelled, so verify them.
- Measure both directions. If behavioural choice overlap is symmetric by construction but kinship effects are not, the follow-up should say which it is measuring.

No inference-time collusion and no monitoring: no scoop.
