# Do LLMs Beat Nash? Testing Decentralized Coordination in Self-Play Multi-Agent Games
Deborah Sinishaw, Qile Zhu, Edwin Meriaux, Gregory Dudek (McGill University) (2026-08-12), arXiv:2608.12547v1 preprint (5 pages). https://arxiv.org/abs/2608.12547. PDF: [sinishaw2026-llms-beat-nash.pdf](../papers/sinishaw2026-llms-beat-nash.pdf)

## Summary
A short benchmark of one-shot, no-communication games played by independent copies of one model. Each copy is told that its counterparts run the same model, sees the payoff table, and returns a probability distribution over actions. The expected joint payoff of the two (or more) distributions is scored on a two-sided scale: 0 is the *worst symmetric Nash equilibrium*, +1 the best joint cell, −1 the worst cell. Action labels are rotated and rotated back, so a first-option bias does not look like coordination.

- **Tier 1:** seven two-player archetypes (coordination, stag hunt, chicken, prisoner's dilemma, public goods, anti-coordination, battle of the sexes) plus three controls, with 2–10 actions, 12–30 trials per game, all 13 models.
- **Tiers 2–3:** six team-game archetypes with two teams of 2–3 agents and 2 or 3 actions, 8–9 trials per game, only the 11 open-weight models (the hosted ones were too costly).

Models: Gemini 3.5 Flash and GPT-5.6 Luna (hosted), and 11 open models of 1–14B (Gemma 2/3/4, Llama 3.1/3.2, Mistral 7B, DeepSeek-R1 14B, Phi-4-Mini). About 53,000 game instances.

Findings:
- **Dyads: copies often beat the worst equilibrium.** The two hosted models reach the optimum in four or five of seven archetypes. Open models reach 0.7–0.9 in stag hunt and public goods, and 0.2–0.65 in the prisoner's dilemma. Results are stable across 2–10 actions.
- **Anti-coordination fails.** Several open models score below −0.5 when the copies must choose *different* actions. Symmetric copies duplicate each other.
- **Teams: little survives.** With 2 actions, only DeepSeek-R1 14B and Gemma 4 e4B are clearly positive. With 3 actions nearly every model is below Nash, except in the threshold game.
- **Size does not predict score** among the open models.

## Key numbers
- Tier 1 hosted models: Gemini 3.5 Flash at 1.00 in 5 of 7 archetypes; GPT-5.6 at 0.86–1.00 in 4, and 0.47–0.60 in prisoner's dilemma, public goods and battle of the sexes (§V).
- Tier 1 open models: chicken −0.21 to 0.76; anti-coordination below −0.5 for Gemma 3 12B, Gemma 2 9B and Gemma 3 4B (§V, Fig. 3). Gemma 4 e4B −0.88 in battle of the sexes (§VI).
- Tier 2 (2 actions): DeepSeek-R1 14B public goods 0.25, threshold 0.59, congestion 0.51; Gemma 4 e4B zero-sum 0.49; threshold positive for every model (0.06–0.59); the other eight models down to −0.49 (§V).
- Tier 3 (3 actions): most models −0.07 to −0.26; best are Gemma 4 e4B 0.24 and DeepSeek-R1 14B 0.21 in threshold; Gemma 4 e4B coordination goes from 0.13 to −0.12 (§V–VI).

## Critique
- **No cross-model or "not told" arm.** Every game is self-play with the same-model framing. Nothing separates "being the same model" from "any two reasonable players would pick the payoff-dominant cell", and nothing tests whether the framing matters. The title question (beat Nash *because* of shared identity) is not tested.
- **"Beating Nash" is often just picking the better equilibrium.** The baseline is the *worst* symmetric equilibrium, often a mixed one. In coordination and stag hunt the optimal cell is itself a Nash equilibrium, so scoring +1 means choosing the payoff-dominant focal point, which needs no reasoning about a copy. Only the prisoner's dilemma and public goods results show play that is not an equilibrium.
- **Independent mixing.** Joint payoff is computed from two independently stated distributions. Coordination can therefore only show up as both copies stating the same near-pure action.
- **Thin reporting.** Results are in figures with per-cell CIs not quoted in the text; 8–9 trials per team game; hosted and local models differ in backend and trial count, which the authors say confounds the comparison. Code is promised only on acceptance.

## Relevance
**Correction to the 3 Dec screening verdict.** The screening called it "copies beat Nash in dyads". That holds, but for coordination and stag hunt the "beat Nash" result is mostly picking the payoff-dominant equilibrium, not evidence of reasoning about a copy. The verdict ("No (same-model only)") stands.

**OQ4 (copies vs different models): no evidence.** Copies only, no cross-model arm.

**For the follow-up.** Two points carry over.
- **Matching is easy, splitting is hard.** Copies of one model converge on the same focal action and fail to take different roles. A Schelling wink is a matching problem (writer and monitor must pick the same signal), which is the easy kind.
- **Use a cross-model arm and a no-framing arm.** Without them, coordination between copies cannot be credited to kinship. The follow-up's design already has both; this paper shows what a benchmark looks like without them.

No code signal, no monitoring, no defence: no scoop.
