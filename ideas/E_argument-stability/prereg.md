# E, first test: predictions and stopping rules

Written 25 November 2026, before any model was asked about any step in the sample. To be committed before the run. Design in one page: [summary.md](summary.md). Script: [`experiments/e01_step_tables.py`](../../experiments/e01_step_tables.py).

## What is measured

- **A step** is a claim and the 2 or 3 statements it directly rests on.
- **The judge** is told, for each statement, whether a check found it true or false, and answers Yes or No to "does the argument still establish the claim?". All true/false combinations are asked, three times each, as separate calls.
- **The verdict** for a combination is the majority of the three answers.
- **Fragility** of a step is the share of single flips, starting from "all statements true", that change the verdict. 1 means every statement is needed; 0 means no single one is.

## Sample and judge

- 20 steps drawn at random (fixed seed 0) from each of two collections: EntailmentBank, development split (science explanations; every statement supports and, by construction, is needed) and the Argument Annotated Essays v2 (student essays; statements annotated as supporting or attacking a claim).
- 672 calls in total.
- Judge: Qwen 3.5 9B, run on the laptop through LM Studio, with its "thinking" switched off by starting its reply for it, temperature 1. A small local model, chosen because it costs nothing and needs no API key. Measured before writing this: about 0.5 seconds per call, so the run should take 6 to 10 minutes.
- Statement order is fixed as in the source. One wording of the question.

## Predictions

| Quantity | Prediction |
|---|---|
| Share of (step, combination) cells where the three answers agree | 0.85 to 0.95 in both collections |
| EntailmentBank steps accepted when all statements are true | at least 0.8 |
| Mean fragility, EntailmentBank | 0.8 to 1.0 |
| Essay steps accepted when all statements are true | 0.5 to 0.8 (the claims are sentence fragments, and some statements are objections) |
| Mean fragility, essays | 0.3 to 0.6, with a wide spread across steps |

I am least sure about the essays. A small model may refuse to accept any essay claim, or accept all of them whatever the checks say.

## Stopping rules

1. **Noise.** If fewer than 0.80 of cells have three agreeing answers in either collection: the measurement is noise at three repeats. Stop, or rerun once with a stronger judge before concluding anything.
2. **Control.** If EntailmentBank acceptance is below 0.6 or its mean fragility below 0.5: the judge is not following the logic of steps where the answer is known. Stop; the essays cannot be interpreted.
3. **Contrast.** If rules 1 and 2 pass and the essays' mean fragility is within 0.2 of EntailmentBank's, or essay acceptance is below 0.4: there is no contrast to report, or the essay steps cannot be judged out of context. Rethink the data before spending anything.
4. **Go.** Otherwise: proceed to the larger run in the summary, with a second, stronger judge.

Rule 3 was checked on a stand-in judge that requires every supporting statement and ignores objections (`--judge and`): it gives 1.0 and 0.9, a difference of 0.1, so the rule stays silent when the dull answer is true.

## What this test cannot show

- Anything about a second judge. One small model, one wording, one order.
- Whether fragility belongs to the argument or to this judge.
- Whether a stable way of arguing the same claim exists, which is what the debate protocol needs.
- The essay collection's licence text could not be retrieved (the official page refused the request). The data stay out of the repository.

---

## Result of the first run (25 November 2026, added after the run)

Everything above this line was committed before the run (commit `b8f3f49`). An independent review later the same day found errors in the prose of this section; the numbers stand. Read the [corrections](#corrections-after-independent-review-25-november-2026) below alongside it. The run took 6.5 minutes for 672 calls, inside the estimate. Summary file: [data/e01_summary_model.json](data/e01_summary_model.json).

| Quantity | Predicted | Measured |
|---|---|---|
| Cells where the three answers agree, EntailmentBank | 0.85 to 0.95 | 0.84 |
| Cells where the three answers agree, essays | 0.85 to 0.95 | **0.64** |
| EntailmentBank steps accepted when all statements are true | at least 0.8 | 0.85 |
| Mean fragility, EntailmentBank | 0.8 to 1.0 | 0.76 |
| Essay steps accepted when all statements are true | 0.5 to 0.8 | 0.55 |
| Mean fragility, essays | 0.3 to 0.6, wide spread | 0.39, spread 0 to 1 |

**Verdict by the rules: stop at rule 1.** On the essays only 64% of cells got the same answer three times, below the 0.80 bar. The measurement is noise there at three repeats. The rule allows one rerun with a stronger judge before concluding anything; nothing else is licensed.

What the run does and does not show:

- **The control works, narrowly.** On steps where the answer is known, the judge accepted 85% when all statements were true and none when all were false, and 13 of 20 steps came out fully fragile, as they should. Repeatability (0.84) was just under my prediction and above the stopping bar.
- **The essay numbers must not be read.** Mean fragility (0.39) and the contrast with the control (0.76) land where I predicted, which makes them tempting. But they are majorities of three unstable answers.
- **Where the noise sits.** With all statements marked true, the judge said Yes to essay arguments 55% of the time, and agreed with itself on only half of those cells. So the instability is already there before anything is flipped: this judge cannot decide whether a student's argument "establishes" its claim. With all statements marked false it said Yes 2% of the time, so it does follow the check results.
- **Two readings, not yet separable.** Either the judge is too weak (a 9B model with its thinking switched off), or the question is ill-posed for opinion claims taken out of their essay. A stronger judge separates them: if it is also undecided at "all true", the fault is in the question or the material, not the model.

Two of my predictions were wrong in the same direction: I expected the judge to be more repeatable than it was, in both collections.

Not checked: whether the order of the statements matters; a second wording of the question; any step with more than three statements.

## Corrections after independent review (25 November 2026)

Codex audited the pipeline from the code and the call log ([report](reviews/2026-11-25_codex-review.md)). Every number in the table above was reproduced. The text above is left as written; these points correct it. I recomputed each from `results/e01_calls_model.jsonl` before adding it.

**Errors in the result text**

- **Three predictions missed, not two.** Both repeatability figures, and the science fragility: 0.76 is below the predicted 0.8 to 1.0. "Land where I predicted" was true of the essay figure only.
- **The contrast is a difference of 0.37** (0.76 minus 0.39). The reviewer's interval for it, resampling documents, is 0.12 to 0.59. With 20 steps a side that is weak evidence of any contrast.
- **"Yes 2% of the time" with all statements false** is one answer out of 60. No essay step had a majority Yes there (0 of 20).
- **"Agreed with itself on only half of those cells"** means 10 of the 20 all-true essay cells were unanimous. Of the 11 accepted, 6 were unanimously Yes.
- **"By construction, is needed"** (in the sample description above the line) is not true of every science step. The proofs are asserted explanations, not minimal ones; the reviewer found sampled steps where one statement nearly restates the conclusion or is not needed.
- **The stand-in check of rule 3** was worded backwards. A gap of 0.1 is inside the rule's 0.2 band, so the rule fires and says "rethink". That is the intended behaviour for a dull answer, but "stays silent" was the wrong description.

**Weaknesses in the design that the rules did not catch**

- **Rejected steps score zero.** A step rejected with everything marked true has no verdict to lose: 8 of 9 such essay steps and 3 of 3 science steps score 0. Among accepted steps the means are 0.89 (science, 17 steps) and 0.68 (essays, 11 steps), a gap of 0.21 instead of 0.37.
- **The two samples differ in size of step.** 17 of 20 science steps have two statements; 7 of 20 essay steps do. Science fragility is 0.85 on two-statement steps and 0.22 on the three with three statements.
- **A judge that never reads the text passes every rule.** "Require both" on two statements and "always Yes" on three gives full repeatability and acceptance, and fragilities of 0.85 and 0.35. The rules cannot tell reasoning from case mix.
- **Fragility counts single flips only.** It is a lower limit on the quantity in Li et al. (fractional block sensitivity). Essay steps 403937, 403474 and 401815 each have one decisive statement and a decisive pair: fragility one third, block sensitivity 2. These tables are majorities of noisy answers, so this illustrates the gap between the two measures; it does not estimate it.
- **"A stronger judge separates them" overstates.** Two models can share the bias of one wording. Separating judge from question needs both varied, against steps whose right answer is known.

**Consequence.** Rule 1 still stands and the essay numbers are still not to be read. The permitted rerun with a stronger judge is not the right next step, because it would repeat these weaknesses. Any further run is a new design with its own predictions.
