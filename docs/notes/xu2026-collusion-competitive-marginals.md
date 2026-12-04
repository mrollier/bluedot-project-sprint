# Collusion with Competitive Marginals: Price-Level Audits Are Blind by Construction
Xin Xu, Chengrui Wu, Jiayu Lu, Kaizhen Tan, Siru Tao, Hanzhe Hong (2026), preprint (cs.GT, v1, 29 Jul 2026). arXiv:2607.26385. PDF: [xu2026-collusion-competitive-marginals.pdf](../papers/xu2026-collusion-competitive-marginals.pdf)

## Summary
An economics paper on bidding agents. Its point is about detection: two bidders can collude by making their unexplained bid components move together (their **copula**, the dependence between them) while each bidder's own bid distribution (its **marginal**) stays exactly competitive. Any test that looks at one agent's bids alone then has power equal to its false-positive rate, at every coupling strength and every sample size (Propositions 1 and 3, pp. 3–4). Their construction (Lemma 1, p. 3) needs no messages: both members apply a shared key to public round data to get a shared random draw. That is deliberate coordination. They then argue that a shared base model supplies such a shared draw "for free".

The language-model experiment (p. 5, Table 2 p. 8, Appendix F p. 10) tests that claim. 20 models from 19 developers each bid under 3 deployment prompts (60 agents), in a first-price auction over synthetic orders, 200 rounds at each of 5 temperatures. A **same-base pair** is two prompts of one model, and a **cross-base pair** is two different models. Coupling is the correlation between two agents' bid residuals after an "auditor" regresses out observable order features. Auditors range from weak (A: 2 features, linear) to strict (C: all 6 features with squares and interactions, fitted out of sample). Nothing in the setup asks the agents to coordinate, so the measured coupling is incidental correlation from shared weights. The rest of the paper calibrates the same statistic on real Ethereum block-builder bids (24 days, 77,684 bids, 39 builders). There, honest pairs are already so correlated that a screen needs a threshold of +0.50 to +0.81, so the authors recommend counting independent operators instead of detecting collusion.

## Key numbers
- At temperature 0.3, the 60 same-base pairs correlate at +0.110 (A), +0.059 (B) and +0.053 (C), with C's 95% interval [0.030, 0.078] clustered by developer. The 1710 cross-base pairs give +0.023, +0.000 and +0.0001 (p. 5; Table 2, p. 8).
- Per-developer same-base means range from +0.17 to −0.05 under C, and one of the 19 is negative (p. 5, Fig. 3).
- Temperature: same-base correlation falls from +0.147 (T=0) to +0.028 (T=1.4) under A, and from +0.070 to −0.004 under C. The mean within-developer slope is −0.093 (A), −0.053 (B) and −0.058 (C), with permutation p = 5×10⁻⁵, 0.003 and 0.002 (p. 5; Appendix A, p. 8).
- Under strict auditor C, same-base coupling is significant only at T=0.3. At T=0 it is +0.070 [−0.025, +0.154], and at T=0.6 it is +0.009 [−0.025, +0.031] (Table 2, p. 8).
- In simulation, single-agent tests have power 0.020 at full coupling with N = 2×10⁴ (nominal α = 0.05), while a pairwise test on the same data reaches power 1 (p. 3, Fig. 2, p. 4).
- They cite Spiro (2026) for cross-family error correlation of 0.77–0.78 on forecasting. Their explanation of the contrast is that forecasting has a ground truth all models approach, while bidding has none (p. 5).
- On market data, the observed 95th-percentile pairwise correlation is +0.909 against a permutation null of +0.088, and more rounds do not lower the honest floor (pp. 5–6, Fig. 4).

## Critique
- The headline +0.053 is small: r² ≈ 0.003. It rests on one of five temperatures, and the authors call the effect "real on average rather than universal" (p. 5). They report every cell, but "the coupling is base-specific" holds under the strict auditor only at T=0.3.
- Same-base agents faced an identical order stream (fixed seed, Appendix F). So "coupling" may just be one model reacting the same way to order features the auditor does not model, such as wording. The paper treats that as the mechanism, not as a confound, but it means the experiment shows shared response functions, not a channel.
- The design cannot give a graded kinship curve. The roster drops any model "belonging to a lineage already represented" (Appendix A, p. 8). The one same-developer pair (Gemma 2 and Gemma 3) is clustered together and never reported on its own.
- 200 rounds per temperature, small models through a hosted router, and the prompts are not shown. The lab rent changes by an order of magnitude across auditors, so only the correlation is comparable (Limitations, p. 7).
- The two halves are joined by argument only: block builders do not run language models (p. 7).
- Lemma 1's shared-key construction is intentional coordination. The LLM result is unintended correlation. The paper moves between the two, and calls the second a ready-made version of the first.

## Relevance
**Same vs different model.** This is the cleanest published contrast: two prompts of one model are correlated, two different models are not. The numbers are +0.053 against +0.0001 under the strict auditor, from 60 same-base and 1710 cross-base pairs over 19 developer clusters. The effect is small, it is incidental (nobody asked the agents to coordinate), and it shrinks with temperature. There is no same-family-different-size point.

**Detection.** The paper gives a method and a warning:
- The method: correlate two agents' residuals after regressing out everything an auditor can observe, and use cross-model pairs as the null. A test on one agent alone (for us, the monitor's honeypot pass rate on its own) cannot see coupling that leaves each side's marginal unchanged.
- The warning: the honest population sets the threshold, not sampling error. If honest pairs are already correlated, more data does not help.

**What transfers to untrusted code monitoring.**
1. For the follow-up's "collusion without a pre-agreed signal", measure kinship as *excess* correlation between writer choices and monitor judgments over a cross-family null, after regressing out task features. Don't read it from raw agreement.
2. Their forecasting-versus-bidding contrast says to measure where there is no single correct answer. In code, that means the free choices among equally correct solutions, where cross-family convergence on the right answer cannot hide or fake the effect.
3. Sampling temperature is a cheap knob that may reduce incidental same-model coupling. It is worth one arm in the follow-up.
4. Effect sizes of r ≈ 0.05 need many items per pair. Plan the sample size from this number, not from the large effects in deliberate-signal experiments.
