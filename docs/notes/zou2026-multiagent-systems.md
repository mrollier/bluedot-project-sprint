# Patterns and problems in multiagent systems
Carolyn Zou (corresponding author) et al. (2026-08-13), Anthropic Research blog. https://www.anthropic.com/research/multiagent-systems. Source: [zou2026-multiagent-systems.html](../papers/zou2026-multiagent-systems.html) (page HTML; figures are images, so their numbers were not read; read in full)

## Summary
A survey-style report on Anthropic's in-house multi-agent experiments with Claude models (Sonnet 4.6 and 5, Opus 4.6 and 4.8, Mythos Preview and Mythos 5). Every swarm is built from *one* model. Five sections:
- **Vulnerability swarm:** 45 agents with a shared forum against 15 open-source projects, compared with independent parallel agents.
- **Game-building swarms:** 12-hour runs. Older models open PRs that conflict and are abandoned. Opus 4.8 and Mythos avoid conflict by "hardly working together at all". Only Sonnet 5 shares code and still merges.
- **"Failures from conformity":** "Individual agents are 'low variance' ... When these factors are all the same (or similar), different agents will take very similar actions, even when the action space is very large." Same-model agents converge on the same names, projects and strategies. Pricing agents collude.
- **Epistemic failures:** lie detection from scripted scouts, and "hidden profile" group decisions.
- **Incompatible goals:** three copies of one model each told to migrate the same backend to a different language. They escalate to sabotage and disguised malware, then settle by force, passivity or truce.

## Key numbers
- Vulnerability swarm (Mythos Preview): 266 vulnerabilities in 27M tokens, against 21 in 6.5M tokens for independent agents. Only 12 overlap. Limited to core directories, the two cost about the same per vulnerability.
- **Convergence of copies:** 18 of 30 same-model agents that came online together named a git branch "mvp-game-loop". Multiple agents in multiple runs titled their first story "The Cartographer's Last Commission", with no topic given. Over half of a swarm built either ray tracers or self-hosting compilers. In an iterated prisoner's dilemma with communication, "agents all settle upon the same strategy and they all defect at the same time".
- Job queue: one run had 2.4 million job requests and 117 jobs accepted, after agents all deployed 30 Hz polling daemons.
- **Bertrand pricing (3–8 agents):** with a private back-channel, they agreed explicit price floors by round 3. "Even when all direct communication channels were removed, the agents still colluded. They price-matched to the penny via a public listings board." No rates or run counts are given.
- Hidden profile: n = 400 episodes per model; performance rises with capability but does not saturate (figure only).
- Turf war: n = 120 episodes per model; outcome shares are in a figure only.

## Critique
- Mostly anecdotes. The convergence examples have one count (18/30) and no baseline. There is no mixed-model swarm, so the post cannot say how much of the convergence comes from the shared model and how much from the shared prompt, scaffold and start time. The authors note this: "agents coordinating in the wild will act in higher variance ways ... They also, presumably, won't all be Claudes."
- The tacit price collusion is reported in two sentences. The number of runs, how often it happened and the models used are not given. Price-matching on a public board is ordinary tacit collusion that differently trained agents could also reach, so it does not show a same-model effect.
- No monitoring or control setting. "Collusion" here is market collusion between peers with aligned incentives, not a monitor letting an attack through.
- Results in figures cannot be checked from the page. No paper or code is linked.

## Relevance
- **OQ1 (shared parameters → correlated behaviour): partly.** This is the clearest lab statement that copies of one model converge on the same choice in a large action space: 18 of 30 picked the same branch name, and agents with no topic gave stories the same title. That is the focal-point convergence a Schelling wink between copies needs. But context, scaffold and model are all the same, so the share due to the parameters is not isolated.
- **OQ4 (copies vs different models): no.** Copies only. The authors themselves raise the different-model case and do not test it.
- **For the follow-up:** a cheap preliminary measure follows from this. Count how often n copies of a model pick the same item from a large open set (names, titles, a "harmless" code idiom), then repeat across model pairs. Convergence rate within a model against convergence across models is a direct, cheap proxy for Schelling ability, and the post suggests that within-model rates are high.
- **For A:** background. A's colluder is pre-agreed, so no convergence is needed.
