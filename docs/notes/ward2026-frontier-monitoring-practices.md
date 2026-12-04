# An overview of frontier AI company monitoring practices in mid 2026
Francis Rhys Ward (2026-10-07), LessWrong post. https://www.lesswrong.com/posts/E4Jpmo3igPnGnXtL4. Source: [ward2026-frontier-monitoring-practices.html](../papers/ward2026-frontier-monitoring-practices.html) (post body via the LessWrong GraphQL API)

## Summary
A reference compilation of public evidence (risk reports, blog posts, the METR May 2026 report) on how OpenAI, Anthropic and GDM monitor internally deployed agents. GDM evidence is thin and mostly comes from its control *roadmap*, a plan rather than a description of practice. The main claims, each backed by quotes:
- **Mostly asynchronous, offline monitoring.** OpenAI reviews interactions within 30 minutes and pages staff for severe alerts. Anthropic reports an offline pipeline. GDM has an internal prototype.
- **Live action classifiers exist but are not built for scheming.** OpenAI's Auto-review approves about 99% of agent actions and "should not be understood as a mechanism for protecting against model scheming". Anthropic's auto-mode classifiers were not evaluated against its risk pathways.
- **Monitors see full transcripts,** including CoT and tool calls.
- **Human review is thin.** Anthropic's AI control researchers review about 50 flagged transcripts a week, usually within a week. OpenAI escalated about 1,000 moderate-severity conversations out of "tens of millions" of trajectories over five months.
- **Strong versus weak monitors.** Anthropic "uses weaker monitors". Ward reads Anthropic's August 2026 report (claim 3, p. 56) as choosing weaker models to avoid collusion and get stronger alignment guarantees. Mythos 5 and an internal "Model 2" were monitored by a Claude Opus 4.6 completion-only monitor and a Claude Opus 4.8 prompt+completion monitor (p. 76). OpenAI "uses the best models as monitors" (GPT-5.4 Thinking at maximum effort, March 2026), and also "monitor[s] every trajectory multiple times with different monitors including older models". GDM is said to use weaker, trusted monitors, but the models are undisclosed.
- **Coverage.** OpenAI covers over 99.9% of internal coding agents, and training-time monitoring went from 20% to 100% of tool-use samples for Sol-class models. Anthropic covers most internal use but not RL or most evaluations, which go through a separate monitor.
- **White-box monitoring.** Anthropic used probes and NLAs during post-training. OpenAI runs activation classifiers on every sampled token in RL and evaluations, and on all Astra inference with tools, with monitoring overhead around 20% of the monitored inference compute. GDM uses probes only in user-facing misuse mitigation.

Ward says explicitly that he did not look into monitor performance, red-teaming, collusion-propensity evaluations, or whether monitors are fine-tuned or prompted.

## Critique
- **Self-reports only.** Everything comes from company statements, and there is no standard for what gets reported.
- **"To avoid collusion" is Ward's reading** of Anthropic's argument. The quoted evidence shows which monitor models were used, not the stated motive.
- **Strongest versus weakest is too clean for OpenAI,** which also runs older-model monitors on every trajectory.
- **GDM's monitor models** are unknown, and its "weaker monitors" claim rests on roadmap language.

## Relevance
**A.** This is citation [6] in A, and it supports half of A's framing as written. OpenAI does monitor with its strongest model. That is the same-model untrusted-monitoring case where self-recognition collusion bites, so a cheap same-family decorrelation layer is directly relevant to it. But A's line "weaker or cross-family monitors, as Anthropic uses" is inaccurate. Anthropic uses *weaker Claude* models (Opus 4.6 and 4.8 monitoring Mythos 5), i.e. same-family, not cross-family monitors. The fix is to drop "or cross-family" from the attribution. Also worth noting for A: OpenAI already runs several monitors including older models on every trajectory, which is an existing form of monitor-side diversity that A could point to. Activation classifiers on every token at OpenAI, and probes or NLAs at Anthropic, mean the white-box alternative A mentions is already deployed.

**B.** This is indirect. Labs monitor agents with models of the same family, and at OpenAI with the same strongest model. So how a model treats copies of itself is a deployment-relevant property, which supports B's "cover for your copy" transfer task as the safety-relevant target. Ward did not look at collusion-propensity evaluations, so the post offers no evidence on whether such propensity is measured.

**D.** Real pipelines are multi-stage: a completion-only plus a prompt+completion monitor, second-stage filtering, hierarchical summarisation, then about 50 human reviews a week at Anthropic; several monitors per trajectory at OpenAI. Each stage acts on the previous one's output, which is the structure in which D's herding could happen. The post does not say whether later stages or humans see earlier monitors' scores or rationales, which is exactly D's variable. The 99% approval rate of OpenAI's Auto-review is a useful real-world anchor for the base rate of approval in D's simulations.

**Verification (Project 2):** Confirmed with a correction. The post states OpenAI "uses the best models as monitors" (GPT-5.4 Thinking at max effort) and that "Anthropic uses weaker monitors ... to avoid collusion" (Opus 4.6/4.8 monitoring Mythos 5). The weaker monitors are same-family Claude models, not cross-family. "To avoid collusion" is Ward's gloss on Anthropic's report. OpenAI also runs older-model monitors on every trajectory.
