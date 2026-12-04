# Inferred Generative-Process Diversity Predicts Correlated Failure Across Language Models
Ross Tieman, Evan Markou (2026-09-03), arXiv preprint. arXiv:2609.03422v1. https://arxiv.org/abs/2609.03422. PDF: [tieman2026-generative-process-diversity.pdf](../papers/tieman2026-generative-process-diversity.pdf)

## Summary
The paper proposes a black-box distance between two models, computed from how their raw text compresses together, and tests whether it predicts which model pairs fail together on separate benchmarks.

**The measure (§3.1–3.2, App. B).**
- *Response corpus.* Each of 38 deployed models (29 via OpenRouter, the rest via OpenAI, Anthropic and Google APIs) answers each of 100 open-ended "Infinity-Chat" prompts 50 times, at temperature 1.0 and top-p 0.9. That is 190,000 generations (App. A.1).
- *Distance.* For each prompt and model pair, the **Normalised Compression Distance** (NCD) between paired responses is computed with the PPMd compressor. NCD is low when one text compresses well given the other.
- *Residual.* Raw NCD also reflects which bytes a model uses, so every response is byte-shuffled 20 times as a control. Within each prompt, raw NCD is regressed on the shuffled-control NCD across all 703 pairs, and the residual is kept. That residual, averaged over prompts, is the "inferred generative-process diversity". It is signed and relative to the population.
- *Comparator.* Semantic distance is 1 − cosine similarity of MiniLM sentence embeddings (§3.3).

**The outcome (§3.4, App. C).** Each model answers ten closed-form benchmarks five times: TruthfulQA, MMLU-Pro, WorldSense, BBEH-mini, GSM8K, AIME, MuSR, GPQA-Diamond, Humanity's Last Exam and AGIEval. **CWA** (correlated wrong-answer agreement) counts the epoch pairings where both models give the *same* wrong answer, out of all pairings where at least one is wrong. Its chance baseline is built per question from the other 36 models, so it accounts for how strongly each item's distractors attract everyone. The result is reported in κ form.

**Analysis (§3.5).** The paper takes the partial Spearman correlation between the distance and κ, holding semantic distance, pair capability level and capability gap fixed, with 95% intervals from 2,000 bootstraps that resample *models*, not pairs.

Findings:
- **Compression diversity predicts less shared failure.** The partial Spearman correlation is −0.216 [−0.309, −0.122] holding capability and semantic distance fixed, and −0.148 [−0.245, −0.050] holding capability only. It is negative on all ten benchmarks, with the interval excluding zero on four. The largest values are Humanity's Last Exam (−0.452) and GPQA-Diamond (−0.340) (§4.2).
- **Embedding similarity predicts nothing on its own.** With capability fixed, semantic distance gives −0.019 [−0.108, +0.070]. Mean κ is 0.141 in the lowest semantic-distance fifth and 0.139 in the highest (§4.3).
- **Endpoints differ by about half.** Mean κ falls from 0.167 in the least-diverse fifth of pairs to 0.086 in the most-diverse fifth, a 48% drop. Even the least-diverse pairs stay above chance (§4.3).
- **The shuffle control flips the sign.** Raw NCD is associated with *more* shared failure (+0.101), and the byte-frequency part with more still (+0.150). Only the order-specific residual is protective (App. B.5, Fig. 8).

## Key numbers
- Distance ranges over 703 pairs: semantic [0.159, 0.388], raw NCD [0.484, 0.859]. Raw NCD vs semantic ρ = 0.662; residual vs semantic ρ = 0.789 (§4.1).
- Cross-controlled estimates: compression −0.216 [−0.309, −0.122]; semantic +0.160 [+0.074, +0.246]. Paired difference −0.375 [−0.545, −0.206] (§4.2, App. D.3).
- The estimate depends on how capability is controlled (App. D.1): −0.026 with raw-linear capability, −0.110 quadratic, −0.143 on ranks. Controlling only the capability gap gives −0.037.
- 58.6% of the distance's rank variance and 61–85% of the outcome's rank variance sit at the model level, not the pair level (App. D.2). In 300 null simulations the model bootstrap gave 3.0% false positives at the nominal 5% (App. D.2).
- Compressor robustness on a subsample of 16 models × 15 prompts (App. B.1, Table 1): pair ordering vs PPMd has ρ = 0.958 for gzip, 0.918 for LZMA and 0.884 for CTW. The failure analysis was not rerun under other compressors.
- Chance-corrected CWA and CAPA (Goel et al. 2025) rank pairs similarly, ρ 0.87–0.98 on eight multiple-choice benchmarks (App. C.2, Fig. 13).
- Not every pair could be scored on every benchmark: 703 pairs on seven benchmarks, 701 on WorldSense, 699 on GPQA-Diamond and 562 on AIME (App. A.3).

## Critique
- **Fragile to processing choices.** The sign reverses between raw NCD (+0.101) and the residual (−0.148). The size moves fivefold with the capability specification (−0.026 linear vs −0.143 rank). The rank specification is justified after the fact as the one "the empirical relationship supports" (App. D.1). With this many forks, the headline needs a pre-registered replication.
- **Suppressor pattern.** The residual and semantic distance correlate at 0.789. Semantic distance alone predicts nothing, but turns positive (+0.160) once the residual is held fixed, and the residual's own estimate grows from −0.148 to −0.216. This is the classic signature of two collinear predictors cancelling. It is hard to say what "compression diversity beyond semantics" is, and the authors themselves say only about 37% of semantic rank variance is left after the control.
- **No comparison with family or lab labels.** The paper never asks whether its distance predicts shared failure better than "same lab" or "same base model". It also never reports where same-family pairs sit in the distance. A cheaper rival is left untested.
- **Population-relative.** The residual comes from a regression over all 703 pairs for each prompt. A new pair's value depends on which other models are in the pool, so it is not a fixed number for a pair.
- **Modest effect, observational.** A partial rank correlation of −0.2 explains about 5% of rank variance. Only 4 of 10 benchmarks are individually clear of zero. Whether picking distant models actually improves an ensemble is left to future work (§5).
- **Outcome mixes two things.** As the authors note (§5), CWA combines how often both fail with whether they pick the same wrong answer.
- **Strengths.** The resampling unit is right (models, not pairs, with a calibrated null). Predictor and outcome texts are disjoint. The per-item leave-pair-out baseline is careful.

## Relevance
**Measure.** A permutation-residualised compression distance between raw responses from two models to the same open-ended prompts. The paper also tests embedding (semantic) distance as a rival.

**Cost.** Fully black-box: only sampled text is needed, with no log-probabilities or weights, and compression is cheap. Generation is not cheap. The paper used 50 samples × 100 prompts per model (5,000 generations, with a 32,768-token output budget). The value for a new pair also needs a reference population of models to residualise against.

**What it predicts, and how strongly.** It predicts correlated wrong answers on ten unrelated benchmarks: partial Spearman −0.216 over 38 models (703 pairs), with a 48% drop in excess shared errors from the least to the most diverse fifth of pairs. Capability level and gap are controlled, on ranks, and the result is sensitive to that choice. It does not test judge favour, monitoring or coordination.

**For the follow-up's x-axis.**
- **Do not adopt the compression distance as the primary kinship number.** Its sign depends on a preprocessing step, its size on the capability specification, and its value on the model pool. It has never been compared with family labels. A collusion curve plotted against it would be hard to interpret.
- **Drop embedding similarity as a candidate.** This is the clearest direct evidence on that option in the reading so far. On 38 models, embedding distance between open-ended answers did not predict shared failure at all once capability was fixed (−0.019; flat across fifths, 0.141 → 0.139).
- **Adopt the outcome-side method for free-choice agreement.** The per-item, leave-pair-out chance baseline is what the follow-up needs. On a free-choice prompt, a focal answer (a popular number, or a `while` loop) attracts every model. Kinship should be agreement *above* what the rest of the pool gives on that item, so that a pair is not scored as kin just for both liking the popular answer. Sampling several epochs per model and crossing them, as CWA does, also keeps each model's own randomness.
- **Adopt the statistics.** With a pool of writer–checker pairs, intervals must come from resampling models (node bootstrap or delete-one-model jackknife), and capability level and gap should enter as rank controls.
- **Optional covariate.** If the follow-up already samples many free-choice answers per model, the compression residual can be computed from the same text at almost no extra cost. It can then be reported as a secondary x-axis, to see whether it adds anything over direct free-choice agreement.

No collusion, intent, code or monitoring, so no scoop.
