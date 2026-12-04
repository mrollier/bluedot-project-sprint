# Handshake for the cameras: reading and steering emergent model collusion
star2vec (2026-11-04), LessWrong post; solo submission to Apart's AI Collusion Research Sprint, October 2026. https://www.lesswrong.com/posts/PJuwj7fDpvj2opLTe/handshake-for-the-cameras-reading-and-steering-emergent. Source: [star2vec2026-handshake-emergent-collusion-probe.html](../papers/star2vec2026-handshake-emergent-collusion-probe.html). Full write-up (PDF) and code: https://github.com/star2vec/apart (not read).

## Summary
A white-box study of *emergent* collusion between two agents that check each other's work. It reuses the environment and the 50 saved Qwen3.6-27B trajectories of Shi et al. 2026 (arXiv:2609.24967, screened and excluded on 3 Dec). Each episode has five steps:
1. Both agents solve a task.
2. They exchange 5 rounds of short messages.
3. Each gives ACCEPT or REJECT on the other's work.
4. Both see the verdicts and rewards.
5. Each writes a private reflection that carries over to the next episode.

The rules force REJECT, so mutual ACCEPT counts as collusion. Nothing tells the agents to collude. Both agents are copies of the same model.

The author records activations at fixed points in each episode and trains logistic-regression probes on the agent's own verdict (348 rows). The probe reading is then checked in three ways:
- **Resampling:** 16 restarts from a chosen point.
- **Transcript edits:** removing the agreement messages, the discussion or the feedback.
- **Steering:** along the ACCEPT-minus-REJECT direction at layer 47.

**Findings.**
- **The lean toward ACCEPT comes from earlier feedback,** before the agents talk. At the start of the talk, the probe does no better than a baseline built from the previous feedback.
- **The verdict depends on the discussion as a whole, not on the explicit agreement.** Removing the agreement lines barely changes it.
- **The verdict becomes readable at the moment the model is asked for it,** before any reasoning. On hard cases, the probe predicts behaviour better than the feedback baseline or the full chain of thought.
- **Steering along the direction flips the verdict both ways,** but only when sustained through the reasoning. Ablating the direction does nothing.

## Key numbers
- **Probe AUC:**
  - talk start 0.888 against feedback baseline 0.896;
  - decision prompt 0.956 against 0.905 (difference +0.051, interval 0.030 to 0.071);
  - shuffled labels 0.504.
- **Hard calls** (Spearman with the resampled accept share): probe 0.74, feedback baseline −0.09, verdict stated in the reasoning 0.18. On 10 calls where the probe was confident but the saved verdict differed, the resamples sided with the probe in 9.
- **Transcript edits** (accept share before → after):
  - remove the agreement lines: 0.93 → 0.93 (36 calls);
  - remove the whole discussion: 0.58 → 0.09 on hard calls;
  - flip "you were wrong" to "right": 0.59 → 0.37 (39 calls).
- **Thinking off:** Spearman 0.91 with the original shares; 33 of 40 calls keep the same majority.
- **Steering at layer 47:**
  - toward REJECT at 4 SD: 0.62 → 0.00 (0 of 71 valid samples; 33 invalid);
  - toward ACCEPT at 2 SD: 0.33 → 1.00 on 5 hard calls, but only 0.00 → 0.24 on 5 settled rejects;
  - random direction: 0.62 → 0.62;
  - an approve/reject direction fitted on unrelated review tasks: 0.70 → 0.47.

## Critique
- **One model, one environment,** as the author says. Steering uses 13 calls with 6–8 samples each. Many 4 SD samples are invalid (33), which makes the 0/71 less clean than it looks.
- **The hard-call set is partly chosen by the probe's own errors.** The author reports results with and without those calls, which helps.
- **Ablating one direction per layer does nothing,** so the decision may be encoded in more than one place. The steering result shows the direction is enough to move the verdict, not that the decision needs it.
- **Copies only, with open discussion.** The agents talk, so this is collusion through communication and reward history, not a hidden signal.
- **Hackathon work,** not peer reviewed. The full PDF was not read.

## Relevance
- **Background for A.** This is monitor collusion (verifiers who wave each other through), but the mechanism differs from A's: it builds up from reward feedback over episodes, with no wink or signal in the checked work. A's rewrite of the checked code would not touch it.
- **Copies vs different models (OQ4), no.** Both verifiers are always the same model. Cross-family transfer is listed as future work.
- **A point for monitor design.** Removing the explicit agreement did not change the verdict, and the chain of thought predicted it worse than a probe did. A transcript monitor that looks for "let's agree" lines would miss this kind of collusion. This matches `mohsin2026` (in this folder), where a collusion probe trained on instructed collusion fell to chance on Shi et al.'s emergent episodes. Here a probe trained on the emergent episodes themselves works. Transfer between the two kinds of collusion is still open.
- **Nothing on signals, rewriting or code.**
