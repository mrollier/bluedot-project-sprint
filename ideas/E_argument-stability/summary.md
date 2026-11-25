# E in one page: does a model judge's verdict survive one wrong sub-claim?

**Type:** research (small experiment) · **Status:** stopped on 25 November 2026 after three runs · **Cost:** $0 (a small model on a laptop) · **Grew out of:** [project D](../D_debate-graphs/extensions.md) · **Walk-through with charts:** [notebook 4](../../notebooks/04_argument_stability.ipynb)

## The result

- **The measuring instrument works on clear cases.** On made-up argument steps with known right answers, the model judge got 96% right.
- **On science explanations every statement counts.** For all 18 steps the judge accepted, any single wrong statement flips its verdict.
- **On student essays there is no result.** The judge could not make up its mind, twice. Asked whether a student's reasons establish their opinion, with every reason marked true, it said Yes 55% of the time.
- **So the number this project set out to find does not exist yet.** The evidence points at the question being a poor fit for opinion essays, more than at the judge being too weak.

![How often the judge says Yes, by the number of statements marked false](figures/yes_by_false.png)

## The question, and why it matters

In *debate*, two AIs argue and a weaker judge decides. Long arguments are checked one step at a time: a claim, and the few statements it rests on. That only works if arguments are *stable*: one mistake low down must not overturn the conclusion. Recent theory ([Li et al. 2026](../../docs/papers/li2026-sensitive-debate.md)) puts a number on this for each step and shows that the cost of a debate grows with it. The UK AISI lists a perturbation experiment of this kind among its [open problems](../../docs/papers/aisi2025-alignment-project-research-areas.md). I found no measurement of it on real argument steps.

**The question:** when a language model judges one step of a real argument, how many ways are there to flip its verdict by getting statements wrong?

## What was done

The judge is shown a claim and the two or three statements it rests on, each marked TRUE or FALSE as if checked. It answers Yes or No: does the argument still establish the claim? This is asked for every combination of TRUE and FALSE, several times.

| Run | Steps | What happened |
|---|---|---|
| 1. First test ([prereg.md](prereg.md)) | 20 science, 20 essay | Stopped by its own rule: essay answers were not repeatable. An [independent review](reviews/2026-11-25_codex-review.md) then found the design too weak to support a conclusion either way. |
| 2. Kill test ([prereg_e02.md](prereg_e02.md)) | 40 made-up, with known answers | Passed: 96% right, where a judge that ignores the claim cannot pass 75%. I had predicted a fail. Weak spots: counting ("at least two of three") and the order of the statements. |
| 3. Real steps again, faults removed ([prereg_e03.md](prereg_e03.md)) | 20 science, 20 essay, fresh | Science: readable, every accepted step at the maximum score. Essays: not repeatable again. Nine of ten predictions held. |

Predictions and stopping rules were written and committed before each run.

![The kill test: share of questions right by the wording of the claim](figures/kill_test.png)

## How to read it

- **The negative result held up twice.** The same judge is right on made-up steps, steady on science steps, and undecided on essay steps in both runs. That favours "the question does not fit opinion claims taken out of their essay" over "the judge is too weak".
- **The science result is the expected one.** Explanations built as "A and B, therefore C" are judged that way. Its use is as a check that the measure works on real text.
- **The review mattered.** It caught a wrong measure, a lopsided control and three overclaims in my first write-up. The corrections are recorded at the end of [prereg.md](prereg.md).

![With every statement true: Yes answers out of six, per step](figures/yes_at_all_true.png)

## What is weak about it

- **One small judge, one wording.** Qwen 3.5 with 9 billion parameters, answering in one word. A stronger judge has not been tried; the essay collection's licence stands in the way of sending its text to a hosted model.
- **Twenty steps per collection per run.** Enough to see that essays are unreadable, not enough for fine comparisons.
- **No answer key for real steps.** Nothing here says the judge is right about them.
- **In a real debate the debater chooses how to split a claim.** What matters may be whether a stable split *exists*, not how stable steps are as people happened to write them. The runs do not touch this, and it may be the strongest objection.

## What next

Nothing on this design: the rules fixed before the third run exclude another run. The natural next question is a different one: can a fragile step be rewritten into a stable one? That question should first go to someone who works on debate protocols ([README](README.md#open-question-for-an-expert)).
