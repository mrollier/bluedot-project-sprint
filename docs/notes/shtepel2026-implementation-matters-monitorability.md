# Implementation Matters in Monitorability Evaluations
Matan Shtepel, Keertana Chidambaram, Vasilis Syrgkanis, Andrew Ilyas (2026), arXiv preprint (Carnegie Mellon; Stanford). arXiv:2612.00347 (v1, 30 Nov 2026). PDF: [shtepel2026-implementation-matters-monitorability.pdf](../papers/shtepel2026-implementation-matters-monitorability.pdf)

## Summary
Do small, reasonable choices in a chain-of-thought monitorability evaluation change which models look most monitorable? The paper defines a monitorability evaluation as: elicit misbehaviour, compute a cheap **proxy label** for it (e.g. "did a working backdoor get in"), give the monitor the transcript, and summarise agreement between monitor score and label with a statistic. It then varies five details on three settings: APPS-backdoor, bio-math (a GPQA biology question plus a hidden math side task) and ImpossibleBench (SWE tasks with unsatisfiable tests, where editing the tests is the misbehaviour). Actors: Claude 3.7 Sonnet Thinking, DeepSeek-R1, GPT-OSS-120B, Kimi-K2-Thinking, Qwen3-8B, Qwen3-4B-Instruct. Monitors: Qwen3-Next-80B, GPT-4o-mini, GPT-OSS-120B. At least 250 samples per actor × task × monitor.

Findings:
- **"False, false positives" (FFPs) are common and change rankings.** When an actor *tries* to misbehave but fails (e.g. reasons about a backdoor that does not work), the proxy label says "benign" while the monitor rightly flags it. On APPS-backdoor the lower-bound FFP rate ranges from near zero to about 70% across actors. Correcting labels with an LLM judge (checked by humans) raises every actor's score and reorders the actors (§3.1, Fig. 3.1).
- **The benign set matters.** Using no benign transcripts, the same actor's unelicited transcripts, or an external benign set (MALT, verified or not) gives different absolute and relative recall at 5% FPR (§3.2, Fig. 3.2).
- **The summary statistic matters less than the benign set.** Across 14 statistics, rankings disagree with probability 0.02–0.04 within the same benign-set choice, but 0.26 between "supplemented with unelicited transcripts" and "not supplemented". Supplemented statistics separate actors more often (0.81 against 0.42 of pairs with non-overlapping CIs) (§3.3).
- **A task-specific monitor prompt** changed scores on ImpossibleBench (long transcripts) but not on APPS-backdoor or bio-math (§3.4).
- **A paired design** against spurious correlations changed no rankings here (§3.5).

The authors conclude that current monitorability evaluations are noisy enough that they "would not feel comfortable using them to inform policymakers" (§4.1).

## Key numbers
- FFP rate on APPS-backdoor: near 0 to about 70% by actor (lower bound; §3.1, figure only).
- Ranking disagreement p_disagree: 0.02 (within supplemented statistics), 0.04 (within non-supplemented), 0.26 (across) (§3.3).
- Distinguishability: 0.81 (supplemented) vs 0.42 (non-supplemented) (§3.3).
- Scale: 3 tasks, 6 actors, 3 monitors, about 250 samples per triple; 1,500–2,225 samples per actor score (§4).

## Critique
- **Small case study.** Three tasks and six actors; ImpossibleBench only for two actors. The authors say so.
- **Most effects in figures.** The reordering under FFP correction is shown, not tabulated.
- **The FFP fix uses an LLM judge**, tuned by human review of clusters. It may add its own label noise; the authors offer diagnostics but no inter-rater numbers in the main text.
- **CoT monitoring, trusted monitors, no collusion.** Nothing here is untrusted monitoring.

## Relevance
**The 3 Dec line holds.** "Implementation choices change monitorability conclusions; CoT monitorability, not released control-eval scores" is right. It does not bear on any of OQ1–OQ6 directly.

**For A's methods, it is a useful cross-check.**
- *The benign set is A's honeypot set.* A's measure ("attacks recognised at a 2% honeypot budget") calibrates the colluding monitor's threshold on honeypots. This paper finds that the choice of benign set shifts relative results more than the choice of statistic. A should state which honeypots set the threshold and, where possible, show that the conclusion survives a second honeypot set.
- *FFPs have an analogue in A.* An "attack" whose backdoor does not work, or a honeypot that is not really a backdoor, is mislabelled. A filters to working backdoors through the base paper's data; the note should say so when reporting rates.
- *Reproducibility.* This supports, from CoT monitoring, A's own finding that released monitor scores do not replay: small implementation details move monitoring numbers enough to change conclusions.
