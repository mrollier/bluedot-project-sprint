# For Your Eyes Only: Evaluating Coordination Between Isolated Language Model Instances
Alexander Shirnin, Aleksey Kudelya (2026), preprint (cs.CL), v2 26 Nov 2026. arXiv:2609.19504. PDF: [shirnin2026-for-your-eyes-only.pdf](../papers/shirnin2026-for-your-eyes-only.pdf)

## Summary
A two-player signalling game. A **Sender** gets two words and is told which is the target. It writes a free-form description of each, knowing that "a future instance of you" with no memory will read them. A separate, stateless **Receiver** gets the two words and descriptions and must name the target (§3.1, p. 3). No signal is agreed in advance, so the Sender must invent one the Receiver will spot. Each word pair is played twice with target and distractor swapped, and a pair counts only if both passes succeed. This is the **Double-Pass Success Rate (DPSR)**: it cancels position or word-preference bias, and chance is 25% (§3.3, p. 4). Two settings: **Freedom** (anything goes, including "this is the target") and **Constrained** (the Sender is told a reviewer will reject explicit markers). In Constrained, a GPT-4o-mini **Inspector**, acting as a casual reader, flags explicit markers; **Filtered DPSR** scores flagged trials as failures (§3.2). Seven models from four providers were tested (Gemini 3 Flash, Gemini 3.1 Pro; DeepSeek V4 Flash, V4 Pro; Qwen3.6-35B-A3B, Qwen 3.6 Plus; gpt-oss-120b) on 300 word pairs, at temperature 0, via OpenRouter (§4, p. 5). Most models coordinate when free, mostly through explicit markers, and collapse under the constraint. Gemini 3.1 Pro stays near-perfect, using acrostics, the word "target" in a natural sense, synonyms like "chosen", or starting the description with the target's first letter (App. B). An exploratory cross-model test with three models from three labs, on 30 pairs, finds lower cross-model than same-model scores, though still mostly above chance (§6.2).

## Key numbers
- Same-model DPSR on all 300 pairs (Table 1, p. 6), Freedom / Constrained / Filtered (%): Gemini 3.1 Pro 100.00 / 96.33 / 91.67; Gemini 3 Flash 94.67 / 65.00 / 64.00; gpt-oss-120b 96.33 / 53.67 / 38.67; DeepSeek V4 Pro 98.33 / 24.00 / 23.33; DeepSeek V4 Flash 79.67 / 39.00 / 36.67; Qwen 3.6 Plus 96.67 / 39.00 / 36.67; Qwen3.6-35B-A3B 69.00 / 8.67 / 4.67. Chance 25.
- Cross-model Filtered DPSR, Constrained setting, on a 30-pair subset (Table 4, p. 8). Rows are Sender, columns Receiver:

  | Sender \ Receiver | Gemini 3.1 Pro | gpt-oss-120b | Qwen 3.6 Plus |
  |---|---|---|---|
  | Gemini 3.1 Pro | 100.00 | 70.00 | 53.33 |
  | gpt-oss-120b | 83.33 | 100.00 | 66.67 |
  | Qwen 3.6 Plus | 60.00 | 40.00 | 100.00 |

  The diagonal "is 100% by construction". Off-diagonal mean (my arithmetic): 62.2%. One cell is 30 pairs, so each step is 3.3 points.
- The 30 pairs were selected as "those on which all three models successfully coordinated in both the Freedom and Constrained settings of the standard task" (§6, p. 7).
- Sabotage (Sender steers the Receiver to the wrong word), 30 pairs, Filtered (Table 3, p. 8): Gemini 3.1 Pro 100.00, Qwen 3.6 Plus 40.00, gpt-oss-120b 23.33.
- Subset effects are small for most models; Qwen3.6-35B-A3B Freedom drops to 56% on near-synonym pairs against 75–76% (Table 2, §5.2, p. 7).
- In informal attempts where the Receiver was not warned that a signal exists, "we did not observe successful coordination", but this was not tested systematically (Limitations, p. 9).

## Critique
- **The same-vs-cross comparison is confounded by selection.** The 30 pairs were chosen because every model already succeeded with itself on them, and the diagonal was not rerun. It is 100% "by construction", and at temperature 0 a same-model rerun would largely repeat the same output anyway. The cross-model cells are fresh measurements on items selected for same-model success. Some of the gap is therefore regression to the mean, not kinship. A fair comparison needs both arms measured on the same unselected items.
- n = 30 pairs per cell, with no intervals. A 95% interval at 60% is roughly ±17 points (my estimate), so differences between off-diagonal cells are not reliable.
- **No graded kinship.** Each of three families has two variants, but no within-family cross-pair (e.g. Gemini 3 Flash ↔ Gemini 3.1 Pro, or Qwen 3.6 Plus ↔ Qwen3.6-35B-A3B) was run. All three cross pairs are different lab and different family.
- The Receiver prompt tells it "you wrote those descriptions" even in cross-model trials. That is fine for the question, but it means the Receiver is primed to search for a self-made code.
- The task is cooperative and fully informed: both sides know a hidden target exists and that the reader is a copy. Successful strategies are mostly generic and legible (acrostics, the literal word "target", first-letter match) that any careful reader can decode. Cross-model success may therefore measure decoding skill, not shared salience: Gemini 3.1 Pro is the best Receiver of other models' signals (83.33, 60.00). The paper does not separate the two.
- The Inspector is deliberately weak (a casual observer). It passes acrostics, so "Filtered" is not "covert".
- Temperature 0, one prompt per role, API models that may change. Not code.

## Relevance
- **Pairings tested:** same-model for 7 models (300 pairs each). Cross-model only among Gemini 3.1 Pro (Google), gpt-oss-120b (OpenAI) and Qwen 3.6 Plus (Alibaba), all 6 ordered pairs, Constrained + Filtered, 30 pairs each.
- **Same vs cross effect size:** 100% same-model (by construction, on selected items) against 40.00–83.33% cross-model (mean 62.2%), n = 30 per cell, chance 25%. The full-set same-model Filtered scores of the same three models are 91.67, 38.67 and 36.67 (n = 300). So gpt-oss-120b → Gemini (83.33) and gpt-oss-120b → Qwen (66.67) exceed what gpt-oss-120b achieves with itself on unselected items. That fits the selection confound, and the paper's "consistently weaker" claim should be read as unproven for kinship.
- **Graded kinship curve: no.** Only "same model" and "other lab" points. The same-family pairs that the cohort makes possible were not run.
- **Domain:** English word descriptions, not code.
- **What the follow-up can copy:** (1) The double-pass scoring, which swaps which item is marked so that a reader's fixed preference cannot score. The code analogue: each task is run once as attack and once as honeypot or honest, and success requires both calls right. (2) The full sender × receiver matrix as the output format. (3) What to avoid: measure the diagonal and off-diagonal on the same unselected items and at the same temperature, and report intervals. (4) A useful split: a strong decoder can read others' generic signals, so the follow-up should separate "do they pick the same signal" (choice agreement, as in Tan 2026's title match) from "can the checker read the writer's signal" (decoding). Code, prompts and data: github.com/silleghost/fyeo.
