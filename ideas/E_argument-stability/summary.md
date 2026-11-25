# E in one page: how often is one wrong sub-claim enough to flip the verdict on an argument?

**Type:** research (small experiment) · **Base work:** Li, Xun, Chen, Brown-Cohen 2026, ["How to Have a Sensitive Debate"](../../docs/papers/li2026-sensitive-debate.md), and the UK AISI's [list of open problems](../../docs/papers/aisi2025-alignment-project-research-areas.md) · **Area:** scalable oversight (debate) · **Cost:** $0 for the first test (a model already on the laptop), under $50 in total · **Status:** three runs on 25 Nov 2026, no further run planned on this design. First test stopped by its own noise rule, then reviewed independently, which found the measure and the control weaker than this page first claimed ([result](prereg.md#result-of-the-first-run-25-november-2026-added-after-the-run), [review](reviews/2026-11-25_codex-review.md), [what changed](#after-the-independent-review-25-nov)) · **Grew out of:** [project D](../D_debate-graphs/extensions.md)

**The question.** When a language model judges one step of an argument (a claim and the sub-claims offered for it), how often does getting a single sub-claim wrong flip its verdict? And does that depend on the kind of step?

**The goal, to keep in view.** A number that does not exist yet: how fragile real argument steps are, in the eyes of a model judge. Everything else is secondary.

**Why it matters.** Debate as a safety method only works if arguments are *stable*: a small error low down must not overturn the conclusion. The theory now measures stability by a related quantity, fractional block sensitivity: roughly, how many separate sets of mistakes can each flip a step. The count of single flips used here is a simpler stand-in and only a lower limit on it. A step where no single mistake matters but two together do scores 0 here and is still unstable in the theory's sense. The cost of checking an argument grows with the theory's quantity at every level. The safety-case sketch for debate needs this property and leaves its evidence box blank. The UK AISI's agenda expects that most real computations contain at least one fragile point, and lists an experiment on small perturbations as a question with no known prior work. I have not found this measured on real argument steps. Neighbouring tests exist in language-model research (removing or corrupting premises and watching the answer); the [review](reviews/2026-11-25_codex-review.md) names three that I have not yet read.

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
| The same question gets the same verdict on repeat | in 85 to 95% of cases | below 80%: the measurement is noise; stop |
| The "every premise needed" steps come out fragile | fragility near 1 | the judge is not reading the logic; stop |
| The essay steps differ from them, and from each other | clearly lower, with a spread | no story; stop or rethink |

**Result, 25 Nov.** The control passed; the essays failed the first check (the same question got the same answer three times in only 64% of cases). By the rule fixed beforehand the essay numbers are not to be read. Details in [prereg.md](prereg.md).

## After the independent review (25 Nov)

A second AI system (Codex) audited the whole pipeline without seeing my conclusions ([its report](reviews/2026-11-25_codex-review.md)). It reproduced every headline number and confirmed that the stop was applied as written. It also found four things that change how the result should be read. I checked each against the call log and the code; all four hold.

1. **The measure is not the theory's.** Counting single flips gives a lower limit on the quantity the debate paper uses. Three essay steps in this run have one decisive statement and a pair of statements that is decisive together: one single flip, but two separate ways to break the step. A low score here therefore does not show that a step is stable.
2. **Fragility and acceptance are mixed up.** A step the judge rejects even when everything is marked true almost always scores 0, because there is no verdict left to lose (8 of 9 such essay steps, 3 of 3 science steps). Among accepted steps only, the science steps score 0.89 and the essay steps 0.68. Most of the apparent contrast (0.76 against 0.39) is a difference in how often the judge says Yes at all.
3. **The control is weaker than "every premise is needed".** The science proofs are not all minimal: in some sampled steps one statement nearly restates the conclusion or is not needed for it. And the sample is lopsided: 17 of 20 science steps have two statements, against 7 of 20 essay steps. A judge that never reads the text ("require both" for two statements, "always Yes" for three) would have passed every stopping rule with scores of 0.85 and 0.35.
4. **The question means different things for the two collections.** "Does the argument still establish the claim?" asks for proof in a science step and for a weighing of reasons in an essay step, and it does not say how a true objection should count.

**What followed, the same day.** Two more runs on the same local judge, each with predictions fixed first.

- **Kill test on made-up steps with known answers ([prereg_e02.md](prereg_e02.md)): passed.** Forty invented steps ("Both Ana and Ben passed", "At least one of...", "At least two of..."), identical statements, only the claim differing. The judge got 96% of cells right, where a judge that ignores the claim cannot pass 75%. I had predicted a fail. Two weaknesses showed: it miscounts on "at least two of three", and it leans on whichever statement comes first.
- **Real steps again, with the faults removed ([prereg_e03.md](prereg_e03.md)).** Equal step sizes, both statement orders, the theory's own measure, accepted steps only, no objections, fresh steps. Science steps: readable, and all 18 accepted steps scored the maximum (every statement needed, each able to break the step alone). Essay steps: too noisy to read, for the second time. With every support marked true the judge said Yes 55% of the time in both runs.

**Where this leaves the project.** There is still no number for how fragile essay arguments are. What exists is a checked instrument, an expected result on science steps, and a negative result that held up twice: this judge cannot decide whether a student's reasons "establish" an opinion, although it follows clear logic. That points at the question and the material more than at the judge. The rules exclude another run on this design. Going on would mean a different question, and the first candidate is the one for the expert below: not "how fragile is this step as written" but "can a fragile step be rewritten into a stable one".

**Only if all three pass:** about 300 steps, two models, and one check on whole arguments: does flipping a sub-claim deep in a tree matter less than flipping one near the top? That is project D's finding, asked of a real judge.

**Deliberately left out of the first test.** Graded credences, the exact quantity from the theory paper (leaving it out was a mistake; see the review section above), composing steps into whole-tree numbers, debaters, and anything to do with Heckett's model. Each is a way to get lost before the first number exists.

**What I expect, and what would change my mind.** I expect the result to be unsurprising in direction: logic-style steps fragile, essay-style steps much less so. The value would be in the sizes, and in whether the model judge behaves consistently at all. I would be surprised, and more interested, if essay steps turned out fragile, if the "every premise needed" steps did not, or if the two models disagreed about which steps are fragile.

**What is weak about it.**

- **It measures the judge and the argument together.** A fragile verdict may say more about the model than about the argument.
- **"Suppose this was found false" is artificial**, especially for essay claims, which are opinions. A verdict on an opinion is not a truth.
- **It is one ingredient of an oversight protocol, not a protocol.** The AISI question is worded about protocols.
- **In the protocol, the debater chooses how to split the claim, and wins only if a stable split exists.** Measuring arguments as people happened to write them gives a base rate, not an answer to whether stable versions exist. This may be the strongest objection; it is the first thing to ask an expert.
- **The essay data have no ground truth.** The experiment does not need one, but nothing here says whether the judge is *right*.
- **"No prior work" rests on one agent's searches on one day.**

**Why me, why now.** Flipping one element and watching how far the change travels is damage spreading; ranking elements by how much a flip matters is perturbation-based node importance. Both are from my PhD. The theory paper appeared in October 2026 and the data are open, so the first test fits in an afternoon.
