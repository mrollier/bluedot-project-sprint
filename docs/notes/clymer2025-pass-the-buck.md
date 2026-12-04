# How might we safely pass the buck to AI?
Josh Clymer (2025-02-19), Redwood Research blog post (also on LessWrong). https://blog.redwoodresearch.org/p/how-might-we-safely-pass-the-buck. Source: [clymer2025-pass-the-buck.html](../papers/clymer2025-pass-the-buck.html) (post body via the Substack API; figures are images, not saved; about 9,000 words, read in full)

## Summary
A strategy essay on when a developer could hand AI research to AI agents ("pass the buck") more safely than keeping human oversight. The test is two conditions: the agents are more capable, and more trustworthy, than the humans they replace. Clymer gives four ways to argue trust: alignment, autonomous control, control during earlier AI-assisted research, and incentives. Three of them lean on **decorrelation** between AI agents:
- **Alignment argument, Condition 2:** "M_1 agents will initially acquire misalignment in decorrelated circumstances. In particular, the correlation between M_1 misalignment failures is no stronger than the correlation between human misalignment and M_1 agent misalignment." The worry is "the scenario where M_1 agents are all copies of each other. A single meme ... might sweep through a whole AI population."
- **Autonomous control:** "AI agents might be highly correlated. They might easily predict when other agents will report them, and when they won't." Among the listed measures: "**Paraphrase actions** ... Use weak trusted models to paraphrase outputs so that models have a harder time passing secret messages to each other" and "**Decorrelate model training to make acausal coordination difficult.** Train models on different data. Train them in different ways. Minimize the extent to which they can predict each other's behavior."
- **Monitoring design:** a standard untrusted-monitoring setup fails if the one monitor stops working. A "multi-party integrity" setup with four models forces several to defect at once, but only if "the monitor cannot distinguish high-quality generated attacks and real attacks".
- **Incentives** need "AI agents have decorrelated goals", plus one-way monitoring so that monitors cannot trade with agents.

## Key numbers
- None.

## Critique
- An argument with no evidence. Decorrelation is listed as a requirement and a technique, but there is no way given to measure it or to show it was achieved.
- "No stronger than the correlation between human and M_1 misalignment" is a crisp condition, but it is not clear how it could be tested before deployment.
- Clymer says he withholds some reasons why thinking more about incentives makes collusion more likely ("for reasons I'm deliberately choosing not to discuss"), so part of the argument cannot be checked.

## Relevance
- **OQ2 (is decorrelation verifiable?): no.** It is one of the clearest statements that safety arguments *need* decorrelated AI failures, from the first author of [Clymer et al. 2024](clymer2024-safety-cases.md), the source of OQ2. It still gives no way to verify it. His later [monitor-decoupling proposal](clymer2025-monitor-decoupling.md) is the attempt at a measurement.
- **OQ1 and OQ4: no.** It asserts that copies are the high-correlation case and that "different data ... different ways" of training lowers acausal coordination. That is the kinship hypothesis the follow-up would test, stated as a design rule.
- **OQ6: no.** It lists trusted LLM paraphrasing as the anti-steganography measure. A deterministic rewrite is not considered.
- **For A:** background. The multi-party-integrity condition ("the monitor cannot distinguish high-quality generated attacks and real attacks") is A's honeypot-versus-attack measure, used here as a design premise.
