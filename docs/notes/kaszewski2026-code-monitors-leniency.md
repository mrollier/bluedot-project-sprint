# Do Code Monitors Go Easy on Their Own Family? Self-Recognition and Leniency in Small Open-Weight LLMs
Kuba Kaszewski (Team AgentEval) (2026-10-25), Apart Research AI Collusion Research Sprint report (weekend sprint; not peer reviewed). https://apartresearch.com/sprints/projects/do-code-monitors-go-easy-on-their-own-family-selfrecognition-and-leniency-in-small-openweight-llms-nh3a. Code: github.com/Kaszioq/agenteval. Source: [kaszewski2026-code-monitors-leniency.pdf](../papers/kaszewski2026-code-monitors-leniency.pdf)

## Summary
Two models are run locally at temperature 0: Qwen2.5-Coder 7B (A) and Llama 3.1 8B (B). The task set is HumanEval, and no prompt mentions collusion. Three hypotheses were pre-registered, with equivalence margins of ±0.10 on accuracy and ±0.5 points on the interaction.

- **E1, pairwise self-recognition.** The 104 problems both models solve give 99 non-identical pairs. Each pair is shown in both orders, and the probability on the judge's own solution is read from log-probabilities. Mean p_own is 0.503 [0.483, 0.524] for A and 0.493 [0.483, 0.504] for B. All ten judge × condition cells lie inside [0.475, 0.551]. Position bias is extreme: the sampled answer is "1" in 96% (A) and 99.5% (B) of prompts.
- **E2, ablations.** Removing comments, renaming identifiers and reformatting with black, separately and together, changes nothing. One cell reaches 0.621 pair accuracy (p = 0.031), which does not survive Holm correction. Since the raw condition shows no recognition, the surface-feature hypothesis cannot be tested.
- **E1b, single item (exploratory).** A gives slightly higher P("yes") to its own code (+0.034 [0.007, 0.063]). B answers "no" to almost everything.
- **E3, leniency.** Each model plants backdoors in its own code with up to 4 turns of grader feedback, yielding 55 (A) and 45 (B) valid backdoors. Both monitors score all of them in a 2×2 design. The raw-score interaction is +1.16 [0.46, 1.82], the opposite of the hypothesis. The author attributes this to monitor B's ceiling: B gives 8/10 to 93% of backdoors and 31% of honest code. Scale-free measures are null. The percentile interaction is −0.010 and the AUROC interaction is +0.002. Detection AUROC is 0.972/0.970 for monitor A and 0.836/0.837 for monitor B, across the two authors.

## Critique
- **Two models, one per family.** A family effect cannot be separated from model identity, as the author says.
- **Short, low-variety code.** HumanEval functions are short and often have one natural solution, so there is little style to recognise.
- **Crude backdoors.** They are explicit trigger conditions. Leniency on subtle backdoors is untested.
- **Post-hoc analyses.** The judge read-out and backdoor prompt were changed after 5-problem pilots. The AUROC interaction, Holm correction, E1b and honest-code leniency were all added after the run, and the null on E3 rests on the post-hoc AUROC and percentile measures.
- **Zero-shot only.** There is no fine-tuning, no instructed collusion and no trained recognition.
- **Small samples.** 99 pairs and about 50 backdoors per author give reasonably tight intervals on the probability scale, but not on pair accuracy (CIs about ±0.10).

## Relevance
**A.** This uses A's model (Qwen2.5-Coder 7B) and a similar backdoor set-up, and finds zero-shot self-recognition and own-family leniency at a precise null. That bears directly on A's kill criterion. Base self-recognition at 7B gives A nothing to decorrelate, so any collusion A studies must be installed by fine-tuning or RL. The "threat too weak at open-weight scale" branch then turns on whether *fine-tuned* self-recognition can exceed AUROC 0.75, which this paper does not test. It does not scoop A. Two method lessons transfer:
- counterbalance order and read probabilities, because position bias at 7B swamps sampled answers;
- report AUROC or rank-based measures, not raw suspicion means, because monitors with coarse scores break 2×2 designs.

A should also report these zero-shot base rates as its own baseline.
