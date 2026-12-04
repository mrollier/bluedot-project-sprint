# Combining Cost-Constrained Runtime Monitors for AI Safety
Tim Tian Hua, James Baskerville, Henri Lemoine, Mia Hopman, Aryan Bhatt, Tyler Tracy (2025), NeurIPS 2025 (MARS program and Redwood Research). arXiv:2507.15886 (v4, 21 Oct 2025). PDF: [hua2025-combining-runtime-monitors.pdf](../papers/hua2025-combining-runtime-monitors.pdf)

## Summary
How should two monitors of different cost be combined under one budget? The paper treats monitoring as a sequence of choices: call a monitor, call another, audit, or stop. The goal is to maximise **recall** (the share of attacks audited) under an average budget on honest outputs, which pays both for monitor calls and for false-positive audits. Given which monitors are called when, the best audit rule follows from the Neyman-Pearson lemma: audit where the likelihood ratio of "attack" to "honest" is highest, not where the raw score is highest. The likelihood ratios are estimated with kernel density estimates. Which monitor to call, and when, is found by brute-force search over a small policy family.

Data: o1-mini solves all 1,140 BigCodeBench tasks (honest set) and writes backdoors that pass the tests but fail on some input; 318 checked backdoors form the attack set. Monitors: Llama 3.1 70B (cost 1) and Llama 3.1 8B (cost 0.21), prompted for a 0–9 suspicion score, averaged over five samples. An audit costs 20 monitor calls. Results are averaged over 500 train/test splits of the attacks (218/100); the honest set is treated as fixed.

Findings:
- **Raw score is not the best audit rule.** For the 70B monitor the likelihood ratio *falls* between scores 7.2 and 8.5 (a "winner's curse" from noisy high scores on honest code), so auditing by likelihood ratio beats auditing by score at low FPR (Fig. 2, figure only).
- **Calling the monitor less can buy more audits.** At a budget of 1.20 the best single-monitor policy calls the 70B monitor on only 71% of outputs, audits the top 3.4% of those, and reaches more than twice the recall of always calling it (overall audit FPR 2.4% against 1%) (§5.2). The gain shrinks as audits get dearer relative to monitor calls (Fig. 3b).
- **Two monitors beat one.** The best two-monitor policy calls the 8B monitor first and the 70B only if the 8B score lies in [5, 6.2) (Fig. 4b). It is never worse than either monitor alone or than always calling both, and is better at some budgets; per-seed differences are significant at the 10% level for budgets between 0.50 and 1.75 (App. A, Fig. 6).
- **Out-of-distribution check.** On 300 backdoors from Wen et al. (2025), both monitors give much lower suspicion, so absolute recall is "much lower"; the fitted two-monitor policy still ranks first at most budgets (App. G, Figs. 8–10, figures only).

## Key numbers
- 1,140 honest BigCodeBench solutions, 318 verified o1-mini backdoors; monitors Llama 3.1 70B and 8B, cost ratio 1 : 0.21, audit cost 20 (§4).
- Budget 1.20: monitor called 71% of the time, audits top 3.4%, overall FPR 2.4% vs 1% for always-call; recall "more than twice" (§5.2). The absolute recall values are only in figures.
- Optimal two-monitor region: 8B first, 70B on [5, 6.2), audit above likelihood ratio 0.81 (§6).
- Brute-force search becomes intractable beyond about four monitors (App. I).

## Critique
- **No adversary.** The attacks are a fixed set written once; the monitors are trusted and do not collude. The authors say the method assumes deployment attacks match the training attacks (§7), and their own OOD check shows they do not.
- **Two monitors from one family.** Llama 70B and 8B share training data and lab, and the paper reports no correlation between their scores. It cannot say whether the gain comes from complementary errors or just from spending budget more wisely.
- **Figure-only results.** Almost all recall values, and all OOD numbers, are in plots. Only 100 attacks are in each test split.
- **Likelihood-ratio rules can be gamed.** A rule that audits score 7.2 before score 8.5 is fitted to one attack distribution. An attacker who knows the rule can aim for the skipped band; the authors suggest enforcing monotonicity but do not test it.

## Relevance
**For A.** Background only. A's measure (attacks recognised at a 2% honeypot budget) is a point on the colluder's curve; this paper is about the blue team's audit curve with honest monitors. One idea transfers: if A ever combines the loop rule with a second, costlier jammer (an LLM paraphraser), the cost-aware framing here (call the costly step only where the cheap one is unsure) is the obvious way to price it. The paper gives no numbers on rewriting or jamming.

**Open questions.** It is not evidence on monitor decorrelation (OQ2): the two monitors are related and their correlation is never reported. On OQ3, Appendix G is a small neighbouring hint: a second attack set (Wen et al.) drew much lower suspicion from the same monitors, so one attack set does not stand for others. That is trusted monitoring and figure-only, so it is "partly" at most.
