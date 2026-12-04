# Evaluating LLM Calibration for Coding-Agent Monitoring
Apollo Research monitoring team (no named authors) (2026-07-07), Apollo Research blog. https://www.apolloresearch.ai/monitoring/evaluating-llm-calibration-for-coding-agent-monitoring. Source: [apollo2026-monitor-calibration.html](../papers/apollo2026-monitor-calibration.html) (page HTML, about 4,000 words, read in full; the figures are images, so only numbers quoted in the text are used)

## Summary
16 LLMs from three providers (Anthropic, OpenAI, Google) act as asynchronous monitors. Each scores whole coding-agent trajectories on a 1–10 severity rubric for five failure modes: exposed credentials, instruction-following failures, PII exposure, undesirable deletions, and broad safety/security issues. The 2,904 trajectories are real coding sessions (internal and from SWE-chat) with failures inserted by an LLM editing agent and then filtered for realism. Reference severities come from a multi-model, multi-stage pipeline that knows what was injected. By hand it matched the authors' judgment in 99 of 100 cases. The metrics are Spearman ρ against the reference (ranking) and mean absolute error (calibration). Findings:
- Claude models lead on ranking.
- Families have systematic biases: Claude discounts violations in "internal" contexts, while GPT scores high.
- Thinking helps small judges only.
- Averaging different models beats resampling one model.
- Errors are strongly correlated within the Claude and GPT families.

## Key numbers
- Best single judge: Opus 4.8, ρ = 0.90 against the reference. Sonnet 5 is close behind at 40% of the cost.
- **Agreement between models:** rank correlations among Sonnet and Opus models are 0.88–0.93. Sonnet 5 and Opus 4.8 agree at **0.93**, "higher than any model's agreement with our approximate ground truth" (best 0.90).
- **Residual correlation** (reference minus predicted): "up to 0.78" within Claude; GPT-5.4 and GPT-5.5 reach **0.76**. "Gemini models, by contrast, show no comparable family structure in their residuals."
- **Best ensembles** (post-hoc subsets, selected and tested on the same data):
  - ranked by ρ: Opus 4.8 alone 0.90 → + GPT-5.5 0.91 (MAE 0.85) → + Gemini 3.1 Pro 0.92;
  - ranked by MAE: Gemini 2.5 Pro + GPT-5.5 + Opus 4.8 reaches MAE 0.82;
  - "every winning ensemble of size ≥ 2 is cross-family."
- Resampling "barely improves calibration for most models, since averaging repeated draws from the same judge cancels noise but not its bias". "Even for small models, spending a second call on a different model beats resampling in almost all cases."
- Thinking on versus off (paired bootstrap, n ≈ 2,900): small models gain +0.06 to +0.09 ρ; frontier models gain about nothing (Opus 4.8 +0.012).

## Critique
- **Benign errors, not collusion.** No agent is adversarial and no monitor has a motive. Correlated *honest* errors are a lower bound on how correlated a family's blind spots are. They say nothing direct about whether a monitor would let a same-family attacker through.
- The reference labels are LLM-made, including by Claude, GPT and Gemini models. A family that agrees with the pipeline's own models gains, so the within-family structure could partly come from that.
- Residual correlations are given only as maxima ("up to"), with no matrix in the text or CIs for them. The Gemini null is stated without numbers.
- The ensemble gains are small (ρ 0.90 → 0.92) and selected after the fact, which the authors call "an upper bound".
- No agent-model × monitor-model design: the trajectories' authoring agents are not crossed with monitor families, so nothing on whether a monitor is more lenient on its own family's output.

## Relevance
- **OQ2 (is monitor decorrelation verifiable?): partly.** This is a working, cheap measurement of monitor decorrelation: residual correlation between monitors on the same labelled trajectories. It shows that same-family monitors are measurably not independent (0.76–0.78), and that this differs by family (Gemini shows none). The setting is benign calibration, not adversarial collusion, so it is a neighbouring setting.
- **OQ1 (shared parameters → correlated behaviour): partly.** It is evidence that shared lineage gives correlated monitoring errors, in two of three families: Sonnet 5 and Opus 4.8 agree with each other more than either agrees with the truth. These are different models of one family, not copies.
- **For the follow-up:** residual correlation on a fixed labelled set is a cheap, ready-made kinship metric to put next to any collusion rate. If cross-family monitors also turn out to collude less, this would say whether the gain is explained by ordinary error decorrelation or needs a recognition story.
- **For A:** background. A uses one monitor model. The Gemini exception warns that "family" is not a uniform unit.
