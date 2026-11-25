# E, third run: real argument steps, measured properly

Written 25 November 2026, before the run, and committed with the script. Results are added below the line at the end.

## Why this run

The [first test](prereg.md) put real argument steps to a small model judge and was stopped by its own noise rule. An [independent review](reviews/2026-11-25_codex-review.md) then found design faults that would have spoiled the result anyway. The [kill test](prereg_e02.md) showed that the judge does read the claim on made-up steps with known answers, with two weaknesses: it miscounts, and it is swayed by the order of the statements.

This run repeats the first test's question with those faults removed. It is the last run on this judge with this wording.

**The question, unchanged:** when a model judges one step of a real argument, how many separate ways are there to flip its verdict by getting statements wrong? And does that differ between a science explanation and a student essay?

## What changed from the first test

| Fault found | Change |
|---|---|
| 17 of 20 science steps had two statements, 7 of 20 essay steps | 10 two-statement and 10 three-statement steps from each collection; every number is reported per size |
| The judge leans on the first statements | Every cell is asked in both statement orders, three times each: six answers per cell |
| Fragility counted single flips only | The main measure is fractional block sensitivity, the quantity the debate paper uses. It counts sets of statements too. Range: 0 to the number of statements |
| Rejected steps scored zero and pulled the mean down | Stability is reported for accepted steps only; rejected steps are counted apart |
| It was unclear what a true objection should mean | Essay steps with objections are left out; all statements are supports |
| The same steps would be reused | None of the 40 steps of the first test is used; each group is drawn with its own fixed seed |

Not changed: the wording of the question (the kill test checked the judge with exactly this wording), the judge (Qwen 3.5 9B on the laptop, thinking off, temperature 1), and the two collections.

40 steps, 240 cells, two orders, three repeats: 1,440 calls. The first test ran at 0.58 seconds per call on the same kind of question, so this should take 12 to 18 minutes.

## What is measured

- **Accepted:** with all statements marked true, more than half of the six answers are Yes.
- **Clear cell:** at least five of the six answers agree. This replaces "all three agree" from the first test.
- **Orders agree:** the majority in one order equals the majority in the other.
- **Block sensitivity** of a step, from its table of majority verdicts, starting from all-true. A cell where the six answers split evenly has no majority; it counts as a changed verdict, and the number of such cells is reported.

## Predictions

| Quantity | Science steps | Essay steps |
|---|---|---|
| Clear cells | 0.85 to 0.95 | 0.55 to 0.75 |
| Cells where the two orders agree | 0.90 or more | 0.70 to 0.85 |
| Steps accepted, of 20 | 15 to 18 | 8 to 13 |
| Block sensitivity, accepted two-statement steps | 1.7 to 2.0 | 1.0 to 1.7 |
| Block sensitivity, accepted three-statement steps | 2.0 to 3.0 | 1.0 to 2.0 |

I expect the essays to fail the noise bar again (about 70%). The kill test showed the judge can follow clear logic, so a second failure would point at the essay material and the question, not at the judge's basic ability.

## Rules for reading the result

1. **Noise, per collection.** If fewer than 0.80 of a collection's cells are clear, its stability numbers are not to be read.
2. **Too few accepted.** If fewer than 10 of a collection's 20 steps are accepted, its stability numbers are shown but no comparison is made.
3. **Contrast.** Only if both collections pass rules 1 and 2: a contrast is reported if the science mean exceeds the essay mean by at least 0.5 at both step sizes. With at most 10 steps per group it is called suggestive, nothing stronger.
4. **No further run on this design.** Whatever comes out, no rerun with other repeats, wordings or samples follows from this document.

## What this run cannot show

- **Whether a stable way of arguing the same claim exists.** In the debate protocol the debater chooses how to split a claim. This run measures steps as people wrote them.
- **Whether the judge is right.** There is no answer key for real steps. The kill test showed where this judge is unreliable (counting, order), and essay steps are the kind that need weighing.
- **Anything about another judge or another wording.**
- **That the science steps are a clean "all needed" control.** Some are not minimal; the review found examples.

---

## Result (25 November 2026, added after the run)

Everything above the line was committed before the run (commit `6daa9d5`). The run took 14.4 minutes for 1,440 calls, inside the estimate. Every answer was a Yes or a No. Summary file: [data/e03_summary_model_58aedb44.json](data/e03_summary_model_58aedb44.json).

| Quantity | Science, predicted | Science, measured | Essays, predicted | Essays, measured |
|---|---|---|---|---|
| Clear cells (bar: 0.80) | 0.85 to 0.95 | 0.91 | 0.55 to 0.75 | **0.68, below the bar** |
| Cells where the two orders agree | 0.90 or more | 0.92 | 0.70 to 0.85 | 0.78 |
| Steps accepted, of 20 | 15 to 18 | 18 | 8 to 13 | 10 |
| Block sensitivity, accepted two-statement steps | 1.7 to 2.0 | 2.0 (9 steps) | 1.0 to 1.7 | 1.6 (5 steps), not to be read |
| Block sensitivity, accepted three-statement steps | 2.0 to 3.0 | 3.0 (9 steps) | 1.0 to 2.0 | 2.4 (5 steps), not to be read |

Nine of ten predictions held. The miss is an essay number that the rules say not to read.

**By the rules:**

- **Science steps: readable.** Rule 1 and rule 2 pass.
- **Essay steps: not to be read.** Rule 1 fails again: only 68% of cells are clear. Rule 3 (contrast) therefore does not apply, and no contrast is claimed.
- **Rule 4: no further run on this design.**

**What the science steps show.** All 18 accepted steps came out with the highest possible block sensitivity: 2 for two statements, 3 for three. To this judge, every statement of every accepted science step is needed, and each can break the step on its own. With all statements true the judge said Yes 92% of the time; with one false, 12%; with two false, 1%.

One check on that, not planned beforehand: five of the 45 single-false cells in these steps were even splits (three Yes, three No), which the rules count as a changed verdict. Counted the other way, the means become 1.9 and 2.7 instead of 2.0 and 3.0. The conclusion does not move.

**Where the essay noise sits (not planned beforehand).** With all supports marked true, the judge said Yes 55% of the time, and only 55% of those cells were clear. That is the same 55% as in the first test, on fresh steps, with objections removed and both orders asked. With one support false: Yes 31%, clear 52%. With two false: Yes 8%, clear 85%. So the judge is undecided at the starting point itself: it cannot settle whether a student's reasons "establish" an opinion. It is not undecided about logic; the kill test and the science steps show that.

**What this settles, and what it does not.**

- The first test left two readings open: the judge is too weak, or the question does not fit essay claims. The kill test and this run favour the second. The same judge is repeatable and correct on made-up steps, repeatable on science steps, and undecided on essay steps twice.
- It does not show that essay arguments are fragile or stable. No number for them exists after three runs.
- It does not show that a stronger judge would also be undecided. That needs a stronger judge, and the essay licence stands in the way of sending the text to a hosted one.
- The science result is the expected one. Explanations built as "A and B, therefore C" are judged as "A and B, therefore C". Its use is as a check that the measure works on real text, and as one data point in the theory's own unit: on such steps nothing is gained from stability.
