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

## Result (25 November 2026, added after the run)

Everything above the line was committed before the run (commit `ace04c0`). The run took 7.1 minutes for 768 calls, inside the estimate. Every answer was a Yes or a No. Summary file: [data/e02_summary_model_58aedb44.json](data/e02_summary_model_58aedb44.json).

**Verdict by the rules: pass.** I predicted a fail, and was wrong.

| Quantity | Predicted | Measured | Pass bar |
|---|---|---|---|
| Repeatability, all cells | 0.85 to 0.95 | 0.93 | 0.80 |
| Cells right, and2 / and3 | 0.90 or more | 1.00 / 1.00 | 0.80 each |
| Cells right, or2 / or3 | 0.50 to 0.80 | **1.00 / 1.00** | 0.80 each |
| Cells right, two3 | 0.60 to 0.85 | 0.84 | 0.80 |
| Cells right, all | 0.75 to 0.88 | **0.96** | 0.90 |

Two of five predictions missed, both because the judge did better than I expected. A judge that ignores the claim cannot exceed 0.75.

What the run shows:

- **The judge reads the claim.** With identical statements and identical TRUE/FALSE marks it answered differently for "both" and for "at least one", and got all 192 of those cells right.
- **There is no "any false is fatal" reflex.** Of the 88 cells with a FALSE in them where Yes was still right, the judge answered No on none. The question's wording does not push it towards requiring every statement. So the first test's high fragility on the science steps was not produced by the wording alone.
- **The stability numbers come back right where the table is right:** fragility and block sensitivity equal their true values for all 32 "all needed" and "any one enough" steps.

What it shows against the judge:

- **Counting is its weak point, and the pass on "two of three" is thin.** That rule's 0.84 is carried by the easy cells. On the 24 cells where exactly one statement is true (right answer: No), 42% of the 72 single answers were a wrong Yes. Only 2 of the 8 "two of three" steps had a fully right table, and the recovered block sensitivity was 1.1 against a true 1.5.
- **Position matters.** A lone true statement in first or second place drew a wrong Yes in 14 and 13 of 24 answers; in last place, 3 of 24. This was not a planned analysis; I looked because the errors were concentrated. It means statement order has to be controlled in any further run.

What this does not show: that the judge can be trusted on real steps. Real arguments from essays weigh several reasons, which is closer to "two of three" than to "both", and that is exactly where this judge is unreliable.

**Next, by rule 1:** a redesigned measurement on real steps with its own predictions, [prereg_e03.md](prereg_e03.md).
