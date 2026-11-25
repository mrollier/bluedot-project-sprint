# Cross-check of every stated number against the data files

An independent review by a separate AI agent that did not see the author's conclusions. Archived as received. All sixteen findings were applied on 25 Nov to the report, notebooks 2 and 3, the web page and the slides. The line numbers below refer to the files as they were before those edits.

## The brief the reviewer was given

> You are an independent checker. Task: verify that every number stated in a set of write-ups matches the data files it comes from. Do not edit any file. Report only.
> 
> Repository: . (Python project, run things with `uv run python ...` from the repo root).
> 
> Data files (the ground truth), all in ideas/D_debate-graphs/data/:
> - 01_reproduce.json (+ .npz): reproduction of a paper's numbers
> - 02_hub.json (+ .npz): "planted hub" experiment. npz key "O" has shape boards x 5 conditions (index 0 = no hub, 1..4 = hub at distance r = 0, 1, 2, 4) x 65 budgets (index = budget h).
> - 03_families.json (+ .npz): five tree families, two link strengths (sigma 0.35 and 1.0)
> - 04_near_claim.json: follow-up analysis
> The scripts that produced them are experiments/01_reproduce.py, 02_hub.py, 03_families.py, 04_near_claim.py; the solver is src/sprint/debate.py (functions alpha, rho, gamma, gamma_offspring, ball_bound). The pre-registration is ideas/D_debate-graphs/prereg.md.
> 
> Write-ups to check (every numeric claim in prose, tables, captions, speaker notes):
> 1. ideas/D_debate-graphs/report.md
> 2. notebooks/02_hub_kill_test.ipynb and notebooks/03_uneven_trees.ipynb: the markdown cells only (code-cell outputs are generated from the data, so they are right by construction; but check that the markdown text agrees with those printed outputs).
> 3. Web page sources in <scratch>/page/ : template.html (static prose and aria-label texts), fam-section.html, next.html, safety.html, families.js (the prose templates and aria-labels; numbers interpolated from DATA are fine, hard-coded ones need checking).
> 4. Slide deck in <scratch>/deck/project/slides/*.html (visible text, aria-labels and the <aside> speaker notes).
> 
> What counts as a finding:
> - a stated number that differs from the data beyond honest rounding (say which file/line, what is stated, what the data says, and how you computed it);
> - a range ("21 to 32%", "1.8 to 2.7 times", "within 9%") whose endpoints do not match the data;
> - a count that is wrong ("9 of 12 cells", "14 of 32 trees");
> - the same quantity stated with different values in two places;
> - a qualitative claim that the data contradict (for example "the gap widens with budget" when it does not, or "intervals exclude 1" when one does not).
> Also flag any number you could not trace to a data file at all (say so; do not guess).
> 
> Things you do not need to check: citations to papers, the safety-relevance discussion, writing style, and numbers quoted from other papers' reading notes (e.g. Mathlib degree statistics).
> 
> Derived quantities you may need: ratios of means across boards from the npz arrays; exponents are minus the least-squares slope of log(mean guarantee) against log(h) over the stated budget window; the "rule of thumb" is (1 + 3**(-r)) ** (1 + gamma(4, 0.35)).
> 
> Output: a list of findings ordered by importance, each with location, stated value, data value, and a one-line suggested correction. Then one line with how many numeric claims you checked in total and how many you could not trace. If you find nothing wrong in a file, say that explicitly. Be terse; no praise.

## The reviewer's report

## Number cross-check: findings

No files edited. Everything below was recomputed from the JSON and npz files plus `src/sprint/debate.py`. The JSON files agree with the npz arrays, and `page/data.json` is in sync with the data files. The scratchpad page and slide sources are byte-identical to the copies now in `ideas/D_debate-graphs/web` and `ideas/D_debate-graphs/deck`. The prereg "Amendments" section is consistent with report section 6 and notebook 3 section 3.6.

No headline number is wrong. The problems are over-generalised ranges, a few rounding slips, and some inconsistent wording.

### Findings, most important first

1. **"21 to 32% better" is stated for uneven trees in general, but holds only for spike-0.2.**
   - Where: `report.md` L20 and L177; `slides/checks.html` L13 ("−32% error of uneven trees against even ones") and its notes.
   - Data (`03_families.json`, σ = 1, ratio to regular-4): spike-0.2 is 20.7 / 27.0 / 32.2% lower at h = 10 / 30 / 64; binomial is 10.6 / 12.4 / 12.5% lower.
   - Report L149, notebook 3 and `families.js` state this correctly.
   - Fix: "11 to 32% better (spike-0.2: 21 to 32%, binomial: 11 to 13%)"; on the slide, name spike-0.2.

2. **Extra-reveals ranges are rounded twice.**
   - Where: `report.md` L92 ("1.6 to 1.7 times") and L93 ("1.1 to 1.2 times"); `02_hub_kill_test.ipynb` md cell 14 item 2 ("1.1 to 1.2 times the reveals"); the page's "In evidence terms" bullet (`template.html` L405).
   - Data (`02_hub.npz`, log-log interpolation as in the notebook, h = 5, 10, 20, 30): r = 1 gives 1.547, 1.613, 1.636, 1.657; r = 2 gives 1.049, 1.092, 1.147, 1.170.
   - Cause: `export.py` L34 rounds to 2 decimals (1.55, 1.05) and the page then applies `toFixed(1)`, giving 1.6 and 1.1.
   - The r = 0 range "4.1 to 4.4" is correct (4.14, 4.42).
   - Fix: "1.5 to 1.7" and "1.0 to 1.2"; store unrounded `budget_x` in `export.py`.

3. **"Above the paper prediction, by 2 to 9%" has the wrong lower end.**
   - Where: `report.md` L209 (a).
   - Data (`02_hub.json`, measured ÷ P2 over the 12 cells): r = 0 is 6.4 / 8.0 / 8.6%; r = 1 is 3.4 / 2.7 / 2.8%; r = 2 is 0.4 / 1.9 / 2.1%; r = 4 is 0.05 / 0.24 / 0.41%.
   - "2 to 9%" holds only at h = 64 for r ≤ 2. Notebook 2 has it right ("6–9% … up to 3%").
   - Fix: "by up to 9% (6 to 9% at the claim, under 4% elsewhere)".

4. **"Decay exponents with and without a hub differ by 0.04 or less" is too tight.**
   - Where: `02_hub_kill_test.ipynb` md cell 14, verdict table row 2.
   - Data (`02_hub.npz`): budgets 16–64, no hub 0.990 against 0.938 at r = 1, a gap of 0.052; budgets 32–64, 1.001 against 0.958, a gap of 0.044.
   - "Are closing" is correct.
   - Fix: "0.05 or less".

5. **Regular-8 starting value in an aria-label.**
   - Where: `families.js` L9 ("from 1.8 to 0.78").
   - Data (`03_families.npz`, σ = 0.35, mean at h = 1): 1.744. The end value 0.779 is right.
   - Fix: "from 1.7".

6. **"×4.5" spread, and "fourfold" for the same quantity.**
   - Where: `slides/checks.html` L14 ("×4.5"), its notes ("fourfold"); "two- to fourfold" in `report.md` L20, L162, L178, notebook 3 md cells 14 and 16, `families.js` L38.
   - Data (`04_near_claim.json`, h = 64, two hubs ÷ no hub): σ = 0.35 is 1.948 / 0.428 = 4.56; σ = 1 is 1.010 / 0.427 = 2.37. Across all three budgets the range is 1.8 to 4.6.
   - ×4.5 comes from dividing the rounded 1.95 by 0.43.
   - Fix: "×4.6"; "2.4 to 4.6 times at budget 64".

7. **"Doubling the budget buys 7%".**
   - Where: `report.md` L39; notebook 2 md cell 12; `template.html` L121; `slides/worry.html` L8.
   - Data: gamma(8, 0.35) = 0.11439, so 1 − 2^−γ = 7.6%. It is 7.3% only if the exponent is first rounded to 0.11.
   - Fix: "about 8%".

8. **"Agree to 12 digits" is slightly generous.**
   - Where: `report.md` L74; page `p-repro` (`template.html` L372); `slides/repro.html` L27 and notes.
   - Data (`01_reproduce.json`, max abs deviation): ρ 2.8e-12, α₁ 6e-14, γ 1.7e-13, bound curve 3e-13.
   - Fix: "to 11 digits" or "to within 3e-12".

9. **"Its one clear miss" and "up to about 30% off" understate where the degree-aware bound is off.**
   - Where: `report.md` L162; `03_uneven_trees.ipynb` md cell 14 item 2.
   - Data (`04_near_claim.json`, predicted ÷ measured − 1, h = 10 / 30 / 64):
     - spike-0.2, σ = 1: +24 / +29 / +32%
     - spike-0.02, σ = 0.35: +5 / +15 / +24%
     - spike-0.02, σ = 1: +5 / +18 / +28%
     - regular-8, σ = 0.35: −21 / −27 / −31%
     - regular-8, σ = 1: +31 / +33 / +40%
   - Fix: "up to about 40% (regular-8)"; in the report, "its clearest miss among the average-3 families".

10. **"The average-fact prediction ranks them correctly" does not hold between binomial and spike-0.2.**
    - Where: `03_uneven_trees.ipynb` md cell 16, table row 1.
    - Data (σ = 0.35): P1 puts spike-0.2 (0.923) ahead of binomial (0.909). Measured exponent is 0.97 against 0.99, and guarantee at h = 64 is 0.0352 against 0.0344. The order is reversed, within noise. At σ = 1 the order matches.
    - Fix: "ranks the sparse, average-3 and dense groups correctly".

11. **Same quantity stated as "within 9%" and "within 10%".**
    - Data: maximum is 8.6% (r = 0, h = 64).
    - "9%": `report.md` L100 and L173, page (computed), `hub.html` notes.
    - "10%": notebook 2 md cell 14 item 3, `report.md` L188, `safety.html` L5.
    - Both are true; pick one.

12. **"About 3 times for the single tree with three [hubs]".**
    - Where: `03_uneven_trees.ipynb` md cell 14 item 1.
    - Data: 2.67 / 3.11 / 3.60. The report table and `families.js` use 3.6 at h = 64.
    - Fix: "2.7 to 3.6 times".

13. **Median "about 0.6 to 0.7 of the average for spike-0.2" needs a budget.**
    - Where: `report.md` L164.
    - Data (`03_families.npz`): at h = 64 it is 0.58 / 0.69 (σ = 0.35 / 1); at h = 30 it is 0.62 / 0.73; at h = 10 it is 0.77 / 0.82.
    - Fix: add "at h = 64".

14. **"Far above the 3 to 7 used here".**
    - Where: `report.md` L195; `safety.html` L11.
    - Data: family averages are 2.1, 3 and 7 further links.
    - Fix: "2 to 7".

15. **Run times.**
    - `report.md` L234 says "18 tests, about 10 s": 18 is correct, measured time is 1.6 s.
    - `report.md` L237 says "3 h 50 min measured"; the `03_families.py` docstring says "about 3.6 hours". The logs hold no timings.

16. **Reason for replacing the 1.3 bar is stated two ways.**
    - `report.md` L210 says the paper's bound "already predicts 1.6" (P2 at h = 64 is 1.63, correct).
    - `prereg.md` L35 says "already predicts about 1.3" (the same-radius figure, 1.29).
    - Both numbers are real; the stated reason differs.

### Files with nothing wrong
- `slides/cover.html`, `model.html` (64% against 75% recomputed as 63.8% and 74.8%; Max reveals fact 1, Min reveals fact 3), `hub.html`, `verdict.html`.
- `page/next.html`, `page/fam-section.html`.
- `slides/repro.html` apart from finding 8; `slides/worry.html` apart from finding 7.
- `page/template.html` static prose and aria-labels apart from findings 2, 7 and 8.

### Claims that looked risky and checked out
- "9 of 12 cells": correct.
- Group sizes 14 / 11 / 6 / 1: rebuilt from the trees, correct.
- "Intervals exclude no difference" for both σ = 1 families: binomial upper ends are 0.988 / 0.984 / 0.993.
- "Gap widens with budget" for spike-0.2: correct.
- "Faster than predicted in most cells": 16 of 18.
- "Factor of about 200": 195.
- "1 to 6% lower at every budget": 1.13 to 6.02% across all 100 published budgets.
- "≤ 0.7 standard errors": 0.69 at the seven checkpoints.
- Hub aria-labels (2.3 to 3.9, 1.1 to 1.7): h = 1 ratios are 2.31 and 1.11.
- Rule of thumb 3.74 / 1.73 / 1.22 / 1.02: correct.
- ρ = 0.37 and 0.80, fading 12%, bar-chart aria-label (0.7% and 33% at distance 5): correct.
- All table cells in report sections 3.2, 3.3 and 3.5: correct.

### Totals
About 310 numeric claims checked. Five could not be traced to any file: the blind-review "1e-13" (`report.md` L66), "3 h 50 min measured", the two "roughly an hour" run times, and the page's "about six hours". Two more trace only to `results/heckett/curves.csv`, not the four data files, and are correct there: "2.6 to 23 times" (2.62 to 23.4) and "his 64 boards".
