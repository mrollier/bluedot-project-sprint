# 5 ways to improve CoT faithfulness
Caleb Biddulph (2024-10-05), LessWrong / Alignment Forum post. https://www.lesswrong.com/posts/TecsCZ7w8s4e2umm4/5-ways-to-improve-cot-faithfulness. Source: [biddulph2024-five-ways-cot-faithfulness.html](../papers/biddulph2024-five-ways-cot-faithfulness.html)

## Summary
A short proposal post, with no experiments. It sketches five training or design methods to stop a model hiding information (steganography) in its chain of thought:
1. **Incremental steering:** reward each step only for helping a frozen model that imitates human reasoning finish the task.
2. **Canonical paraphrasing:** a paraphraser that maps every text with the same meaning onto one fixed "canonical" text.
3. **Task decomposition:** split the task across many instances with small token budgets, ideally with paraphrased queries between them.
4. **Program-aided reasoning:** the model commits to a formal plan or program before it sees intermediate results.
5. **Large penalties for uninterpretable steps:** for example −100 per step that makes no sense, with total positive reward capped at 1.

Only method 2 bears on this project. The author splits text into "content" (meaning) and "noise" (word order, punctuation, formatting). An ordinary LLM paraphraser leaves some noise channels open. His example: if the paraphraser never turns "!" into ".", the model can still send one bit per step. A canonical paraphraser closes such channels, because all texts with the same meaning come out identical. He would train it so that, for any two texts x1 and x2 with the same meaning, CP(x1) = CP(x2). He states the limit himself: it "only prevents the model from exploiting low-level noise, not higher-level arbitrary choices". Footnote 1 gives the example: "10% of 50 is 5. 50 − 5 = 45" and "90% of 50 is 45" reach the same answer by different methods. "If the model is mostly indifferent between each method of solving the problem, it can use its choice between these methods as a signal."

## Key numbers
- None. The post has no experiments.
- The one quantitative design choice: −100 reward per uninterpretable step against a +1 cap per episode (method 5). It is illustrative, not tested.

## Critique
- **Proposal only.** None of the five methods is implemented or measured. The post says it was written before the author found related internal OpenAI notes by Kokotajlo.
- **The canonical paraphraser is defined but not built.** The training rule (each text should map to the other's paraphrase) is stated as a fixed-point condition. Nothing shows that training reaches it, or that "same meaning" can be judged well enough to train on.
- **It is still a model.** The canonical paraphraser is a trained LLM. So it has the problems of an LLM paraphraser: it may change meaning, and it is not checkable. A rule-based rewrite of code avoids both, because the program's behaviour can be tested.
- **Narrow setting.** It is about a model's own reasoning, not about messages between two copies or a monitor.

## Relevance
**The earliest statement found of canonicalisation as an anti-steganography defence, and of its limit.**
- **Novelty of A's rule (OQ6).** The idea of mapping all equivalent forms onto one canonical form was stated for text in October 2024, as an LLM trained to a fixed point. A's loop rule does the same for one code construct (`while` vs `for`), with no model and with behaviour checked by tests. The note supports the framing "a deterministic, checkable version of canonical paraphrasing". It does not show the idea is new.
- **Conceptual winks (OQ5).** Footnote 1 is the conceptual-wink limit in plain words: the choice between two solution methods is a signal that no canonicaliser of surface form removes. It is a worked example of an argument, not evidence. Pair it with `motwani2024` (the formal bound) and `roger2023` (1–2 bits left in "major choices").
- **What to cite.** The example of two ways to compute a 10% discount is a clean, citable illustration of a solution-choice wink. It has a direct code analogue: computing the same value by two different algorithms.
- **No evidence on OQ1–OQ4.**
