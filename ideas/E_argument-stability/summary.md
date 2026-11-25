# E in one page: how often is one wrong sub-claim enough to flip the verdict on an argument?

**Type:** research (small experiment) · **Base work:** Li, Xun, Chen, Brown-Cohen 2026, ["How to Have a Sensitive Debate"](../../docs/papers/li2026-sensitive-debate.md), and the UK AISI's [list of open problems](../../docs/papers/aisi2025-alignment-project-research-areas.md) · **Area:** scalable oversight (debate) · **Cost:** $0 for the first test (a model already on the laptop), under $50 in total · **Status:** first test run 25 Nov 2026; stopped by its own noise rule, one rerun with a stronger judge allowed ([result](prereg.md#result-of-the-first-run-25-november-2026-added-after-the-run)) · **Grew out of:** [project D](../D_debate-graphs/extensions.md)

**The question.** When a language model judges one step of an argument (a claim and the sub-claims offered for it), how often does getting a single sub-claim wrong flip its verdict? And does that depend on the kind of step?

**The goal, to keep in view.** A number that does not exist yet: how fragile real argument steps are, in the eyes of a model judge. Everything else is secondary.

**Why it matters.** Debate as a safety method only works if arguments are *stable*: a small error low down must not overturn the conclusion. The theory now measures stability by exactly this quantity, how many single mistakes can flip a step. The cost of checking an argument grows with it at every level. The safety-case sketch for debate needs this property and leaves its evidence box blank. The UK AISI's agenda expects that most real computations contain at least one fragile point, and lists an experiment on small perturbations as a question with no known prior work. Nobody has measured it.

- If most steps are fragile, debate is expensive on real arguments, and the "few fragile points" picture is wrong.
- If fragility is rare and predictable from the kind of step, a debate protocol can be told where to look.

**What I would do.**

1. Take real argument steps from two open collections:
   - science explanations in which every premise is needed for the conclusion (EntailmentBank);
   - student essays in which a claim rests on several separate supports and objections (Argument Annotated Essays).
2. Show a model judge one step at a time. Tell it which sub-claims have been checked and found true or false, and ask whether the claim stands. Do this for every true/false combination (a step with three sub-claims has eight).
3. Count, for each step, how many single flips change the verdict. Call the share of flips that do so the step's **fragility**: 0 means no single sub-claim matters, 1 means every one does.

**First cheap test (before 29 Nov, 672 model calls, $0).** 20 steps from each collection, one small model that runs on the laptop, each question asked three times. Three checks, with predictions and stopping rules fixed in [prereg.md](prereg.md) before running:

| Check | I expect | If not |
|---|---|---|
| The same question gets the same verdict on repeat | at least 9 times in 10 | the measurement is noise; stop |
| The "every premise needed" steps come out fragile | fragility near 1 | the judge is not reading the logic; stop |
| The essay steps differ from them, and from each other | clearly lower, with a spread | no story; stop or rethink |

**Result, 25 Nov.** The control passed; the essays failed the first check (the same question got the same answer three times in only 64% of cases). By the rule fixed beforehand the essay numbers are not to be read. Details in [prereg.md](prereg.md).

**Only if all three pass:** about 300 steps, two models, and one check on whole arguments: does flipping a sub-claim deep in a tree matter less than flipping one near the top? That is project D's finding, asked of a real judge.

**Deliberately left out.** Graded credences, the exact quantity from the theory paper (it needs a linear program), composing steps into whole-tree numbers, debaters, and anything to do with Heckett's model. Each is a way to get lost before the first number exists.

**What I expect, and what would change my mind.** I expect the result to be unsurprising in direction: logic-style steps fragile, essay-style steps much less so. The value would be in the sizes, and in whether the model judge behaves consistently at all. I would be surprised, and more interested, if essay steps turned out fragile, if the "every premise needed" steps did not, or if the two models disagreed about which steps are fragile.

**What is weak about it.**

- **It measures the judge and the argument together.** A fragile verdict may say more about the model than about the argument.
- **"Suppose this was found false" is artificial**, especially for essay claims, which are opinions. A verdict on an opinion is not a truth.
- **It is one ingredient of an oversight protocol, not a protocol.** The AISI question is worded about protocols.
- **In the protocol, the debater chooses how to split the claim, and wins only if a stable split exists.** Measuring arguments as people happened to write them gives a base rate, not an answer to whether stable versions exist. This may be the strongest objection; it is the first thing to ask an expert.
- **The essay data have no ground truth.** The experiment does not need one, but nothing here says whether the judge is *right*.
- **"No prior work" rests on one agent's searches on one day.**

**Why me, why now.** Flipping one element and watching how far the change travels is damage spreading; ranking elements by how much a flip matters is perturbation-based node importance. Both are from my PhD. The theory paper appeared in October 2026 and the data are open, so the first test fits in an afternoon.
