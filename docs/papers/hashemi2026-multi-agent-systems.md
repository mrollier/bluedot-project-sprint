# LLM Multi-Agent Systems Are Vulnerable to Herding and Runaway Cascades
Farnoosh Hashemi, Shiyu Ji, Joice Chen, Michael W. Macy (2026-10-22), arXiv preprint (cs.AI, cs.MA). arXiv:2610.30769v1. https://arxiv.org/abs/2610.30769. Source: [hashemi2026-multi-agent-systems.pdf](hashemi2026-multi-agent-systems.pdf)

## Summary
This is a replication of the Salganik–Dodds–Watts "Music Lab" experiment using LLM agents. The stimuli are 48 new songs generated with Suno, given as title plus lyrics only (131–172 words each, no audio). Each persona-conditioned agent picks 4 of the 48 titles, reads the lyrics, and gives a yes/no recommendation for each. In the influence conditions, every "yes" adds one to that song's visible count before the next agent acts, so the social signal is produced by the population itself.

For each of 13 models there are 17 worlds: one independent world (1,440 agents), eight weak-influence worlds (counts shown, random order; 720 agents each) and eight strong-influence worlds (counts shown, titles sorted by count; 720 agents each). That gives 12,960 agents per model and 168,480 in total. There are five reasoning models (GPT-5, GPT-5 nano, Gemini 3 Flash, DeepSeek-R1, Claude Sonnet 4.6) and eight non-reasoning models (GPT-4o, GPT-4o mini, Gemma 3 4B/12B/27B, DeepSeek-V3.1, Claude Haiku 4.5, Qwen3-Next 80B). Outcomes are KL divergence from the independent world's market shares, unpredictability U across the eight replicate worlds, and self-correction (change in Spearman ρ with intrinsic appeal between the first and second halves of each world).

Results:
- **Divergence.** Every model diverges from independent judgment under both influence levels (p < 0.001). Mean KL is about 9x the human benchmark under weak influence and 4x under strong influence. Non-reasoning models diverge 2.4x (weak) and 3.2x (strong) as far as reasoning models. GPT-5 is close to the human level, while Gemma 3 4B is more than 8x. Strong influence raises divergence in 12 of 13 models.
- **Unpredictability.** U is near zero in independent worlds and rises under influence. Non-reasoning models are about twice as unpredictable as reasoning models. Early movers (the first 30 agents) predict later popularity better than intrinsic appeal does in 12/13 models (weak) and 13/13 (strong).
- **Capability.** Divergence falls with the Artificial Analysis Intelligence Index (Spearman ρ = −0.851 strong, ρ = −0.551 weak with p = 0.051). Relative unpredictability shows the same pattern (ρ = −0.733 and −0.719).
- **Self-correction.** Human Music Lab worlds self-corrected in 15 of 16 cases (ρ rose from 0.633 to 0.773 weak and 0.575 to 0.660 strong). LLM changes vary in sign and average near zero under strong influence.
- **Robustness.** Lowering temperature from 1.0 to 0.7 does not reduce the effect. Raising the selection budget from 4 to 12 reduces it but keeps the pattern. DeepSeek-R1 reasoning traces mention popularity in every log.

## Critique
- **The human comparison is loose.** The authors say so: the stimuli (lyrics vs audio), the response (recommend vs download), the fixed budget of 4, and list vs grid layout all differ. "9x humans" is a qualitative benchmark, not an estimate.
- **No ground truth.** "Intrinsic appeal" is defined as each model's own independent-world shares. Divergence is therefore departure from the model's own baseline, not error. Nothing here shows a cascade toward a *wrong* answer.
- **Sample size is in models, not agents.** The capability correlations rest on 13 points that cluster by reasoning class, so ρ partly restates the reasoning/non-reasoning split. The weak-influence divergence correlation is not significant (p = 0.051).
- **A position confound is possible under strong influence.** The authors check position bias only in the independent condition and find it small for most models. Gemma 3 4B and GPT-4o mini, among the strongest herders, show some.
- **Self-correction is tested over one horizon.** With 720 agents per world, the first/second-half split is a short window. The authors note that correction might appear in longer runs.
- **Homogeneous populations.** Each world uses one model, agents act once, and there are no messages, incentives or accuracy stakes.

## Relevance
**D.** This is the cleanest large-scale demonstration that LLM populations herd on an endogenous count signal and that cascades do not reliably self-correct. It takes the headline "LLM herding and runaway cascades", so D cannot claim that herding exists as its contribution. It does not scoop D's specific question, for four reasons:
- the signal is a popularity count on a subjective task with no correct answer, not peer approvals on code with planted bugs;
- there is no network (every agent sees the global count);
- no dose-response curve is fitted to single agents;
- nothing is predicted on held-out graphs.

Two findings are directly useful:
- **Capability.** The strong negative link between capability and herding predicts that D's effect will be smaller for frontier verifiers. This fits D's modest 5–15 pp expectation, and D should include at least one reasoning model to test it.
- **Selection bottleneck.** The finding that popularity affects *which* items get examined, not only how they are judged, suggests a second channel D does not model (verifiers choosing what to inspect).

D should cite this paper as evidence that herding exists and frame its own work as the measured dose-response, the topology, and the safety-relevant verification setting.

## Relevance (BlueDot sprint)
Copied from the ILIAD Project 2 notes on 22 Nov 2026; "D" above is the ancestor of candidate **B**. Cite it as evidence that herding exists. B adds what it lacks: a correct answer, a network, and a fitted update rule.
