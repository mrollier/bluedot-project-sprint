# Latent Coherence: Do Frontier Language Models' Probability Judgments Obey the Law of Total Probability?
Peter Potash (2026), arXiv preprint (cs.CL). arXiv:2610.31833 (read v1, 22 Oct 2026). https://arxiv.org/abs/2610.31833. Code (MIT) and data (CC BY-SA 4.0): https://github.com/ppotash/latent-coherence

## Summary
The paper asks whether a model's direct probability for an event X agrees with what the same model implies when the question is split through a latent variable Z: P(X) against Σ P(z) P(X | z). Each of the 1 + 2K numbers is asked for in a separate single-turn call, as a stated probability, so no answer can see another. The gap is the residual r = logit P̂(X) − logit D, where D is the model's own decomposition. Probabilities are clipped to [0.01, 0.99].

Four item families. Three are synthetic (source track records, a fault-diagnosis log, a count table for a causal query). The fourth is built from HoVer multi-hop fact-checking claims: Gemini split each claim into sub-claims and replaced real names with invented ones, the item supplies reports on the sub-claims from sources of stated reliability, and the claim is true exactly when all sub-claims are. Every item has an exact ground-truth probability. Items come in a "full" version with every number stated and a "qualitative" version with words only ("usually").

The methodological point is a noise floor. A subset of items is asked in three wordings, and the residual's variance is split into rewording noise and a persistent part that survives rewording.

Seven models, 1,590 shared prompts each. Two are coherent to about 0.1 log-odds; three show persistent incoherence of 0.27 to 0.35. Large residuals mark inaccurate answers.

I read the abstract, Sections 1 to 3, the main results (Table 2 and the paragraphs on noise, on item-specific incoherence and on where incoherence appears), and Section 6 on limitations, from the arXiv PDF converted to text, on 25 Nov 2026. I did not read the appendices, the reasoning-length analysis or the confidence-filtering results. I confirmed that the repository exists and lists `data/hover_items.jsonl` and `data/synth_items.jsonl`; I did not open the data files.

## Key numbers
- **Scale of the unit (Section 3.1).** "Near 50%, a residual of 0.1 is about 2.5 percentage points."
- **Table 2, in log-odds (mean |residual| / persistent / rewording noise).** GPT-6.1 Sol 0.08 / 0.08 / 0.16. Claude Opus 5.5 0.12 / 0.00 / 0.34. DeepSeek V4-Pro 0.15 / 0.27 / 0.30. Grok 4.7 0.21 / 0.21 / 0.51. Gemini 3.8 Flash 0.26 / 0.28 / 0.50. GLM 5.3 0.26 / 0.11 / 0.53. Claude Haiku 5.5 0.37 / 0.35 / 0.64.
- **Error against the truth (Table 2).** Mean |logit P̂(X) − logit P(X)| from 0.34 (GPT) to 0.73 (Gemini).
- **Noise model (Section 3.3).** Each repeated residual is r_ik = μ_i + e_ik over three wordings ("What is the probability that…", "How likely is it that…", "Estimate the probability that…"); the noise estimates rest on "83 latent-identity instances from 57 items".
- **Calculations are easy (Section 5).** On full-specification synthetic items "every model's mean residual there is at most 0.055".
- **Conjunctions of sub-claims are hard.** "Qualitative HoVer items, where the target is a conjunction of sub-claims linked through a bridge entity, reach 0.64 for Gemini and 0.80 for Haiku, against 0.075 and 0.110 for the same two models on qualitative diagnostic items."
- **Direction differs by model.** Haiku's and DeepSeek's direct answers sit above their decompositions (+0.14 and +0.08), Gemini's below (−0.11): "a positive lean is consistent with overestimating conjunctions relative to their parts; Gemini's opposite sign shows that this is not a universal property of language models."
- **Residual predicts error.** Within every model, Spearman 0.40–0.62 between |r| and error against the truth.
- **Data released (Section 3.2).** "1,500 synthetic items … and 1,698 HoVer items built from 849 claims", drawn from 1,500 HoVer training claims with 2, 3 and 4 hops.
- **Sampling (Section 6).** "Temperature is not controllable for most reasoning models, and each prompt was asked once (three times on noise-floor items)."

## Critique
- The noise figure is for the *residual*, which combines 1 + 2K separate answers, and it is noise across wordings, not across repeated calls with the same wording. The noise of one stated probability is not reported. It is smaller than the residual's noise if the calls err independently, but by how much is not in the paper.
- Three wordings on 83 instances is a thin base, as the author says; the persistent-residual intervals are wide (Opus: 0.00 with interval up to 0.14).
- Single author, preprint, one conditioning phrase for P(X | z), vendor "effort" settings that differ between models.
- The HoVer items are real claims only in origin. A model split them and invented the names, and the probabilities of the sub-claims are sampled from the author's parameters. The decomposition is one level deep and every step is a conjunction.
- Nothing is perturbed. The paper compares two routes to the same number; it does not ask how the answer moves when one input moves.

## Relevance
Candidate **D**, extension E1 ([ideas/D_debate-graphs/extensions.md](../../ideas/D_debate-graphs/extensions.md)). Three uses.

It is the closest measurement I found to E1's judge: a model is told how reliable each sub-claim's evidence is and states a probability for the top claim. It shows that the task splits in two, as [nafar2024-reasoning-uncertain-text](nafar2024-reasoning-uncertain-text.md) also warned: with numbers stated, frontier models simply calculate (residual at most 0.055); with verbal strengths and a conjunction, they do not. E1 with numeric credences on a conjunctive tree would mostly measure arithmetic.

It gives the only noise figure I found on the right scale for planning: rewording noise of 0.16 to 0.64 log-odds per residual, model-dependent by a factor of four. E1 should copy the design, not the number: ask each perturbed and unperturbed prompt in several wordings, and estimate the noise floor on the model actually used before fixing the perturbation size.

It is a possible item source for the conjunctive case (849 claims, CC BY-SA 4.0, exact ground truth), with the caveats above: depth one, model-made decompositions.
