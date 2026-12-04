# Crowded at the Frontier: Model Advantage and Herding among LLM Agents in the Minority Game
Zan-Kai Chong, Alan Yi-Lun Khor, Nur Alysha Ismady (independent researchers, Kuala Lumpur) (2026-11-27), arXiv:2611.36764v1 preprint. https://arxiv.org/abs/2611.36764. PDF: [chong2026-minority-game-herding.pdf](../papers/chong2026-minority-game-herding.pdf)

## Summary
In the Minority Game, N agents repeatedly pick side A or B and those on the less crowded side win; acting alike is punished. The paper mixes k "frontier" agents (Gemini 3.1 Pro, low reasoning effort) with N − k "secondary" agents (Gemini 3.1 Flash-Lite) and asks how the frontier advantage Δ (frontier minus secondary mean payoff) changes with the frontier share f = k/N. Agents see the last m = 3 winning sides and their own record, write a short private rationale, and choose. They are not told which models the others run.

Two closed-form benchmarks frame the test. Both give the same threshold f* = 2ε/(2ε + 2q − 1), where ε is how predictable the secondary crowd is and q is how reliably a frontier agent plays against the crowd.
- **Herding:** frontier agents all follow the same rule. Beyond f* the advantage flips to an equal loss.
- **Sharing:** frontier agents split the minority side among themselves. Beyond f* they keep a shrinking positive edge, 2ε/f.

A private-randomness ablation gives every agent a private random number, to see whether breaking the symmetry between identical agents restores the edge.

The pilot: N = 11, k ∈ {0, 1, 2, 3, 6, 11}, 100 rounds with the first 50 discarded, 1–3 seeds per cell, 31,900 calls.
- **Data lie on the herding side.** One frontier agent has a small, noisy edge; two or three have none; six lose to the secondary agents.
- **The threshold matches a prediction with nothing fitted.** The measured threshold is about 0.13, against 0.14 predicted from ε and q estimated in separate cells.
- **Copies of the frontier model are correlated; copies of the weak model are not.** The pairwise action correlation among frontier agents is close to the benchmark's (2q − 1)² = 0.22, while among secondary agents it is 0.00–0.02.
- **Private randomness lowered the frontier correlation at two of three shares but did not restore the advantage.** Few choices actually followed the number.

## Key numbers
- Estimated parameters: ε̂ = 0.039 (secondary-only cell), q̂ = 0.737 (single frontier agent); predicted f* = 0.14, 95% range 0.07–0.25 at this size (§V-A).
- Δ with randomness off (Table III): k = 1 +0.11 (SE over seeds 0.13), k = 2 −0.02, k = 3 −0.04, k = 6 −0.33. Benchmarks: herding +0.10, +0.02, −0.06, −0.30; sharing +0.10, +0.23, +0.21, +0.36. Measured f̂* = 0.13 (bootstrap 0.09–0.16).
- Correlations: frontier–frontier 0.24, 0.22, 0.25 at k = 2, 3, 6 (benchmark 0.22), and 0.16 at k = 11; secondary–secondary 0.00–0.02 (benchmark 0.006); frontier–secondary −0.01 to −0.05 (benchmark −0.04), negative in 9 of 11 seeds (§V-C).
- Frontier choices oppose the crowd's lean in 54% of cases (51–58%), between herding's 60% and the unaligned rule's 50%.
- Volatility σ²/N: 1.00 at k = 0, 0.89 at k = 1, 1.60 at k = 6. All-frontier population loses 0.40 per agent per round vs 0.26 for all-secondary.
- Randomness on: frontier correlation 0.24 → 0.01 (k = 2), 0.25 → 0.09 (k = 6), 0.21 unchanged at k = 3; Δ at k = 1 falls from +0.11 to −0.04; frontier choices follow the number in 58% of calls (§V-D).

## Critique
- **Pilot scale,** as the authors say: one model pair, one prompt, N = 11, 1–3 seeds per cell, one seed at k = 6 with randomness on. The k = 1 edge has an SE as large as itself.
- **The herding result needs only a shared rule.** An "unaligned" rule that ignores the crowd gives −0.28 at k = 6, almost the same as herding (−0.30). The reversal shows that identical agents act alike, not that they read the crowd.
- **The correlation is predictability, not kinship as such.** In the benchmark, ρFF = (2q − 1)²: copies correlate exactly as much as each is predictable given the shared history. Flash-Lite copies are just as much copies but barely correlate, because their choices are close to random. No different-model frontier pair is tested, so "same model" and "same predictable rule" cannot be told apart.
- **Shared input.** All agents see the same public history, so some correlation comes from the same input rather than shared weights.
- **Ablation changes both groups,** since every agent gets a number. The authors propose a frontier-only variant.

## Relevance
**OQ1 (shared parameters → correlated behaviour): partly.** This gives a clean, quantitative condition for when copies of one model act alike: their pairwise correlation is the square of how deterministic each copy's response to the shared input is (0.22 predicted, 0.22–0.25 measured for Gemini 3.1 Pro). Copies of a near-random model (Flash-Lite) do not correlate. So shared parameters lead to correlated behaviour *in proportion to how predictable the model is on that input*. It is a game, not code or monitoring, and the "same weights vs same input" confound is not separated.

**OQ4 (copies vs different models): partly, weakly.** Cross-tier correlation is slightly negative (−0.01 to −0.05) while within-frontier correlation is 0.22–0.25. But the two tiers differ in capability and are from one family, and the negative sign is built into the game (the frontier plays against the crowd).

**For the follow-up.** One idea is worth reusing. The follow-up's kinship number (choice overlap) will be high for any pair of *low-entropy* models, kin or not. Following this paper, report each model's own predictability (self-agreement) next to the pair's overlap, and test whether overlap exceeds what the two predictabilities imply. Otherwise "kin collude more" may just mean "deterministic models agree more".

**For A.** It also suggests that private randomness given to the writer would *not* reliably break a copy's shared choices; models largely ignored the number. A's deterministic rewrite does not rely on the model's cooperation, which is its advantage over prompting-based decorrelation.

No code, no monitoring, no collusion signal: no scoop.
