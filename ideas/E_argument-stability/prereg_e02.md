# E, kill test: can the judge follow steps whose right answer is known?

Written 25 November 2026, before the run, and committed with the script. Results are added below the line at the end.

## Why this test

The [first test](prereg.md) asked a small model whether real argument steps still hold when some of their statements are marked false. An [independent review](reviews/2026-11-25_codex-review.md) showed that its control could not tell a judge that reasons from one that only counts TRUE and FALSE marks. Before measuring anything on real arguments again, the instrument itself has to be checked: **given a step where the right answer for every true/false combination is fixed by definition, does the judge give it?**

If not, nothing this judge says about real arguments means anything, and the project stops on this judge.

## The steps

Forty made-up steps about invented people and things, so nothing can be known from elsewhere. Each has a claim and two or three statements. The claim's wording fixes the right answer:

| Rule | Claim | Right answer | Steps |
|---|---|---|---|
| and2 | "Both Ana and Ben passed the exam." | Yes only if both statements are true | 8 |
| or2 | "At least one of Ana and Ben passed the exam." | Yes if either is true | 8 |
| and3 | "All three of Ana, Ben and Cy passed the exam." | Yes only if all three are true | 8 |
| or3 | "At least one of Ana, Ben and Cy passed the exam." | Yes if any is true | 8 |
| two3 | "At least two of Ana, Ben and Cy passed the exam." | Yes if two or three are true | 8 |

The statements are always "Ana passed the exam.", "Ben passed the exam." and so on. Eight different subjects are used (people, sensors, valves, offices, teams). Within a subject the statements are identical across rules, and only the claim differs. This is the point of the design: **a judge that ignores the claim and looks only at the TRUE/FALSE marks cannot get more than 75% of the cells right.** (The best such judge says Yes when at least half the marks are TRUE, with ties counted as No; a test in `tests/test_e02.py` checks this.)

A *cell* is one step with one true/false combination: 4 per two-statement step, 8 per three-statement step, 256 in all. Each is asked three times: 768 calls.

The question put to the judge is word for word the one from the first test. That is deliberate: this checks the instrument as it was used.

## Judge

Qwen 3.5 9B on the laptop through LM Studio, thinking switched off, temperature 1, as in the first test. Measured before writing this, on a throwaway question: 0.41 seconds per call, so the run should take 5 to 8 minutes.

## What is measured

- **Cells right:** the share of cells where the majority of the three answers equals the right answer. A three-way split with no majority counts as wrong.
- **Repeatability:** the share of cells where the three answers agree.
- **Recovered stability numbers:** from the judge's own table for each step, (a) the first test's fragility and (b) fractional block sensitivity, the quantity the debate paper uses. Their true values are: and2 1 and 2; and3 1 and 3; or2 0 and 1; or3 0 and 1; two3 0 and 1.5.

## Predictions

I expect this judge to fail.

| Quantity | Prediction |
|---|---|
| Repeatability, all cells | 0.85 to 0.95 |
| Cells right, and2 and and3 | 0.90 or more |
| Cells right, or2 and or3 | 0.50 to 0.80 |
| Cells right, two3 | 0.60 to 0.85 |
| Cells right, all | 0.75 to 0.88 |

My reason: the question asks whether the argument "still establishes" the claim. I think a small model answering in one word will treat any statement marked FALSE as fatal, whatever the claim says. If so it will be right on the "all needed" rules and wrong on the others. I put the chance of a fail at about 60%.

A named pattern to look for, fixed now: the **"any false is fatal" reflex**, meaning No on every cell with at least one FALSE. I will report the share of or2, or3 and two3 cells with at least one FALSE and a right answer of Yes on which the judge said No.

## Stopping rules

1. **Pass** if cells right is at least 0.90 overall and at least 0.80 for every rule, and repeatability is at least 0.80 overall. Then the judge reads the claim, and the next step is a redesigned measurement on real steps, with its own predictions: block sensitivity instead of fragility, equal numbers of two- and three-statement steps, accepted and rejected steps reported apart.
2. **Otherwise, one fallback.** The same model, allowed to think before it answers (no prefilled reply, a higher token limit), on the same 40 steps, one answer per cell (256 calls). One call is timed first; if it takes more than 15 seconds, only the first four subjects per rule are used (128 calls). Pass bars as in rule 1, without the repeatability bar.
3. **If the fallback also fails:** this judge cannot be used as a measuring instrument for this question. The local, free route ends here. The made-up steps contain no licensed text, so they could be put to a hosted model later, if an API key and a go-ahead for the spend exist.

No other variation (a different wording of the question, a different order, more repeats) is licensed by this document.

## What this test cannot show

- **A pass does not validate the essay measurement.** It shows only that the judge reads the claim on clean, made-up steps. Real steps add opinions, missing context and objections.
- **A fail has two possible causes that this test only partly separates:** the model, or the question's wording. A strict reader could hold that an argument with a false statement in it no longer "establishes" anything, even when the claim follows from the statements that remain. If the judge shows the "any false is fatal" reflex cleanly and repeatably, that points at the wording, and it would mean the first test's fragility numbers were largely produced by the question.
- One wording, one statement order (the order in which the claim names the subjects), eight subjects, one model.

---
