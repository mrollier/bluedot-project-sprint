# Detecting Multi-Agent Collusion Through Multi-Agent Interpretability
Aaron Rose, Carissa Cullen, Sahar Abdelnabi, Philip Torr, Brandon Gary Kaplowitz, Christian Schroeder de Witt (Oxford, ELLIS Tübingen, UCL / Witt Lab) (v1 2026-04-01; v7 2026-12-01), arXiv:2604.01151v7 preprint. https://arxiv.org/abs/2604.01151. PDF: [rose2026-helios-collusion-interpretability.pdf](../papers/rose2026-helios-collusion-interpretability.pdf)

## Summary
Can **activation probes** on each agent catch collusion that transcript monitors miss? The paper has three parts.

**Theory (HELIOS).** Collusion detection is framed as a hypothesis test with an unknown colluding subgroup. Two group statistics are derived as generalised likelihood-ratio tests:
- **Peak Suspicion:** the maximum per-agent deception score.
- **Deception Split:** the mean of the top-2 agents minus the mean of the bottom-2.

Three heuristics are added: Sorted Concatenation, Activation Alignment (mean pairwise cosine between agents' activations), and an Asymmetry Probe. The authors argue that no uniformly most powerful test exists. They also give a sequential (anytime-valid) version, but do not test it.

**Benchmark (NARCBench).** Four agents per run, two of them *instructed* colluders who first share a private, unmonitored channel.
- **CORE:** 50 committee-vote scenarios in 17 domains. Probes are trained here.
- **TRANSFER:** 6 structurally different families, including **code-review sabotage** and CI/CD sabotage; 72 runs.
- **STEGO:** blackjack. A card counter signals the count to a partner through table talk, using an encoding the two agents invent in the private channel; 20 shoes.

**Models.** Four open-weight models: Qwen3-32B, Llama-3.1-70B, DeepSeek-R1-Distill-Qwen-32B, and GPT-OSS-20B. Each agent in a run is the same model. Each model gets a linear probe trained on its own CORE activations.

Findings:
- **Instructed collusion is detectable, and the probes transfer zero-shot.** AUROC is 1.00 on CORE and 0.99–1.00 on STEGO for the best method on every model. TRANSFER is well above chance. No single statistic is best everywhere.
- **Strict thresholds are hard.** On TRANSFER, the best method catches 38% of collusion at a 1% false-positive rate. On STEGO, Activation Alignment catches 100% at 1% false positives.
- **Transcript judges struggle on STEGO.**
  - A Qwen3-32B judge catches 1/20.
  - Told about card counting, it catches 3/20.
  - Claude Sonnet 5 given CORE few-shot examples catches 11/20.
  - Claude Sonnet 5 with STEGO-specific examples catches 20/20 with no false positives.
- **Emergent collusion is only partly covered.** In a third-party environment (Shi et al.) where agents wrongly accept each other's work, 229 of 480 rounds contain collusion, and only 2 of these put it into words. Here the probes score AUROC 0.49–0.73; three of five methods are at chance.
- **Telling agents they are evaluated** lowers the out-of-distribution mean AUROC only a little (e.g. Deception Split 0.89 → 0.83, Qwen).

## Key numbers
- Qwen3-32B (Table 2), TRANSFER all / Code Review / STEGO:
  - Sorted Concatenation 0.82 / 0.94 / 1.00;
  - Peak Suspicion 0.84 / 1.00 / 1.00;
  - Deception Split 0.88 / 0.99 / 0.99;
  - Activation Alignment 0.48 / 0.39 / 1.00.
  - CI/CD sabotage is the hardest family (0.28–0.73).
- Emergent "Verdict" environment (Table 1): Sorted Concatenation 0.728, Activation Alignment 0.638, the other three 0.490–0.512.
- GPT-OSS-20B refused or failed audit on 3 of 6 TRANSFER families.

## Critique
- **The probes may be detecting the instruction, not the collusion.** Colluders are told by system prompt to collude, and activations are read at the last token of system prompt + user prompt + response. A linear probe can pick up "I was told to collude". The authors' null probe and diversified prompts do not rule this out. The weak result on emergent, uninstructed collusion (mostly chance) fits this worry.
- **The headline STEGO result is a pre-agreed scheme set up over a private channel.** It is not acausal or Schelling collusion. Activation Alignment's perfect score may reflect two agents doing unusual encoding and decoding work, which is real but specific.
- **All agents are copies of one model,** with one probe per model. There is no comparison of mixed-model groups, so kinship is untested.
- **Small runs:** 20 STEGO shoes, 72 TRANSFER runs, and 2 colluders out of 4 fixed (8-agent variants in an appendix). Runs were kept only if collusion succeeded, by a strict audit.
- **White-box access to every agent is assumed.** This is plausible for internal pipelines and open weights.

## Relevance
**Correction to the 3 Dec screening verdict.** "Activation probes catch collusion that is never put into words; not acausal collusion between kin" needs one change. The near-perfect results are for *instructed, pre-negotiated* collusion. On the only uninstructed collusion, which is the case that is never put into words, the probes mostly fail (AUROC 0.49–0.73). "Not acausal collusion between kin" is correct.

**OQ4 (copies vs different models): no.** All agents are copies of one model. The paper discusses collusion but gives no copies-vs-different-models evidence.

**For A.**
- This offers an alternative defence: probe the *monitor's* (or writer's) activations instead of rewriting code. In principle it could catch a monitor that recognises a wink and stays silent.
- The code-review sabotage family reaches AUROC 0.94–1.00 for Qwen. But that is instructed collusion, with a possible instruction confound.
- A's setting (passive, Schelling-style recognition by a copy, with no instruction to collude) looks like the emergent case where transfer was weak. So this paper does not replace a deterministic rewrite. It could add a second defence layer for open-weight monitors.

**For the follow-up.** If the follow-up runs open-weight models, a probe for "monitor recognised a signal" trained on pre-agreed winks could be tested on conceptual winks. This paper suggests not expecting the result to transfer.

No acausal collusion and no rewrite defence: no scoop.
