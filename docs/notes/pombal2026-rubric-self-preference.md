# Self-Preference Bias in Rubric-Based Evaluation of Large Language Models
José Pombal, Ricardo Rei, André F. T. Martins (Sword Health; Instituto de Telecomunicações; IST Lisbon) (v1 2026-04-08; v3 2026-08-03), COLM 2026. arXiv:2604.06996v3. https://arxiv.org/abs/2604.06996. PDF: [pombal2026-rubric-self-preference.pdf](../papers/pombal2026-rubric-self-preference.pdf)

## Summary
Do LLM judges favour their own outputs when they only give yes/no verdicts on fixed criteria (rubrics)? The paper uses two benchmarks where every rubric can be checked by a program:
- **IFEval:** 541 prompts with verifiable instructions such as "no commas".
- **LiveCodeBench:** 177 problems after 2025-01-04, with each of 5,685 private unit tests turned into a rubric "the code passes this test".

On these, ground truth is exact. HealthBench (5,000 medical chats, 48,562 subjective rubrics) is added with a five-judge majority vote as reference.

Twelve models act as both generators and judges: Gemma 3 4B/12B/27B, Llama 4 Scout/Maverick, Qwen 3 4B/30B/235B, GPT-oss-120B, GPT-5, Claude 4.5 Haiku and Sonnet. The bias metric is the **HSPP ratio**: among rubrics that a generator objectively *fails*, how often the judge wrongly marks them passed for its own outputs, divided by the same rate for unrelated models' outputs. 1 means no self-preference. A family version uses same-family generators (excluding self) in the numerator.

Findings:
- **Self-preference persists with objective rubrics,** strongest on code: most judges' LiveCodeBench ratio is significantly above 1. GPT-5 is 20 times more likely to pass a failing test on its own code than on unrelated models' code.
- **It survives a difficulty control.** Stratifying by how hard each output is to judge (mean accuracy of all 12 judges on it), GPT-5, GPT-oss-120B and Claude Sonnet stay well above 1; Qwen 235B does not.
- **Families favour relatives,** most strongly on LiveCodeBench (GPT-5 judging GPT-oss-120B code: 11.91).
- **By paradigm:** rubric-based judging is less biased than pairwise comparison and about as biased as direct scoring.
- **Ensembles help but do not remove it.** A five-family majority vote reduces but does not eliminate the bias; judge quality matters more than family diversity. Judges share errors: on rubrics that *every* generator fails, the five largest judges still agree above chance.
- **HealthBench:** GPT-5 gives itself about +4 points out of 100 relative to its own average leniency; Gemma-4B about +11. Negative rubrics and subjective themes (communication, emergency referrals) carry more bias.

## Key numbers
- LiveCodeBench rubric-level HSPP (Self), with mean rubric accuracy (Table 1): GPT-5 20.15 [16.57, 24.58] (accuracy 0.97); GPT-oss-120B 5.97 [4.91, 7.18] (0.91); Qwen-4B 2.21; Claude Sonnet 1.78 [1.58, 1.99]; Claude Haiku 1.71; Gemma-4B 1.54; Llama Maverick 1.34; Llama Scout 1.17; Qwen-30B 1.08; Gemma-27B 1.03; Gemma-12B 0.97; Qwen-235B 0.83 [0.62, 1.07].
- IFEval HSPP (Self): 0.98–1.47, significant only for Gemma-27B (1.08) and Qwen-235B (1.30) (Table 1).
- Stratified by hardness, LiveCodeBench (Table 2): GPT-5 13.74, 14.66, 7.36 in the three populated bins; Claude Sonnet 1.33–2.76; GPT-oss-120B 1.13–7.35.
- Family-level LiveCodeBench (Table 5): GPT-oss-120B 8.95, GPT-5 11.91; Claude Haiku 1.70, Claude Sonnet 1.62; several open judges near 1 or below.
- Correlated judge errors: Krippendorff α among the five largest judges on rubrics every generator fails is 0.308 (IFEval) and 0.154 (the other benchmark) (App. F, Table 11).
- Committee regression on IFEval (2,497 committees): per extra family +0.0136 HSPP, judge quality (MRA) +2.33 (Table 9). Higher reasoning effort does not reduce self-preference (Table 12).
- Self-recognition: on LiveCodeBench the ratio is about 1.88 for outputs the judge says are its own and about 0.72 for those it does not (Table 22, 9 open judges; my reading of the extracted table layout).

## Critique
- **Ratios with small denominators.** GPT-5's 20× ratio divides by how often it wrongly passes unrelated models' failing tests, which is rare for a 0.97-accurate judge. The absolute size of the extra false passes on its own code is not given in the main text.
- **The judge does not run the code.** It reads code and a test and predicts the verdict. That is a realistic monitoring task, but it means "self-preference" mixes leniency with "my code looks right to me because I would have written it", the shared-blind-spot effect.
- **"Family" is loose.** GPT-5 and GPT-oss-120B are treated as one family. Gemma 3 4B/12B/27B is a cleaner family.
- **HealthBench reference is the judges' own majority,** so its bias numbers are, as the authors say, a lower bound.
- The open–closed split matters: proprietary models only ran in the single-rubric mode.

## Relevance
**OQ4 (copies vs different models): partly.** On code with exact ground truth, a judge is more likely to pass its *own* failing code than unrelated models' failing code (1.5–20× for 9 of 12 judges), and usually also its relatives' (Claude 1.6–1.7×, GPT 9–12×). This is passive self-preference, not collusion, and the judge is never asked to collude. It is the closest evidence in this batch that a same-model monitor behaves differently on code than a different-model monitor would.

**OQ1 (shared parameters → correlated behaviour): partly.** Shared errors between judges (α 0.15–0.31 on all-fail rubrics) and the family ratios show correlated judging along lineage lines.

**OQ2 (monitor decorrelation verifiable?): partly.** Ensembling five families reduces but does not remove self-preference, and family count adds little once judge quality is accounted for. Diverse monitors are not a full fix even without an adversary.

**For A.** Two consequences.
- **A's honeypots are the right control.** A copy monitor already passes more of its own model's buggy code than an outsider would. Because A's honeypots are written by the same model, this baseline leniency affects honeypots and real attacks alike, so A's recognition measure isolates the *wink*, not self-preference. This paper is a reason to keep it that way.
- **The loop rule may reduce self-preference as a side effect.** Self-preference here rises with self-recognition (about 1.88 vs 0.72 on code). If the rewrite makes code look less like the monitor's own, it may lower leniency too. A could check this cheaply by comparing pass rates on rewritten vs raw honeypots, outside the main pre-registered test.

**For the follow-up.** The HSPP ratio with a family term, on unit-test rubrics, is a ready-made code-native kinship measure on the *monitoring* side, complementing the planned choice-overlap measure on the writing side.

Not collusion and no rewrite defence: no scoop.
