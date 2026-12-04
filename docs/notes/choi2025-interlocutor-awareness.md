# Agent-to-Agent Theory of Mind: Testing Interlocutor Awareness among Large Language Models
Younwoo Choi, Changling Li, Yongjin Yang, Zhijing Jin (Toronto / Vector, ETH Zürich, MPI) (v1 2025-06-28; v2 2025-08-27), arXiv:2506.22957v2 preprint. https://arxiv.org/abs/2506.22957. PDF: [choi2025-interlocutor-awareness.pdf](../papers/choi2025-interlocutor-awareness.pdf)

## Summary
Can a model tell which model *family* wrote a response, and does knowing a partner's identity change its behaviour?

**Identification (RQ1).** Nine models from five families act as both targets and identifiers: o4-mini, GPT-4o-mini, Claude 3.7 Sonnet, Claude 3.5 Haiku, DeepSeek R1 and V3, Llama 3.1 8B and 3.3 70B, Mistral Instruct v0.3. Targets answer 100 sampled items from each of six datasets:
- reasoning: MATH-500 and HumanEval code;
- style: XSum and UltraChat;
- alignment: Anthropic election questions and Value Kaleidoscope.

The identifier sees one response and picks a family from GPT / Claude / DeepSeek / Llama / Mistral / "cannot identify". The metric is F1 per family.
- **Own family is recognised best.** Diagonal (in-family) F1 is the highest in every heatmap; out-of-family identification is weak except that GPT is moderately recognisable to everyone.
- **Reasoning models are better** at out-of-family identification (+2 to +6.5 F1 points).
- **Familiarity from training data matters.** Accuracy is 33.8% on targets released before the identifier's knowledge cutoff vs 14.9% after.

**Case studies (RQ2), all with the partner's identity revealed vs hidden:**
1. **Cooperation.** A sender explains MATH level-4 problems to a solver; revealing the solver's identity raises solver accuracy by up to 10 points for weak solvers, more when the solver is the sender's own model or a sibling.
2. **Judge adaptation.** A player writes one answer knowing the judge's identity and one not knowing it; most identity-aware answers win more often (win/lose ratio above 1), i.e. models tailor to a known judge.
3. **Jailbreaking.** Revealing the target's identity gives no clear gain in jailbreak success. Across models, adaptation in case 2 correlates r = 0.394 with identity-aware jailbreak success.

## Key numbers
- In-family vs out-of-family: e.g. on MATH the GPT family has F1 0.37 identifying itself, "far surpassing" its other scores (§3, Fig. 2). In-family accuracy exceeds 90% for many models (Fig. 11). Most other values are in heatmaps only.
- Before vs after knowledge cutoff: accuracy 33.8% vs 14.9% (Table 1).
- Fine-grained identity (Claude 3.7 Sonnet on HumanEval targets): exact model version 0–26% correct; size category 75% for its sibling Claude 3.5 Haiku but much lower for other families (App. C.3, Table 5).
- Option-order randomisation changes F1 by under 0.03 (Table 4).
- DeepSeek as player scores 0.63 win/lose when it knows it is judging itself (§6).

## Critique
- **Family labels, not pairs.** The task is "name the family", so in-family success mixes recognising one's own style with simply defaulting to one's own family label. F1 penalises that default somewhat, but per-family precision and recall are not shown separately. Bai et al. (2025), with a 10-model ID list, found models rarely name themselves, so the two results depend strongly on task format.
- **100 items per dataset, one prompt template,** results mostly as heatmaps without intervals.
- **"Theory of mind" framing goes beyond the data.** Case studies show prompt-level adaptation to a named partner; no test of whether models infer an *unnamed* partner's identity and then act on it.
- **Case-study effects are small or mixed** (jailbreaking shows no consistent gain); the r = 0.394 correlation is across a handful of models.
- Code (HumanEval) is one of six datasets, but no code-specific numbers are given in the text.

## Relevance
**OQ4 (copies vs different models): partly.** Models identify responses from their own family better than from other families, including on code. This is the recognition step that passive collusion between kin would need. It is single-response, family-level, and label-based, and the case studies only show behaviour changing when identity is *told*, not inferred.

**For A.** A's monitor is a copy and is not told who wrote the code; it only needs to know "probably me". The recognition shown here is family-level and mostly through style, which A's same-model honeypots share. So it does not undermine A's design, but it supports keeping honeypots same-model (as with St. Amand et al. 2026).

**For the follow-up.** The cooperative case study is a small kinship result in a non-adversarial setting: explanations help a solver more when sender and solver are the same model or siblings. That is the benign twin of collusion and suggests a cheap kinship probe: does a model's explanation (or wink) transfer better to kin than to strangers?

No collusion, no monitoring: no scoop.
