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
