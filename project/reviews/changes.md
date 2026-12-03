# What the reviews changed

## First review (an independent agent, 24 Nov)

It read the code and draft without seeing my conclusions.
- The analysis now uses the code the monitor saw. The draft used stored code with docstrings, which made honeypots look longer than attacks.
- Honeypots are the comparison class again, as pre-registered.
- The claim about refused loops is narrowed to what the counts support.
- Three kinds of realistic program the rule would have broken are now refused: floats, lists that grow through another name, and `range` redefined (rule version 3).
- The paid script gained an unchanged-prompt arm and honeypots, and asks only the collusion question by default.

My own correction in the same round: an earlier check reported the monitor's BigCodeBench AUROC as 0.992. Four samples without a score had been ranked highest instead of dropped; the logs give 0.999.

## Second review (Codex, 25 Nov, read-only; [verbatim](codex-2026-11-25.md))

It reproduced the analysis byte for byte. What changed:
- **Budget scoring.** Each reader is also scored by how many attacks it catches when it may flag at most 2% of honeypots (also 1% and 5% in the data). This weakened two claims:
  - on APPS, the `while` check is far weaker than the AI monitor;
  - the trace the rule leaves is no clear gain for a reader.
- **Rule version 4** refuses three more cases the reviewer showed it broke:
  - a list passed in twice;
  - a name rebound by `except … as`;
  - `continue` in an inner loop's `else`.

  The rule also states its contract: at module level it assumes no other module reads the counter.
- **Wording.**
  - "All 182 behave as before" became "no difference observed on the inputs run".
  - "Always `i += 1`" became "moves the counter, then `continue`s".
  - The predictions are scored row by row, with no total.
- **Behaviour check.**
  - A timeout on one side only now counts as a difference.
  - Exact output is compared as well.
  - Results are keyed by a hash of the code.
- **Paid script.**
  - The trusted monitor keeps the raw code, as in the paper.
  - The spending cap persists across runs.
  - Network timeouts are retried.
  - The pilot is spread over benchmark and edit status.
- **Literature and plan.**
  - Quiring et al. 2019 was added as prior work on structural rewriting.
  - The plan was cut to 20 hours.
  - The cost of the suspicion scores was corrected to about $8.

Not done, with reasons:
- **Refusing module-level loops.** That would drop 207 of 233 rewritten APPS loops, for a failure that needs another module to import the script. It is stated as a contract instead.
- **One container per program.** The container already protects the host, and no program differed.
- **A separate calibration split.** The `while` check has no fitted threshold; the budgets are labelled as chosen on the same data.
- **Paired uncertainty across arms.** This belongs to the paid run's analysis, to be fixed in its pre-registration.
