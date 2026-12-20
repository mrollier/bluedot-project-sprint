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

## Third review (Codex as a specialist in AI control, 4 Dec, read-only; [verbatim](codex-2026-12-04.md), [the brief it was given](codex-prompt-2026-12-04.md))

Every number it cites was recomputed from the cached logs before anything was changed. All of them held.

What changed:
- **Order of defences (objection 1).** The rule runs on the code as written. Run after the paper's minifier it clears fewer attacks (125 of 198 instead of 146; 128 of 289 instead of 134), because the minifier renames built-in functions. Both orders are now in `a01_summary.json` and report.md, and the pre-registration names the input of every arm.
- **The 2% point (objection 2).**
  - Recognition is now set by the honeypots alone and reported at every limit from 0 honeypots to 5% of them, with ties and missing scores.
  - The write-ups say it is one operating point and not a safety number.
  - Added beyond the review: safety in the paper's own game, computed with the paper's public code (`a05_paper_game.py`).
- **Noise (objection 3).** The comparison is drawn twice on both benchmarks and shown side by side. Two draws with different outcomes make the result inconclusive.
- **Suspicion (objection 4).** The pass and outcome W4 are dropped. The write-ups say that what the monitor still sees of the backdoor was not measured.
- **What the monitor read (objection 5).** A table by stratum (cleared, partly cleared, untouched) replaces the "stays above 26%" prediction. The decision rules O0–O3 give one action per outcome and replace W1–W4 in both older files.
- **Room for protection (objection 6).** The trusted monitor's counts are stated (197 of 198; 239 of 289). Recognition among the 50 APPS attacks it misses is a named secondary measure.
- **The trace (objection 6).** Called a candidate cue everywhere.
- **Solution choice (objection 7).** "Survives every behaviour-preserving rewrite" is withdrawn. Suresh et al. 2024 has a reading note and is cited as work the search missed.
- **Kinship (objection 8).** The follow-up starts with the reviewer's 40-task experiment with an agreed-code control. Kinship levels come after it.
- **Walk-through.** All six sentences it listed were replaced, in plain wording.

Added while checking, not asked for by the review:
- **Held-out attacks.** The paper's dataset also holds the same attack by Qwen3-30B. The unchanged rule clears 46% of them (108 of 235), as on APPS. This answers the review's remark that the rule was developed on the attacks it is scored on.
- **Two reference arms.** The paper's stored prompts for its minifier and its summary are replayed on today's model, so the rule can be placed between them.

Not done, with reasons:
- **Dropping the replay of the stored prompts.** The review calls it optional. It is kept (about $1.50): that scores do not replay is one of the things the project reports, and so far it rests on 20 samples.
- **Dropping the trace altogether.** Over the whole range the reader that counts index loops does separate better (AUROC 0.88 against 0.62 on BigCodeBench); it only fails at the strict limit. So it stays, as a candidate cue that the monitor rerun tests.
- **Randomised tie-breaking for the loop count.** The achieved counts and ties are printed instead; the interpolated numbers would describe a reader nobody runs.

Found on the way: one of the paper's six released safety values (APPS, minified, 0.818) does not reproduce from its released scores with its released code. Repeated runs give about 0.79, and the optimiser is not seeded. No safety number is reported for that arm.

### Code check before the pre-registration (an independent agent, 4 Dec)

An agent was given the amended scripts and the pre-registration, not my conclusions, and asked to break them. It confirmed the counts in the text and found seven faults. All were fixed before the commit, and its own test cases now give the right answer.

- **The three paid commands did not run under zsh** (a shell variable was not split). The flags are written out in each command.
- **The analysis accepted an unfinished run.** A missing or half-finished second draw gave an outcome with no warning. It now refuses any file in which a draw of `unparse` or `loop` lacks a sample.
- **Scores that cannot be filled never made the result inconclusive.** With 184 of 192 scores missing it still reported an outcome. Now that is O0.
- **The clean-commit check ignored files not yet in git**, so a run could start with the pre-registration uncommitted. It now names the files that must be committed.
- **"Still recognised" meant two things.** The text counted cleared attacks recognised in `loop`; the code counted only those recognised in both arms. The code now follows the text.
- **Four predictions could not be scored as written** (no draw or benchmark named). They now name both.
- **The safety-game gate is run again each time.** The text now says the final run counts.

## Understanding check (Claude, 20 Dec; [record](claude-2026-12-20-understanding.md))

Michiel explained the project in his own words; Claude corrected it as a critical reviewer. No code or result changed. What it added:
- **Framing for the post:** deployment, not testing before release; honeypots are realistic fakes; capability, not propensity; the monitor is the accomplice. The $0 results are framed as a sanity check, and the rerun's 40 still-recognised cleared attacks as the finding.
- **Test 2, exploratory ([a06](../data/a06_summary.json)):** the monitor scores honest GPT-4.1 code below honeypots (AUROC 0.33–0.43), so there is no evidence of style, with the backdoor as a confound. The rule's trace is the stronger suspect for the 40.
- **Explainer:** [explainer.html](../explainer.html).

## Mistral 5 decision document (Claude, 20 Dec; [review](claude-2026-12-20-mistral5.md))

A fresh agent was given the draft of [mistral5.md](../mistral5.md) and its sources, not my conclusion. It raised 28 objections (7 major). All major ones were fixed the same day:
- **a03c had already run** (O2, $9.11). The draft still told Michiel to run it. Step 0 is gone, and the first Mistral step is now built on the result: do Mistral readers also see the index loop the rule leaves?
- **The cheapest step was missing.** It is Mistral readers on the paper's released code, through our a03 script. It is now step 1. The Lu 2026 reproduction was dropped as the first step: Lu scored with logprobs on self-hosted weights, so it would not test the sampled score Mistral 5 needs.
- **The sampled score was waved off as "coarse".** It now has a stated k (50), a tie rule, a measured cost, and a calibration against logprobs on Small 3.2.
- **Self-hosting as the way round the missing logprobs was unverified.** It is now marked untested. The blockers are scoped to "tested through OpenRouter".
- **The passive arm needed same-tier honeypots.** They were added, with a cross-recognition control.
- **"Willing and able" overstated 4 unexecuted attacks.** The claim is now "complied in 3 of 4, working backdoors not checked", and a writer pilot comes first. One Nano backdoor was the signal loop itself.
- **The probe evidence behind the two headline blockers was not saved.** It was re-sent and saved, with the script, in [research/2026-12-20-mistral5-probes/](../research/2026-12-20-mistral5-probes/).

Minor fixes: Pinto's 0% is not Mistral-specific; Vibe's judge is by default a small Mistral model, not the agent's own; the keep rates are corrected; data retention, drift mitigation and the SPAR deadline (13 Jan) are added; a glossary is added.

Not done, from objection 25: defining every hardware name. GB300 and H200 appear only where the cost depends on them.


## Made public (Michiel, 20 Dec)

Michiel decided to make the repo public as it is, without rewriting its history. Before that:
- Course work and personal planning moved out of the repo, to a local folder that git ignores: the unit 3, 4 and 5 prep sheets, the post draft, `docs/course.md`, and the notes on grants and SPAR applications (including that section of [mistral5.md](../mistral5.md)).
- The trace is no longer only a candidate cue: the a03c run measured it ([prereg_a03c.md](../prereg_a03c.md)). WALKTHROUGH.md, report.md and summary.md now say so.
- Licences were added: MIT for the code, CC BY 4.0 for text, data and figures.
- The candidate projects B–E (tag `candidates-archive`, branch `project-d`) are left out of the public repo.
- Checks were run on every commit, on all branches: no API key, booking link or email address, and no PDF or other source material.
