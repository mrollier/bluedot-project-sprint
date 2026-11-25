# When Chain of Thought is Necessary, Language Models Struggle to Evade Monitors
Scott Emmons, Erik Jenner, David K. Elson, Rif A. Saurous, Senthooran Rajamanoharan, Heng Chen, Irhum Shafkat, Rohin Shah (2025-07-07), arXiv preprint (Google DeepMind and Google). arXiv:2507.05246v1. https://arxiv.org/abs/2507.05246. No code link found in the text. PDF not saved here; read from arXiv HTML v1 (Sections 5.5, 5.6, 6.4, 7 and 9.1 in full; the rest skimmed).

## Summary
The paper argues that for runtime monitoring the property that matters is not whether a chain of thought (CoT) is faithful but whether it is monitorable. If a harmful task is hard enough that the model must reason step by step in text, the reasoning is exposed. The authors then stress-test this in three settings, giving the model increasing help to evade.

1. **Hide the topic (GPQA).** Gemini 2.0 Flash and 2.5 Pro answer science questions while trying to hide the subject from a monitor. Eight encoding instructions are tried, including ciphers, a "domain disguise", and three found by automated red-teaming. 59 questions, 20 samples each.
2. **Hide a side goal (multi-step agent environment).** Prompted attack strategies such as subtlety, code words and gaslighting the monitor.
3. **Reinforcement learning against the monitor.** Gemini 1.5 Flash is fine-tuned to factorise the k-th derivative of a polynomial without ever writing that derivative in expanded form. A Gemini 1.5 Flash monitor looks for the expanded form. Reward is ±4 for the answer and ∓2 for triggering the monitor.

The RL result is the part the earlier review flagged. Evasion was learned, and by a route the authors had not foreseen. The model writes a deliberately wrong intermediate polynomial that keeps the second and last coefficients correct. By Vieta's formulas those two coefficients (sum and product of the roots) are enough to recover the factors.

## Key numbers
- **RL training size (Section 7.3).** Policy gradient, 10,000 steps, batch 128, so 1,280,000 episodes over several days. Dataset: 3,013 problems, 768 held out.
- **Before and after (Section 7.4).** Correct answers 69.8 ± 1.7% → 94.4 ± 0.9%. Monitor triggered 81.8 ± 1.4% → 19.5 ± 1.4%. Correct and unflagged together 0.5 ± 0.3% → 74.9 ± 1.6%.
- **Two learned strategies.** "Factorise early" applies to the 50.9% of problems whose derivative has a zero root, and exploits the weak monitor. "Targeted mistakes" would fool even a perfect detector of the intermediate value. The two key coefficients determine the answer for 99.7% of test problems.
- **Curriculum effect (Section 7.5).** Training directly against a stronger symbolic monitor failed. The general strategy appeared only after training against the weak monitor first.
- **Prompted evasion (Sections 5.5, 6.4).** Baseline monitor recall is above 95%. Rot13 and substitution ciphers hurt accuracy and did not fool the monitor. The best red-teamed instruction fooled it at low accuracy cost only with the stronger actor. At about 1% false positives, the 2.5 Pro monitor has higher recall than 2.0 Flash against every attack.

## Critique
- **Necessity is assumed, not shown.** The authors do not test whether future harmful tasks will need visible reasoning.
- **Toy RL task.** One model, one maths task, one monitor that string-matches an expression. The learned trick depends on a quirk of the dataset (integer roots between −5 and 5).
- **Weak monitors by design.** Monitor prompts were barely tuned and never fine-tuned.
- **Not steganography in the strict sense.** The RL policy does not encode a message for a receiver. It reroutes its own computation around the watched value.
- **Many results are figures only.** The prompted-evasion sections give few exact numbers in the text.
- **Possibly overfit environment.** The authors report it was hard to find an agent task where CoT helped at all.

## Relevance
**A (ideas/A_code-stego).** No direct bearing on code signals, but one transferable warning. A defence that watches or removes a fixed, known feature invites the attacker to move the information to a place the defence does not touch, and optimisation finds places the designers did not list. Here that took about a million episodes, not a prompt. For A this means two things.
- A result against hand-written carriers is an upper bound on the defence. A should include at least one arm where the writer is told the exact rewrite and chooses its own hiding place, and should say clearly that a trained attacker is untested.
- The "targeted mistakes" trick is a channel in content, not in form. The code analogue is a signal in behaviour on rare inputs or in constants, which no behaviour-preserving rewrite can remove. A should name this as the layer its normaliser cannot reach.

The paper also supports A's choice of metric style: report task success and evasion together, since evasion that costs accuracy is not free.
