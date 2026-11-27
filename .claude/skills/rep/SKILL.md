---
name: rep
description: The test, reflect, update loop for this BlueDot sprint repo. Use before starting any experiment, paid run or cheap test (to pick it, predict it and pre-register it), and again when it finishes (to score it, decide and log it). Also on "/rep", "next test", "log this".
---

# One rep: pick, predict, run, score, log

Course units 2/3 and 3/1, with habits from Steinhardt, Hughes & Perez and TurnTrout ([notes](../../../docs/course-readings.md)).
The user makes the research calls (what to test, credences, what a result means). Claude builds, checks and records.

**Explain it simply.** If we cannot explain it simply, we do not understand it well enough.
- Every test, result and log entry gets a version a newcomer could follow: one plain sentence without jargon.
- Add a picture where it helps: a before/after, a small diagram, a bar.
- If the plain sentence will not come, stop. Find out what is not yet understood before running or reporting anything.

## 0. Where are we

Start with two lines:
- **Crux:** the open assumption with the highest stakes and the most uncertainty. For project A, this is the assumptions table in `ideas/A_code-stego/proposal.md`.
- **Blocker:** if there is one, ask the user about it at once. Do not fill the wait with polish or side projects.

## 1. Pick

- State each candidate test in one plain sentence first.
- List candidate tests, each with the assumption it tests, its chance of failing `p`, and its hours `t`. Rank them by `ln(1/p) / t`, highest first.
- Use the cheapest rung that can answer: read or ask (minutes), then a small run (hours), then a full run (days).
- Before committing to a test, ask: would any outcome change what we do next? If not, drop it.
- The user picks.

## 2. Predict, before any data exists

- Get the user's credences first, with AskUserQuestion, before showing Claude's. Use the TurnTrout format:
  - exact definitions;
  - threshold ladders ("at least X" for several X);
  - sets of mutually exclusive outcomes that sum to 1;
  - stated exclusions.
- Add Claude's credences in a separate column. Never fill in the user's column.
- Write the decision rule: which result changes course, and to what.
- Estimate time and cost:
  - time one real unit first, then multiply by the full loop counts;
  - put the cost cap on the command line.
- Commit the pre-registration file (in the project folder) together with its analysis script, before the run. The commit time is the pre-registration.

## 3. Run

- Print a progress line per job. Save each job's result as it finishes, so the run can resume. Cache model responses on disk.
- Every output carries `stamp()` (git commit and rule version) from `experiments/a01_released_logs.py`. Commit the code before any run that counts, so the stamp has no `+dirty`.
- Read a few raw outputs by eye before trusting any aggregate number.

## 4. Score and decide

- Say what the result means in plain words, with a picture where it helps. When a result changes, update the log's Visuals tab (tab `t.yrrvqsemorng`).
- Score each prediction separately, with no total. For each miss, say why it was off: was the assumption wrong, or the test?
- The user makes the unit 3/1 call:
  - **confirms:** narrow down, or move to the next assumption;
  - **surprise:** widen, and check the test itself;
  - **inconclusive:** one slightly bigger test, then move on;
  - **dead end:** pivot if there is time, otherwise write it up.
- Before presenting a result, run one independent review. Give the reviewer agent the code and data, not the conclusion.

## 5. Log

- Add one entry to the project log, a Google Doc (id `13_6qPSB_9XNam1wDmrzxyoJhdVRIUQknoToYL5yTNVE`, tab `t.0`).
- Load the `google-workspace` skill before writing. Guard the write with the revision ID, and read the doc back afterwards.
- Put the entry at the top of the "Log" section, newest first: a Heading 3 date, then four bullets with the template's labels:
  - What I did (add hours spent against the estimate, if the user gives them)
  - What I expected vs what happened
  - What this changes about my thinking
  - What I will do next
- Keep it very concise:
  - one or two sentences per bullet;
  - first person, since it is the user's log;
  - numbers, not adjectives.
- Change the "Project summary" cell only when the project's question changes.
- Then update the assumptions table and the status line in `README.md`.
