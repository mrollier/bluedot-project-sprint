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
