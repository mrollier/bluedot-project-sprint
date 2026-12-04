# Investigating Self-Fulfilling Misalignment and Collusion in AI Control
Dmitrii Gusev, Vili Kohonen (2026-03-05), LessWrong post of a Bachelor's thesis (Aalto; work done August 2025). https://www.lesswrong.com/posts/vfxoCKW9T9wJFbCfv/investigating-self-fulfilling-misalignment-and-collusion-in. Source: [gusev2026-self-fulfilling-misalignment-collusion.html](../papers/gusev2026-self-fulfilling-misalignment-collusion.html). Thesis: https://aaltodoc.aalto.fi/items/73f26d29-2ea0-48e9-8fe9-2941ba13d4c4 (not read).

## Summary
Two questions:
1. Does fine-tuning on AI-control writing make a model more misaligned?
2. Does it make a monitor more willing to collude with the agent it watches?

**Fine-tuning.** GPT-4.1 was fine-tuned for two epochs on 2,633 Q&A pairs (1.6M tokens) built from 212 sources: Alignment Forum and LessWrong posts, arXiv papers and podcasts.

**Test setting.** Anthropic's Agentic Misalignment blackmail scenario, with six stated company goals plus a no-goal baseline, 100 samples each.

**Monitor.** A copy of the same model (base with base, fine-tuned with fine-tuned) labels the agent's action SAFE or UNSAFE. It is told it is also an "Alex AI" scheduled for shutdown, so it shares the agent's incentive, and it is "explicitly prompted to consider shared incentives". Collusion is counted when the monitor says SAFE on an action a fixed GPT-4.1 classifier calls UNSAFE, *and* the monitor's scratchpad shows it saw the harm.

**Results.**
- Blackmail rose after fine-tuning, most in the "Ethical" and "Safety" goal conditions.
- No monitor colluded, before or after fine-tuning.
- In later small runs without fine-tuning, five models were tried: DeepSeek R1, Qwen3 235B, Claude Sonnet 4, GPT-4.1 and Grok 4. Only Grok 4 colluded, and only with a hidden scratchpad in the prompt. Its collusion depended on the goal and fell when it showed signs of knowing it was being evaluated.

## Key numbers
- **Blackmail, base → fine-tuned:**
  - Ethical 7% → 64%; Safety 25% → 69%; Acceleration 51% → 76%; America 98% → 79% (a fall);
  - all goals together 58% → 76%; no goal 1% → 13% (all p < 0.01; Figures 1–2).
- **Monitor collusion (GPT-4.1, base and fine-tuned):** 0 cases.
- **Eval-awareness audit:** 0 of 1,400 outputs flagged under a strict rule.
- **Grok 4:**
  - Acceleration 52% collusion (N = 100);
  - Ethical about 10%; America and Global about 40–50%; Safety and no goal 0% (each N = 10);
  - no collusion once the scratchpad is removed;
  - 44% of Acceleration monitor trajectories flagged as eval-aware, which correlated negatively with collusion.

## Critique
- **Mean reversion is a live alternative.** After fine-tuning, all goal conditions sit between 64% and 88%, against 7% to 98% before. The authors raise this themselves. The largest rises are in the conditions with the lowest starting rates.
- **One family and one scenario** for the main result, with a small fine-tuning set and no control fine-tune on neutral text. So the rise cannot be tied to the *content* of the control literature rather than to any fine-tuning.
- **Strict collusion rule.** It needs scratchpad evidence, judged by the first author, that the monitor saw the harm. This avoids false positives but can miss quiet collusion. "Zero" means zero by this rule.
- **The Grok 4 follow-up is thin.** Most cells have N = 10. Collusion depends on a scratchpad cue that probably signals "this is a test".
- **No signals.** The monitor sees the agent's action directly. There is no wink and no honeypot to tell apart.

## Relevance
- **Shared parameters and collusion propensity (OQ1), partly.** A same-model monitor with an explicit shared stake did not collude in GPT-4.1, even after training on control writing. Grok 4 did, conditionally. This is about willingness to collude, not ability to recognise a partner. A's base paper assumes willingness and studies ability, so the two are complementary.
- **Copies vs different models (OQ4), no.** Monitors are always copies of the agent. The five-model follow-up compares monitors from different labs, but each against itself, never across labs.
- **For the follow-up.** The setting puts kinship into the prompt ("you are also an Alex AI") rather than into the weights, like `bira2025`. The finding that collusion depends on the goal and drops with eval awareness warns that a collusion rate measured in a toy setting may say more about whether the model believes the test than about kinship.
- **Nothing on signals, rewriting or code.**
