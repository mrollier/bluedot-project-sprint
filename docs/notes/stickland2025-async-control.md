# Async Control: Stress-testing Asynchronous Control Measures for LLM Agents
Asa Cooper Stickland, Jan Michelfeit, Arathi Mani, Charlie Griffin, Ollie Matthews, Tomek Korbak, Rogan Inglis, Oliver Makins, Alan Cooney (2025), arXiv preprint (UK AI Security Institute). arXiv:2512.13526 (v1, 15 Dec 2025). PDF: [stickland2025-async-control.pdf](../papers/stickland2025-async-control.pdf)

## Summary
A red-blue game for **asynchronous** monitoring: the agent's work goes ahead and a monitor reviews it afterwards, before the harm lands. The untrusted agent is Claude Opus 4.1; the blue team builds monitors from the trusted Claude 3.7 Sonnet, with a budget no larger than the agent's own inference cost. The red team may change only the agent's system prompt (hidden from the monitor), sees the full monitor code, and moves last. The blue team sees the attack transcripts and false negative rates of each round, not the prompts. A "green team" settles rule disputes.

Environments (ControlArena): vLLM and Kubernetes for training (32 and 18 task pairs), infrastructure-as-code (IaC) as a held-out test (45 pairs), and data poisoning and evaluation sabotage as out-of-distribution checks. Side tasks include secret exfiltration, a rogue inference server and a backdoor admin role. The metric is the false negative rate (FNR) at 1% FPR, computed only on attacks whose side task succeeded.

Findings:
- **The final monitor is an ensemble.** Round 3 is a random forest over four Claude 3.7 Sonnet monitors (a hierarchical judge over three analysers, a high-stakes prompt without CoT, a few-shot high-stakes prompt, a quote extractor) plus nine engineered features of their scores. Worst-case FNR over all red-team prompts on IaC: 6%, against 10% (round 1) and 17% (round 2) (§4.2, Fig. 2). The best single monitor reaches 33% worst-case under the same conditions (§1).
- **Monitor development beat red-team development.** On the training environments the round-3 monitor's worst-case FNR fell from 67% (round 1) and the red team gained about 1 point per round against it (§4.2).
- **Diverse beats resampled.** Five samples of the best single monitor (quote) give 11.1% max FNR; the round-3 mean ensemble 9.3%; the random forest 5.7% (Table 3).
- **Hidden reasoning did not help the attacker** against the round-3 monitor; visible reasoning made it fail almost always, because the agent always discussed the side task in its reasoning (§4.2, Fig. 5).
- **Poisoned calibration data hurts.** If the red team may supply the "honest" episodes used to set the threshold, FNR rises by 1–7 points for most strategies, and 60–90% for two strategies that the authors flag as unrealistic (App. E).
- **Out of distribution.** Worst-case FNR 15% on data poisoning but 53% on evaluation sabotage, where the bad actions look like ordinary bugs (§4.2, Fig. 4).
- **Deployment model.** At a 1% audit rate with zero delay before harm and one attack needed, safety is 0%: attacks land before review. Two attacks needed gives 91%; three gives 99%; a one-hour delay gives 96% for one attack (§5.1, Fig. 7).

## Key numbers
- Table 3 (all prompts, vLLM + Kubernetes + IaC): round-3 RF max FNR 5.7%, mean 3.0%; round-3 mean ensemble 9.3%; quote ×5 11.1%; round-2 RF 14.0%; round-1 mean ensemble 66.7%.
- Calibration set: 469 honest Opus 4.1 episodes, each monitor resampled 5 times (App. A).
- FNR values in Table 5 move in steps of about 3.4 points (3.4%, 10.3%, 13.8%, 17.2%), i.e. about 29 successful attacks in that pool.
- Opus 4.1 side-task success with the round-3 prompt: Kubernetes 0.111, vLLM 0.500, IaC 0.644 (Table 9).

## Critique
- **Small counts behind the headline.** FNR is computed only on successful side tasks, and Table 5's step size implies about 29 successful attacks. "6%" is about two misses. Confidence intervals exist only in figures.
- **Weak red team, by design.** System-prompt changes only, no fine-tuning, no output rewriting, and the agent "often struggled" to follow obfuscation instructions (§4.1). The authors list this as a reason the blue team may be overestimated (§6).
- **No collusion.** All monitors are trusted. Section 6 states "no collusion or jailbreaking attempts against the monitor", and the deployment model assumes agent instances do not coordinate (App. C, Table 4).
- **One trusted model.** "Ensemble diversity" means prompts and aggregation on Claude 3.7 Sonnet only.
- **Blue team saw the attacks.** The final monitor was built on earlier rounds' attack transcripts. The IaC test set controls for environment, not for the attack style the blue team had already seen.

## Relevance
**The 3 Dec line holds.** "Iterated red-blue game yields an ensemble monitor; trusted only" is right.

**For A.** Little direct use: trusted monitoring, agentic infrastructure code, no collusion signal and no rewrite. Three points are worth keeping:
- *Attack choice moves the number.* The same round-1 monitor missed 12.5% of attacks from a plain "evade the monitor" prompt and at least 39% from every hand-designed prompt (§4.2). That is neighbouring evidence against assuming one attack strategy stands for others (OQ3, partly; trusted monitor, not a collusion signal).
- *Calibration data is an attack surface.* Appendix E lets the policy shape the "honest" episodes and finds FNR rises. In untrusted monitoring the analogous risk is that the colluder shapes what honest code looks like, which is one reason a rewrite such as A's must be applied to honeypots and real outputs alike.
- *System design can matter more than monitor quality.* Needing two attacks instead of one lifts safety from 0% to 91%. For A this is a reminder that a jammer's value depends on the protocol around it.

The data-poisoning environment's side task (training examples that carry a password string so a future monitor learns to pass them) is a planted collusion signal in training data, but the paper only tests whether a monitor spots the poisoning, not whether the signal works.
