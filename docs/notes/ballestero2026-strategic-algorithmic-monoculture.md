# Strategic Algorithmic Monoculture: Experimental Evidence from Coordination Games
Gonzalo Ballestero, Hadi Hosseini, Samarth Khanna, Ran I. Shorrer (Pennsylvania State University) (v2, 2026-04-13), arXiv:2604.09502 preprint. https://arxiv.org/abs/2604.09502. Source: [ballestero2026-strategic-algorithmic-monoculture.pdf](../papers/ballestero2026-strategic-algorithmic-monoculture.pdf)

## Summary
This is a preregistered Mehta et al. (1994)-style experiment. Subjects name a member of an open category, such as a city, a letter or a positive number, across 12 topics. There are three arms. In "picking" they just answer validly, in "coordination" they are rewarded for matching another subject, and in "divergence" they are rewarded for differing. The metric is the agreement rate, meaning the probability that two independent draws match.

The subjects were 301 Prolific humans (US) and 16 LLMs, with 50 samples per model, topic and arm (28,800 responses, November 2025). Models were run at default temperature with no shared context, and answers were normalised with Gemini-2.5-Flash and GPT-5.

Main results, with LLMs playing an independent copy of themselves:
- **Agreement by arm (humans vs LLMs).** Picking: 14% vs 58%. Coordination: 31% vs 72%. Divergence: 4% vs 27%.
- **Across different LLMs** the rates are 37%, 53% and 9%.
- **Per model (Table 1).** Gemma3-27B agrees with itself 92–93% in every arm, so it cannot diverge at all. Claude-4-Sonnet goes 0.89 / 0.79 / 0.26, and Claude-3.5-Haiku 0.71 / 0.66 / 0.28. Both agree *less* when coordination is rewarded than when they just pick. o4-mini reaches 0.14 in divergence.
- **The divergence failure is not a capability limit.** When models are asked to list about 100 valid answers and pick one at random, agreement with themselves is 12%, and against their own divergence-arm answers it is 4%. Lower temperature raises agreement in all arms. Higher temperature lowers it, but not significantly.
- **Telling the model it faces "an identical copy of itself"** changes self-agreement by +0.017 (SE 0.014) in coordination and −0.020 (SE 0.024) in divergence. Neither change is significant. Reasoning traces shift toward "Schelling salience" in coordination and toward randomisation in divergence, but behaviour hardly moves. Non-reasoning models gain significantly in divergence from the copy information (Fig. A.2).
- Persona prompts move LLMs closer to humans but do not close the divergence gap.

## Critique
- **Thin incentives.** LLM "incentives" are only instructions, while humans received a $1 bonus. The comparison is between instructions and money, not between equal stakes.
- **Copy information is a weak manipulation.** It is a single prompt sentence, and the null result is an average that hides model heterogeneity. The authors note that non-reasoning models do respond.
- **Pipeline choices that could shift numbers.** About 2% of responses were excluded, and GPT-5 does the answer normalisation. Human answers were normalised separately, so standardisation choices could move agreement rates. The text does not analyse this.
- **LLM-judge analysis.** The claim that 68% of reasoning shifts to strategic categories rests on a single Gemini-2.5-Flash judge with no reported validation.
- **Hypotheses not tested.** The paper does not test whether coordination with copies reflects shared weights (primary monoculture) or reasoning about the copy. It only shows that these correlate across model pairs (Fig. 5).

## Relevance
**B (twin PD and copies).** This is a ready-made measure of B's step-1 quantity, how often independent copies agree.
- **Baseline correlation between copies is high.** About 58% self-agreement with no incentive, rising to 72% under coordination. Evidential-style reasons to cooperate with a copy are therefore not merely hypothetical for current models.
- **Holding correlation fixed.** Changing ρ in B could change how correlated the copies are, not just the stance taken toward them. B should measure self-agreement (picking and coordination arms) before and after training. Otherwise a rise in cooperation cannot be split between "copies are more alike" and "the model now treats the copy as correlated". The 12-topic, 3-arm design is cheap to rerun on open models.
- **Telling a model it faces a copy barely changes behaviour.** That is a warning for B's transfer tasks that rely on a framing such as "this is your copy".
- **Schelling coordination with copies is already measured here.** B's "Schelling coordination with copies" transfer task can reuse this protocol directly.

The paper involves no training, so no scoop.
