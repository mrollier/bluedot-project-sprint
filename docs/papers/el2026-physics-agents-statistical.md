# Physics of Agents: Statistical Mechanics Predicts Collective Behavior of AI Agents
Batu El, Jinhee Paeng, Fatih Dinc, Shiye Su, Mete Erdogan, Aneesh Pappu, Haotian Ye, Wanjia Zhao, Surya Ganguli, James Zou (2026-08-17; v2 2026-09-09), arXiv preprint (cs.AI). arXiv:2608.16578v2. https://arxiv.org/abs/2608.16578. Code: github.com/batu-el/physics-of-agents. Source: [el2026-physics-agents-statistical.pdf](el2026-physics-agents-statistical.pdf)

## Summary
Communities of N = 32 persona-conditioned agents answer one binary question over T = 8 synchronous rounds on a signed, symmetric graph J ∈ {−1, 0, +1}. Friendly and unfriendly messages go to separate inboxes, and agents see only the latest round's messages. Each agent's vote is sampled K = 5 times per round, and it posts a one-reason message. The tasks are of two kinds:
- **Objective:** MATH problems recast as binary choice, where each agent's "expertise" is the worked solution of a *different* MATH problem.
- **Subjective:** political statements, with personas taken from TWIN-2K-500.

The main analysis covers 9,600 communities: 4 models (GPT-4o-mini, Gemma-3n-E4B, Qwen3.5-9B, Llama-3.1-8B), 40 objective and 20 subjective questions, random graphs and lattices, and 4 episodes each. With extra runs, the total is over 10,000.

Empirical findings:
- Individual trajectories are mostly "frozen" or "oscillating".
- Conviction rises over the rounds, and communities move from indifference toward consensus or polarisation.
- On MATH, group majorities switch from incorrect to correct more often than the reverse.
- On political statements, three of four models drift right.

The model is Ising/Glauber-style. P(s_i = +1) = σ(β⁺Σ J⁺s_j + β⁻Σ J⁻s_j + β⁰Σ|J|s_j + g_i), where the intrinsic field g_i is a linear function of persona and question embeddings. It is fitted by cross-entropy on one-step transitions from training questions. Baselines are persistence, interaction-free and mean-field. The metric is balanced accuracy over {flip, stay} × {+1, −1}, so persistence scores 50 by construction.

Results:
- **Prediction.** The three-coupling rule is best in every column: 75–86 one-step and 61–77 in rollouts from s(0), on held-out questions. In-distribution and held-out random graphs differ by at most 2.4 points. With a single β, some cells fall to about 50.
- **Unseen graph families.** On held-out low-rank, square-lattice and triangular-lattice graphs (GPT-4o-mini), it is best in 15 of 16 columns: 85.0–97.8 one-step and 59.7–89.3 in rollouts.
- **Mixed communities.** A 64-agent community (32 GPT-5.6-sol + 32 DeepSeek-V4-Flash) reaches 81.9 / 80.0 one-step and 70.4 / 67.4 in rollouts.
- **Group archetypes.** Stochastic rollouts reproduce group-archetype shares within about 3 points (objective) and 5 points (subjective) mean absolute deviation, with a largest gap of about 10. They overstate how often individuals oscillate.
- **Interpretation.** The fitted communities sit below the critical "social temperature". Concordant couplings (β⁺ + β⁰ = 0.99–3.03) outweigh discordant ones (≤ 0.73). A five-coupling fit shows that neighbours holding the correct answer pull harder.

## Critique
- **Balanced accuracy flatters rare flips.** Most transitions are "stay", and the metric weights flip classes equally. Rollouts of 61–77 mean group trajectories are only partly predicted. The authors note that repeated episodes of the *same* configuration often disagree on group archetype, so the evaluation is at the level of distributions. "Predicts individual trajectories" is stronger than the evidence.
- **The predictive load is shared with g_i.** For Gemma, the interaction-free baseline already reaches 59–61. Generalisation to new graphs is to new *wirings*. The update rule and personas are unchanged.
- **The task is simple.** One binary question, Markov memory of one round, and message content is discarded. The authors list these limits.
- **Odd objective setup.** Each agent is given the solution to a different problem as its "expertise", and the truth-seeking result may reflect models simply solving MATH rather than social dynamics.
- **The coefficients are not individually identifiable** (Table 3 note). Only their combinations are, so physical readings of β⁺ vs β⁻ should be held loosely.

## Relevance
**D.** This is the closest precedent for D's central claim that a compact fitted update rule predicts collective outcomes on held-out graphs. Here a logistic rule linear in the signed neighbour sum (in effect a smooth, simple-contagion-like kernel) generalises to unseen graph families and to a mixed frontier-model community. D must cite it and should treat it as the baseline to beat.

D's remaining novelty:
- its curve is fitted on *isolated single verifiers* with controlled k, rather than on transitions from the swarm itself;
- it uses verification with planted bugs and a leniency correction, rather than MATH or opinions;
- its outcome is cascade size, not per-agent balanced accuracy;
- it varies clustering at fixed degree.

Two concrete takeaways:
- **Evaluation.** Report cascade size against a mean-field (topology-free) baseline and against a "persistence/no-peer" baseline, as here, so that "within 20%" is judged against something.
- **Truth-seeking asymmetry.** Correct neighbours pull harder. In D's language, that predicts rejections of buggy code should spread more easily than false approvals, which fits the 5–15 pp modest-effect expectation and Hu & Qu's direction asymmetry (2608.04415).

## Relevance (BlueDot sprint)
Copied from the ILIAD Project 2 notes on 22 Nov 2026; "D" above is Iliad proposal D, the ancestor of candidate **B** here. This is B's base work. The code is public (github.com/batu-el/physics-of-agents, Apache-2.0, checked 22 Nov 2026), with the released episodes, CPU-only analysis notebooks, a `--mock` mode, and support for custom question files. B swaps the MATH and political questions for a ground-truth safety task (backdoored vs clean code) and asks whether the fitted rule predicts when a reviewer network converges on the wrong verdict.
