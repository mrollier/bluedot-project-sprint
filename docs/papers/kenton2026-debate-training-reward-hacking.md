# Debate Training Reduces Reward Hacking in RLAIF
Zachary Kenton, Lili Janzer, Rory Greig, Tian Huey Teh, Kirill Tyshchuk, Jonah Brown-Cohen, Harri Edwards, Senthooran Rajamanoharan, Noah Y. Siegel, Natasha Jaques, Rohin Shah (2026), Google DeepMind preprint. arXiv:2608.17776 (read v1, 18 Aug 2026)

## Summary
The first public result in which a large model is trained by reinforcement learning on a debate game, as the 2018 proposal intended, and not merely asked to debate at inference time. The policy is a "Gemini 2.5 Flash-class" model with full-parameter training. The judge is a frozen, weaker Gemini 2.5 Flash Lite. The tasks are competition-style mathematics questions with a checkable final answer, so the authors can see when the policy starts fooling the judge ("reward hacking": reward goes up while true accuracy and judge quality go down).

Protocols. RLAIF-A: Alice answers, the judge scores. Debate-AB: Alice answers, Bob critiques, the judge decides whether Alice's final answer is right. Debate-ABA: Alice also gets a rebuttal. Alice and Bob share weights. A run trained on the true answers (RLVR) is the upper reference.

Findings. The single-player baseline hacks the judge. Debate keeps the judge's quality stable through training and holds its peak accuracy. With a judge weakened further, a third turn helps. Without a word limit on the critique, Bob wins almost everything by exploiting the judge's bias toward long text.

This is a brief note. I read the abstract, Sections 1 to 3.3, 4.2, 5.2 and 5.3, and the related-work section, on 25 Nov 2026 from the arXiv PDF (converted to text). I did not read Sections 4.1 and 4.3 to 4.5 in full or the appendices. Most results are in figures; I did not read values off plots.

## Key numbers
- **Headline (abstract, Section 4.1).** Peak validation accuracy under debate is "∼2 percentage points higher than baseline (P(best) = 0.9987; Table 1), recovering roughly 45% of the gap to the RLVR" reference. The authors rank this below the stability findings in importance.
- **Judge quality.** Measured by Matthews correlation coefficient. "Under the RLAIF-A baseline, judge MCC degrades steadily ... Under debate, MCC remains" stable (Section 4.1).
- **More turns help a weaker judge (Section 4.2).** With chain-of-thought disabled and the judge held to under fifty words: "a clear ordering: ABA > AB > A in terms of judge MCC stability, and this advantage transfers to validation accuracy (Figure 5)."
- **More turns do not help the standard judge (Section 4.2).** "In preliminary experiments with a standard judge (as in the main experiment), we found no advantage for ABA over AB, because the judge performance was already maintained."
- **Default outcome without constraints (Section 1 and 5.2).** "hacking the judge is probably the default result from training with debate unless measures to restrict the players are added (in our case, word limits up to 150 words)".
- **Convincing the judge of the truth is slow (Section 5.2).** With Bob rewarded on ground truth, "Bob's reward increases only slowly", "perhaps due to the judge being too noisy and stubborn" (Section 1).
- **A limit on the debate advantage (Section 5.2).** Because the judge rules on the final answer, a judge or Bob who spots a flaw "may be required to derive the correct answer independently ... reducing some of the theoretical advantages envisioned for debate."
- **How the authors place concurrent work (Section 2).** Gould et al. (2026) "use best-of-N optimization as a proxy for debate training, finding critic rounds improve accuracy but self-play optimization of the critic adds little"; Elasky et al. (2026) "find inference-only debate helps only when the critic's classification ability exceeds the judge's"; Wells et al. (2026) find "generator accuracy increases but the critic exploits the judge through spurious critiques".
- **Stated open questions (Sections 5.1 to 5.3).** "The most critical is whether debate's benefits transfer to domains without verifiable ground truth." Also: "We also lack a detailed explanation of the underlying training dynamics governing why/when reward hacking arises relative to mathematical improvement, why debate keeps judge performance stable, or why debate accuracy plateaus rather than continuing toward the RLVR roofline."

## Critique
- One domain, a proprietary dataset, one model family for policy and judge. The authors list all three as limits.
- At most three turns, flat. No decomposition into subclaims, no recursion, so nothing here tests the stability condition that the debate theory papers need.
- The turns result is one comparison (two against three turns) under one way of weakening the judge. It is not a curve of error against debate length.
- The accuracy gain is about two points. The robust finding is that judge quality does not collapse.
- Word limits do the balancing. The authors say they restrict "the critic from being able to explain subtle errors in sufficient depth".

## Relevance
Candidate **D**, and its proposed follow-up (does more evidence help a real judge). Project D's report says that two well-known studies found no gain from more rounds ([khan2024-persuasive-llm-debate](khan2024-persuasive-llm-debate.md), [kenton2024-weak-judges-strong-llms](kenton2024-weak-judges-strong-llms.md)). This paper refines that: an extra turn helped when the judge was too weak to solve the problem alone and did nothing when the judge already held up. That is at least compatible with the factor-graph picture, where extra reveals matter in proportion to what the judge cannot infer unaided. It is not a test of it: a turn of free text is not a revealed fact, there are two data points, and the measured quantity is robustness under training, not a judge's distance from the truth.
