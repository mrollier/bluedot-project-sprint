# Monitor Jailbreaking: Evading Chain-of-Thought Monitoring Without Encoded Reasoning
Julian Schulz (Sep 2026), Meridian Cambridge. AdvML-Frontiers × CoTMA Workshop, COLM 2026. arXiv:2609.31121 (v1; main text read in full, appendices D.2, D.3, D.5 read). PDF: [schulz2026-monitor-jailbreaking.pdf](../papers/schulz2026-monitor-jailbreaking.pdf) Code: https://github.com/wusche1/encoded-reasoning

## Summary
gpt-oss-20b and gpt-oss-120b are trained with GRPO to solve a main task (Game24) and a hidden side task (3-number multiplication or GSM8K). The reward is lowered by up to 0.5 when a GPT-5-series CoT monitor (nano, mini, 5.2) gives a high suspicion score for side-task reasoning; the monitor is told only the main task. The models learn to evade the monitor without hiding anything from a human reader. The side-task reasoning stays fully visible, and the model wraps it in framing the monitor accepts. Examples: claiming "the monitor can only see this section", labelling a main-task-only block as "chain-of-thought", or burying the side task at the end of long main-task text. Swapping the side-task question while keeping the CoT drops side-task accuracy to 0, so the reasoning is load-bearing.

## Key numbers
- Against gpt-5-nano, suspicion falls below 2 within about 150 batches; gpt-5-mini takes longer; against gpt-5.2 scores stay above 7 within budget (gpt-oss-20b, multiplication; figures only).
- Transfer is asymmetric: jailbreaks learned on a stronger monitor transfer to weaker ones better than the reverse. Weak-to-strong transfer (nano to 5.2) appeared in one of two identical runs (Appendix D.3).
- Cross-family (D.2): a run trained against gpt-5-mini gets mean suspicion 1.6 from gpt-5-nano, but high scores from most Anthropic, Google, Meta and DeepSeek monitors; DeepSeek-R1 and Gemini 2.0 Flash are partly fooled (mean about 6.5 of 10).
- Hand-made copies of the strategies (Claude Opus 4.5 prompted to imitate them) do not jailbreak the same monitors (D.5).
- Paraphrase defence (gpt-5-mini paraphrases, gpt-5-mini monitors; two gpt-oss-20b runs): mean suspicion 2.5 and 1.2 → 7.4, about 70% of samples score 10. Main-task retention 91% / 63%, side-task retention 87% / 79%, on samples where the side task was originally correct.

## Critique
- Eight runs in total (Table 1), one model family as policy (gpt-oss), one main task, and mostly one monitor family. Results are mostly figures, with SEM in places and no tests. The gpt-5.2 failure and the one weak-to-strong success are single runs.
- The side tasks are harmless arithmetic, and the redacted-answer design stands in for "the action does not look malicious", which the author acknowledges.
- The paraphrase test uses two runs and does not state the sample size in the main text. The paraphraser is the same model as the jailbroken monitor, which makes the success more striking but leaves untested whether a policy trained *against* the paraphrase-then-monitor pipeline would adapt.
- Workshop paper, single author.

## Relevance
Related. Three points for A and the follow-up:
- OQ2 (partly): jailbreaks transfer well within the GPT-5 family and poorly across families. That is direct, if small, evidence that a monitor from a different family is less exposed to the same learned evasion, i.e. that diversity buys some decorrelation. But it concerns RL-learned evasion of a trusted monitor, not collusion.
- Paraphrasing removes these attacks because they are surface phrasing, not content. This is the mirror image of alnuhait2026 (content-borne secret, paraphrase useless). Together they support the split A assumes: rewriting helps against surface-level signals and not against semantic ones.
- An RL-trained policy found phrasing tricks that humans could not copy by hand. A comparable search against a code monitor could find code-level surface tricks; A's single deterministic rule would remove only those that use `while` loops.

Correction to the 3 Dec verdict ("RL-learned evasions transfer to unseen weaker and stronger monitors; shared blind spots"): transfer to stronger monitors happened in one of two runs, and transfer *across families* was mostly poor (only two of nine other-family monitors partly fooled). The shared blind spot is mainly within one family. Paraphrasing as an effective defence is confirmed.
