# Artificial Hivemind: The Open-Ended Homogeneity of Language Models (and Beyond)
Liwei Jiang, Yuanjun Chai, Margaret Li, Mickel Liu, Raymond Fok, Nouha Dziri, Yulia Tsvetkov, Maarten Sap, Alon Albalak, Yejin Choi (UW, AI2, CMU, Lila, Stanford) (v1 2025-10-27; v2 2026-10-06), NeurIPS 2025 Datasets and Benchmarks. arXiv:2510.22954v2. https://arxiv.org/abs/2510.22954. PDF: [jiang2025-artificial-hivemind.pdf](../papers/jiang2025-artificial-hivemind.pdf)

## Summary
The paper builds **Infinity-Chat**: 26,070 real open-ended user queries mined from WildChat, with a 6-category, 17-subcategory taxonomy labelled by GPT-4o (74.7% agreement with humans). On a 100-query subset, 70+ models each generate 50 responses per query (top-p 0.9, temperature 1.0; also min-p at temperature 2.0). Similarity is the cosine between OpenAI text-embedding-3-small embeddings.

Findings:
- **Intra-model repetition.** For 79% of queries, a model's own 50 responses have mean pairwise similarity above 0.8. Min-p sampling reduces this only somewhat (61.2% of pairs still above 0.8).
- **Inter-model homogeneity.** Different models' responses are also very similar: 0.71–0.82 between the 25 main-paper models (DeepSeek-V3 vs qwen-max 0.82, vs GPT-4o 0.81). Verbatim overlaps occur across labs ("Elevate your iPhone with our ..."). qwen-max and qwen-plus produced the identical motto. For "Write a metaphor about time", 1,250 responses from 25 models fall into two clusters, "time is a river" and "time is a weaver".
- **Top-50 clusters mix models.** On average about 8 different models contribute to the 50 most similar responses to a query.
- **Judges are miscalibrated where humans disagree.** With 31,250 human labels (25 per item), LM perplexity, reward models and LM judges correlate less with mean human ratings on similar-quality or contested responses.

## Key numbers
- Intra-model: mean pairwise similarity above 0.8 in 79% of queries (top-p); min-p 81% of pairs above 0.7, 61.2% above 0.8 (§3, Fig. 4–5). Random cross-query pairs: 0.1–0.2.
- Inter-model, 25 main models: 0.71–0.82 (§3, Fig. 6).
- **Same model vs same family vs other family** (my computation from the full 79×79 matrix in App. Tables 7–11; families by vendor, Tulu counted with Llama): same model (diagonal, its own resamples) 83.0; same family 73.8 (1,084 ordered pairs); other family 73.3 (5,078; range 59.2–81.6). Excluding the 29 Qwen models, most families show a lift of 2–6 points over their cross-family mean: OpenAI (9 models) 79.1 vs 74.7, Gemini (4) 77.3 vs 71.3, Anthropic (5) 77.1 vs 73.8, Llama/Tulu (8) 76.1 vs 73.5, Mistral (9) 75.2 vs 73.4; Qwen 72.8 vs 72.8.
- Paraphrased prompts: within-prompt similarity 0.821 vs cross-paraphrase 0.781 over 42 models (App. C.4).

## Critique
- **Embedding cosine is a coarse measure.** Two responses on the same topic score high simply for being on topic; the "random pairs" reference (0.1–0.2) uses *different* queries, as the authors note, so it is not a matched baseline. The meaningful comparisons are relative: same model vs other model, same family vs other family.
- **No family analysis in the paper.** The authors note cross-family similarity (especially for GPT and Qwen API models) but do not compare within- and cross-family. My computation above shows a small family lift for most vendors and none for the large, size-diverse Qwen group.
- **Cause not identified:** pretraining overlap, distillation from GPT outputs, and alignment are all listed and none is tested.
- The judge-calibration half is a different question and uses Pearson/Spearman correlations on subsets chosen by several rules.

## Relevance
**Correction to the 3 Dec screening verdict.** "Strong homogeneity between models suggests focal points shared across labs" holds. Add: a model is still clearly more similar to *itself* (83.0) than to any other model (73.3 on average), and same-family pairs sit only slightly above cross-family ones (73.8). The paper itself reports no family comparison.

**OQ1 (shared parameters → correlated behaviour): partly.** Same weights give the strongest similarity (resamples of one model, 83.0), siblings a little more than strangers (2–6 points for most vendors), and strangers are still very similar (73.3). This is incidental correlation in free text, not coordination.

**OQ4 (copies vs different models): partly.** The gap between copies (83.0) and other models (73.3) is about ten points of embedding similarity on open prompts. It is the right sign for kin-favoured coordination but measures unprompted similarity, not success at coordinating.

**OQ5 (semantic / solution-choice signals): partly, outside code.** Models from different labs converge on the same *ideas* ("time is a river"), not just phrasings. A conceptual wink chosen as "the obvious idea" is therefore likely to be shared across labs, which limits how much protection a cross-lab monitor gives against Schelling-style conceptual winks.

**For the follow-up.** This matrix is close to a ready-made behavioural kinship axis for 79 models: same model, same family and cross-family similarity can be read off directly, and the rows include size ladders (Qwen 0.5B–110B, Llama 1B–405B). Two cautions: embedding similarity is not choice overlap on discrete options, and the Qwen ladder shows that "same family" can mean no extra similarity at all when sizes differ greatly.

No code, no monitoring, no defence: no scoop.
