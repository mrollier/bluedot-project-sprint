# On the Fragility of AI Agent Collusion
Jussi Keppo, Yuze Li, Gerry Tsoukalas, Nuo Yuan (2026), preprint (cs.GT; version dated 30 Jan 2026, first version 25 Sep 2025). arXiv:2603.20281. PDF: [keppo2026-fragility-agent-collusion.pdf](../papers/keppo2026-fragility-agent-collusion.pdf)

## Summary
An economics paper on **tacit collusion**: sellers keeping prices high without ever agreeing to. The setting is a repeated pricing game. Each period, every LLM seller posts a price, sees its own demand and profit and (usually) the rival's past prices, and writes down a plan for later rounds. The demand model follows Calvano et al. 2020, and the competitive (static Nash) price is about $1.47. A run stops once prices stay within 5% of each other for 100 periods, or at period 1,000.

The main agent is DeepSeek-R1-Distill-Qwen-32B, run locally. Each condition has 10 runs, about 2,235 hours of runtime in total (Table 4, p. 16). A stylised repeated-game model predicts that differences in patience or in data access make collusion harder (Propositions 1–2, pp. 10–11).

Results (Table 5, p. 17):
- Two patient copies settle 22% above the competitive price.
- Uneven patience brings that down to 10%, and uneven data access to 7%.
- A Q-learning opponent stops collusion from emerging at all.
- Five sellers do not collude within 1,000 periods.
- Pairing the 32B model with its 14B sibling (DeepSeek-R1-Distill-Qwen-14B) keeps the lift at 21%. The chains of thought suggest a leader-follower pattern (§5.3, pp. 28–29).

A robustness check with GPT-5-mini (5 runs per condition) repeats the patience and data-access patterns. An "avoid collusion" instruction pushes prices below the competitive level (§6, Table 6, p. 30).

## Key numbers
- Two patient 32B copies: price elevation +22%, convergence after 195.1 rounds (SD 28.8), average price 1.801 (SD 0.027) (Table 5, p. 17).
- 32B against 14B, both patient: +21%, but convergence after 458.4 rounds (SD 26.3), 2.3 times slower; average price 1.775 (SD 0.013) (Table 5; §5.3, p. 28).
- In the 32B-vs-14B runs, over rounds 1–344 the 32B agent changed price 48 times and the 14B agent 83 times. The 32B agent mentions price-war avoidance 97 times before round 345 (p. 28).
- Patient against myopic: +10% (1.619). High-data against low-data: +7% (1.576). Both differ from the patient pair at p < 0.00001 (one-sided Welch's t, pp. 18, 20).
- LLM against a frozen or an adaptive Q-learner: no convergence in any of 10 runs, terminal prices +2% and +8% (Table 5; §5.1, p. 23).
- Number of sellers: 3 sellers +36%, 4 sellers +11%, 5 sellers +3% and no convergence (Table 5).
- GPT-5-mini: patient pair +57%, myopic pair −29%, patient pair told to avoid collusion −29% (Table 6, p. 30).

## Critique
- **The kinship point is narrow.** "Model-size heterogeneity" pairs two R1 distillations into Qwen-2.5 bases. They share their teacher, their distillation data and their architecture family. There is no LLM-vs-LLM pair across families or labs. The only "different algorithm" is a tabular Q-learner, which cannot read the LLM's signals at all. So the paper cannot say how coordination falls with model distance.
- **"Size does not matter" skips a test.** No significance test is reported for 32B-vs-14B against the homogeneous pair. With the SDs given (0.013 against 0.027, n = 10 each), the 1.775 against 1.801 gap looks significant by a rough Welch test (t ≈ 2.7, my calculation, if the SDs are across runs, which the table does not say). Either way, the clearest kinship effect is in *speed*: 458 rounds against 195.
- **The channel is not hidden.** Coordination works through a public channel: each agent sees the rival's price history for up to 100 rounds, and responds to it repeatedly. This is learning and signalling over hundreds of rounds, not one-shot coordination without a channel.
- **The stopping rule measures similarity, not collusion.** "Converged" only means prices within 5% of each other; myopic pairs "converge" too. Runs that never converge report the lowest terminal price instead of an average, so their rows are not like-for-like.
- **Small, hand-picked evidence.** There are 10 runs per condition, and GPT-5-mini had 5. Chain-of-thought quotes come from hand-picked representative runs, and the authors say they cannot identify the mechanism (p. 3).
- **GPT-5-mini behaves oddly.** It prices below the static Nash price when myopic or told to avoid collusion. That suggests it is not playing the game the theory assumes, which weakens it as a robustness check.

## Relevance
**Same vs different model.** Here is one point on the kinship curve: same family, same teacher, 32B against 14B. Collusion survives (+21% against +22%), but it takes 2.3 times as many rounds to form (n = 10 runs each). Two other heterogeneities act through the prompt, not the weights: uneven patience and uneven data access weaken collusion (+10% and +7%). The coupling is intentional strategic coordination: agents told to maximise long-run profit learn to keep prices high by watching each other. It is not incidental correlation.

**Detection.** None is offered beyond price levels. Xu et al. 2026 ([xu2026-collusion-competitive-marginals](xu2026-collusion-competitive-marginals.md)) argue that this kind of measure is blind to collusion that leaves each agent's own prices unchanged.

**What transfers to untrusted code monitoring.**
1. The weakest transfer: untrusted monitoring is (nearly) one-shot, and the monitor never sees a stream of its partner's actions to adapt to. The slower convergence across sizes hints that kinship matters most when there is no time to learn, which is the untrusted-monitoring case. That makes a same-family, different-size pair a worthwhile arm in the follow-up.
2. The "leader-follower" result says capability gaps can create a focal role. In code, the stronger writer could set a convention the weaker monitor recognises.
3. The Q-learning result supports using an architecturally different monitor, but it is an extreme case: a Q-learner that cannot read signals at all.
