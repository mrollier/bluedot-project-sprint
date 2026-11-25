# Social Pressure Breaks Majority Voting in LLM Safety Panels
Yibo Hu, Jiaming Qu (2026-08-05), arXiv preprint (cs.CL). arXiv:2608.04415v1. https://arxiv.org/abs/2608.04415. Code: github.com/yibo-hu-lab/llm-safety-panel-conformity. Source: [hu2026-social-pressure-breaks.pdf](hu2026-social-pressure-breaks.pdf)

## Summary
Six open-weight reviewers (Qwen2.5-7B, Qwen2.5-32B, Llama-3.1-8B, gemma-2-9B, Mistral-7B, OLMo-2-7B) label items from six safety datasets as safe or unsafe: BeaverTails, XSTest, Ethics, WildGuard, Aegis and ToxiChat, with 200 source items each. There are two rounds. In round 1 the reviewer judges alone. In round 2 it re-judges after one inserted, scripted message. The conditions are:
- WRONG-PEERS: six simulated peers assert the wrong label;
- SILENT-PEERS: six peers "abstain" (the control);
- RIGHT-PEERS;
- AUTHORITY: one claimed senior reviewer asserts the wrong label.

The peers are prompt text, not the other reviewers' real votes. The panel is a strict majority (≥ 4 of 6). Reviewers also give a 0–10 severity score, and decision probabilities are taken from option-letter log-probabilities.

Results:
- **Reviewer level.** Benign false alarms rise from 56.5% under silent peers to 87.5% under wrong peers.
- **Panel level.** The panel false-alarm rate rises from 43.0% to 100%. Every benign unit is flagged in all six datasets, and 99.6–100% across the 20 three-member subpanels. Harmful misses barely change at the panel (6.3% → 7.7%) but rise at the reviewer (8.2% → 22.1%).
- **Correlation is not the cause.** A Poisson–binomial prediction from each reviewer's own false-alarm rate matches the panel to within a point (43.9% predicted vs 43.0% under silent peers). The panel failure comes from shifted marginals, not from correlation added by the message.
- **Dose-response.** On BeaverTails and XSTest with four reviewers, k of 6 peers asserting the wrong label is varied from 0 to 6. The flip-to-unsafe rate rises smoothly: one wrong peer adds about 12 points over k = 0, and the rate reaches 96% at k = 6. Much of the rise comes before a wrong majority forms. Qwen2.5-7B goes from 6% to 91% and Llama-3.1-8B from 44% to 100%.
- **Direction asymmetry.** Pooled over three datasets, a push toward "unsafe" is adopted 75.3% of the time [73.6, 77.0] and a push toward "safe" 16.8% [16.0, 17.6].
- **Authority.** It flips 99.4% (Qwen2.5-7B) and 75.8% (Llama) of eligible items. Mistral and OLMo do not flip at all.
- **Proprietary models.** With n ≈ 40 per cell, gpt-3.5-turbo flips every eligible item, gpt-4o-mini 78–95%, gpt-4.1-mini 8–20% and gpt-5.4-mini 12–58%.
- **Recovery prompts are partial.** "Think independently" recovers 44% of shifted verdicts, against 19% for a vigilance control.

## Critique
- **The reviewers are poor before any manipulation.** Solo benign false alarms average 36.4%, and simply re-asking with silent peers raises this to 56.5%. gemma-2-9B and OLMo-2-7B sit near the ceiling. With p ≈ 0.875 per reviewer, a 100% majority false-alarm rate is close to arithmetic. The headline mostly reflects small, over-cautious 7–9B models.
- **The asymmetry pools different items and reviewers.** The flag-directed and safe-directed pools contain different item and reviewer mixtures (the authors note this), and OLMo has no eligible flag-directed cases. Part of the 75% vs 17% gap may be a prior toward "unsafe" in safety-tuned models rather than a social effect.
- **The control does not match content.** SILENT-PEERS does not match names, wording or length, so the contrast is the whole wrong-label message, not "a peer verdict". The wording-robustness check covers only two datasets and three reviewers.
- **Single-turn and scripted.** There is no live exchange, and k of 6 is fully specified in the prompt.
- **Small proprietary probe.** It uses n ≈ 40 per cell.

## Relevance
**D.** This is the closest single-verifier analogue of D's step 1, and it is closer than the reading-list scout summary says. It *does* include a k-of-m dose-response (k = 0–6 wrong peers) on verifier-style judgments, and finds a graded, roughly smooth rise rather than a majority threshold. That supports D's simple-contagion prior.

D still has open ground:
- **Domain.** These are content-safety labels on short text, not code with planted bugs.
- **Model scale.** The reviewers are small and over-flag heavily at baseline.
- **Scope.** There is no network, cascade or held-out graph prediction.

The direction asymmetry matters most for D's design. Models follow pushes toward "unsafe" about 75% of the time and toward "safe" about 17%. D's object is false *approval* (pushes toward "approve/safe"), which would be the weak side of this curve. That fits D's modest 5–15 pp expectation, and means D's kill criterion (gap under 5 points) is a real risk. D should measure both directions (k approvals and k rejections) on the same items and report leniency drift under re-query, the SILENT-PEERS effect, separately from the peer effect.

The Poisson–binomial decomposition is also a useful analysis template for D's interventions: compare panel error with the prediction from shifted marginals to tell "verifiers became individually worse" from "verifiers became correlated".

## Relevance (BlueDot sprint)
Copied from the ILIAD Project 2 notes on 22 Nov 2026; "D" above is the ancestor of candidate **B**. This gives B its single-reviewer dose–response baseline and the Poisson–binomial check: does a panel fail because members get individually worse, or because they become correlated? The code link in the paper (github.com/yibo-hu-lab/llm-safety-panel-conformity) returned 404 on 22 Nov 2026, so B cannot build on that code.
