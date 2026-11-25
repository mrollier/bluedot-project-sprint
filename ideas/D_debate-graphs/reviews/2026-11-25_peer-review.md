# Simulated peer review of the report

An independent review by a separate AI agent that did not see the author's conclusions. Archived as received. Applied on 25 Nov: findings 1 to 7, 9 to 14, and the wording part of finding 8. Finding 5's suggested 1,000-board check was run (`experiments/01b_crossing.py`). Not done: the extra exact games of finding 8 and the ball-core computation of finding 1 (the unsupported sentence was removed instead). Section and line references below are to the report as it was before those edits.

## The brief the reviewer was given

> Act as a critical peer-review panel for a short research write-up. If you have a Skill tool with the skill `academic-research-skills:academic-paper-reviewer` (or the command `academic-research-skills:ars-reviewer`), invoke it and follow its full-review mode; if it is not available, do the review yourself with five separate roles: a methodologist, a domain expert in probability on trees / statistical physics, an AI-safety researcher who knows the debate literature, a reader from the intended audience, and a devil's advocate.
> 
> The manuscript: ideas/D_debate-graphs/report.md
> 
> Context you need:
> - It is the write-up of a ~30-hour project in the BlueDot Technical AI Safety Project Sprint, not a journal submission. The course judges on clarity, relevance to the safety of advanced AI, and quality; negative results count. The expected shape is "why I chose this, what I tried and found, what I'd recommend pursuing next and why". Readers are technically literate course participants with no statistical-physics background.
> - Supporting material you may read to check claims: the pre-registration (ideas/D_debate-graphs/prereg.md), the notebooks (notebooks/01_basics_and_reproduction.ipynb, 02_hub_kill_test.ipynb, 03_uneven_trees.ipynb), the code (src/sprint/debate.py, experiments/*.py, tests/test_debate.py), the data (ideas/D_debate-graphs/data/*.json), and the reading notes for cited papers (docs/papers/*.md; the note for the paper being reproduced is docs/papers/heckett2026-local-factor-graph-debate.md).
> - Do not edit any file.
> 
> What I want from the review:
> 1. Is every claim in the report supported by what was actually done? Point to any overclaim, any place where a post hoc analysis is presented with more confidence than it deserves, and any statistical weakness (design, sample sizes, intervals, multiple comparisons, the handling of the pre-registered decision rules and the deviations from them).
> 2. Is the framing "confirmation, not discovery" right, too modest, or still too generous? Is anything presented as new that is not, or the reverse?
> 3. Is the AI-safety relevance section fair? Too thin, oversold, or missing an important connection or objection?
> 4. Are the recommended next steps well argued?
> 5. Clarity for the stated audience: jargon left unexplained, steps that are hard to follow, tables or sentences that mislead.
> 6. Anything a sceptical reader would attack first.
> 
> Output: a verdict in two sentences, then at most 15 findings ordered by severity. For each: where in the report (section and a short quote), what is wrong, and a concrete fix (a rewritten sentence where that is the fix). Mark each as major / minor. Do not pad with praise or with generic advice. If a concern would need new experiments, say what the cheapest adequate one is.

## The reviewer's report

## Verdict

The report's numbers match the data files and its deflationary core stands (the maximum degree is the wrong lens, and nothing here is a discovery), but several headline sentences say more than the data show: "fixed factor, rate unchanged", "follows the average", "published numbers are right", "accurate to within 10%". "Confirmation, not discovery" is right in substance, but it is the author's override of a pre-registered verdict of "Interesting", and the report should say so in the opening summary, not only in section 6.

## How the panel was run

- I invoked `academic-research-skills:academic-paper-reviewer` and followed the five-seat structure. The audience reader and the devil's advocate ran as separate agents with fresh context; I took the methodologist, tree-probability and debate-literature seats myself.
- I skipped the skill's interactive checkpoints and its contract and provenance artifacts.
- No file was edited. Every number below was re-derived from the JSON and npz files; the two separate seats' numbers that I use were re-checked.
- The safety citations (Buhl C4.6, Hilton 4.2.3, Brown-Cohen Def. 5.3, Khan A.8, Kenton 4.1, Li Table 16) and the Lyons theorem numbers match the reading notes. The 18 tests and the 2.6 to 23 range check out.

## Findings

**1. MAJOR. The registered verdict is not stated where the result is stated.**
- Where: short version, "So the project is a **confirmation, not a discovery**"; 3.3, "Predictions and decision rules were committed before any hub tree was simulated."
- Problem: by the committed rules the outcome was "Interesting". The ratio is above P2 in 12 of 12 cells, with the interval excluding P2 in 9, and the excess at r = 0 grows with budget (6.4%, 8.0%, 8.6%). The override is defensible, but its key justification in section 6 ("it beats them on both trees, slightly more on the tree without a hub") has no number in the report or the data.
- Fix: add to 3.3: "By the letter of those rules the result is 'interesting' (three triggers fired, section 6); I report it as a confirmation because each trigger has a mundane explanation."
- Cheapest support: evaluate `interval()` on ball cores at h = 4, 16, 52 on the existing 256 boards and report the optimal-to-ball ratio per tree. This takes minutes.

**2. MAJOR. "Rate unchanged" and "fixed factor" are argued, not measured.**
- Where: 3.3, "**The rate of improvement does not change.**"; short version, "one hub costs a fixed factor".
- Problem, from `02_hub.npz`:
  - The ratio rises at every budget. For r = 0 it goes 2.31 (h = 1), 3.49, 3.84, 3.92 (h = 64). The rise from h = 30 to 64 is significant for every r (r = 1: +3.3%, interval 2.2 to 4.5%).
  - Paired exponent difference, hub minus base, on budgets 32 to 64: −0.025, −0.044, −0.041 for r = 0, 1, 2, with all intervals excluding 0. On 8 to 64 it is about −0.06.
  - The no-hub curve is not a power law here: slopes per doubling are 0.80, 0.91, 0.97, 1.00.
  - 64 reveals cover at most three levels (a ball of radius 3 has 52 facts), so no long-run statement is testable.
- A stronger argument is available. At the root the oscillation is a sum over the claim's children, so for a hub at the claim O_hub(h) = min over j of [O_base(j) + O'(h − j)], with O' an independent copy. Hence the mean ratio is at most 2·O(h/2)/O(h). That gives 3.60, 3.90, 4.00 at h = 10, 30, 64, against measured 3.49, 3.84, 3.92.
- Consequence: the r = 0 row follows from the no-hub curve to within 3% with no hub simulation, and the ratio levels off exactly when the no-hub curve becomes a power law.
- Rewrite: "Up to budget 64 the factor is still creeping up (2 to 3% per doubling) and the hub trees' exponent is 0.03 to 0.04 lower. That the factor eventually levels off follows from an argument (a hub at the claim is two debates on half the budget each), not from these runs."

**3. MAJOR. The uneven-tree summary is mean-only and rests on one family.**
- Where: 3.5, "So unevenness, at a fixed average, does not hurt. If anything it helps"; short version, "uneven ones do 21 to 32% **better**".
- Problem:
  - 21 to 32% is spike-0.2 only. Binomial is 11 to 13%, with upper limits of 0.98 to 0.99 across four family-by-strength comparisons.
  - At σ = 0.35 the medians (which the prereg promised alongside means) give spike-0.2 at 0.77, 0.65, 0.63 of the even tree, so "no difference" depends on the statistic.
  - The mean interval of 0.74 to 1.27 cannot establish "behave alike".
  - Per-tree ratios at h = 64 run from 0.12 to 3.6. Five of 32 spike-0.2 trees are more than 1.5 times worse than the even tree.
  - The "help" is a mixture effect: 14 of 32 trees have 8 facts at distance two instead of 12.
  - For a safety guarantee the bad tail matters, not the mean.
- Rewrite: "Averaged over trees, uneven families are no worse (weak links) or 11 to 32% better (strong links). Individual trees range from 8 times better to 3.6 times worse than the even tree, depending on what sits next to the claim."

**4. MAJOR. "Follows average branching … Confirmed numerically" overstates.**
- Where: section 4, row 6; short version, "differ by a factor of about 200".
- Problem:
  - The 200 compares average branching 7 with 2.1, so it is not a same-maximum, same-average test. Its numerator is the regular-8 value the report itself calls unreliable.
  - At σ = 1 the measured exponents miss P1 by 0.2 to 0.26, and two same-average families differ: 0.64 (0.60 to 0.68) against 0.54 (0.52 to 0.56).
  - The design cannot separate average branching from local growth near the claim. Finding 3 says local growth is what matters.
  - P1 is the author's own heuristic (prereg: "the same argument with the offspring law"), not a theorem of Lyons. The Lyons notes say his results exclude Gaussian couplings, mixed signs and fields.
- Fix for the status cell: "Not the maximum: confirmed. Average branching: family means agree at σ = 0.35 only; P1 is my heuristic extension of Lyons and Heckett, not a published result."

**5. MAJOR. "Heckett's published numbers are right" is stronger than the test.**
- Where: section 4, row 2; 3.2, "Each gap is well inside the noise".
- Problem:
  - Two combined standard errors are ±10% at h = 1 and ±18% at h = 100, so a 6% bias cannot fail the criterion.
  - The seven budgets share boards, so they are one test, not seven.
  - The gap grows with budget, from 1.3% to 5.9%, and the larger budgets are where the hub results sit.
  - The independent 300-draw crossing sample is also low: 0.0929 ± 0.0028 against a published 0.0978 to 0.0987 at h = 26, about two of its own standard errors. This is not reported.
  - The reproduction checks numerics, not the AI-written proofs. The theorem bound is 0.34 at h = 64 against a measured 0.036, so it is not a sharp test either.
- Rewrite: "Consistent with the published numbers to within about 10%; a 5% systematic gap, growing with budget, shows in two independent samples and is unexplained."
- Cheapest check: 1,000 draws of `crossing_board`, to match his 1,000. A 6% gap would then be about 2.6 standard errors.

**6. MAJOR. The degree-aware bound's accuracy is over-generalised and selectively reported.**
- Where: section 5, "is accurate to within 10%"; section 4, "ranks the trees correctly"; 3.5, "Its one clear miss".
- Problem, from `04_near_claim.json`:
  - Only spike-0.2's rank correlation is quoted. Binomial is 0.69 to 0.77 (σ = 0.35) and 0.48 to 0.53 (σ = 1); spike-0.02 is 0.35 to 0.83.
  - Family means miss elsewhere: spike-0.02 is 0.138 predicted against 0.111 measured; regular-8 is 15.0 against 21.7, and 7.46 against 5.34 at σ = 1.
  - Only ratios were tested. In absolute terms the bound sits 2.3 to 3.3 times above the measured guarantee on the regular tree (0.400 against 0.143 at h = 16).
- Rewrite for section 5: "predicts the hub-to-no-hub ratio within 9% for one hub at σ = 0.35; it is 2 to 3 times loose in absolute terms and misses by 25 to 45% for families with a different average or strong links."

**7. MAJOR. The safety section is fair in tone but misses three objections.**
- Where: section 5, "One observation may be worth passing on."
- (a) In prover-estimator debate, stability must hold at "every node that might be visited", because the debate descends to a node. Worst case over nodes is adversarially necessary, and distance from the top claim buys nothing. In Heckett's model nature fixes the hub's position.
- (b) Per the Brown-Cohen note, instability costs completeness, not soundness. That is a different failure from "judge far from truth".
- (c) The safety-relevant case is the claim itself being a hub. That costs 3.9 times at degree 8, grows roughly as s^(1+γ), and real claims have a median of 19 dependencies, where the condition fails.
- Also, takeaway 1 is close to tautological at h ≤ 64, since the budget cannot reach beyond three steps.
- Fix: cut the observation or attach (a) and (b). Change takeaway 1 to "the costly case is a hub at or next to the claim, which is the realistic case".

**8. MAJOR. The headline describes the guarantee as if it were debate.**
- Where: short version, "costs a fixed factor in how much evidence is needed"; 3.4, "by a similar but slightly smaller factor".
- Problem:
  - Every main number is a ratio of an upper bound that sits 2.6 to 23 times above the actual error.
  - Game evidence is one round on large trees, where hubs at r ≥ 1 show nothing (1.01, 1.00, 1.00), and h ≤ 3 on 17 to 33 facts with r ≤ 1.
  - At σ = 1, r = 1, h = 3 the game ratio (1.22) exceeds the guarantee's (1.20), against "slightly smaller".
- Fix: say "the guarantee" in the short version, and add "no game evidence for hubs two or more steps away".
- Cheapest experiment: exact games at h = 2 on depth-3 trees (53 facts) with a hub at r = 2.

**9. MAJOR (clarity). The short version misleads a reader without the background.**
- Where: short version, "about 3.9 times worse … under 1% four steps away".
- Problem:
  - 3.9 is the error-ceiling ratio at h = 64. The evidence multiple is 4.1 to 4.4.
  - "Under 1%" is partly because 64 reveals barely reach four steps; the author's own rule says about 2% later.
  - The report never says that a smaller guarantee is better, what scale it is on (log-odds), or what σ is before "σ = 0.35 as before".
- Fix: add "The guarantee is a ceiling on the judge's error in log-odds; smaller is better", define σ in section 1, and label the factors "at 64 reveals".

**10. MINOR, but what a sceptic attacks first. The title question is a strawman.**
- Where: title, "Does one hub claim break AI debate?"; section 1, "Read literally…".
- Problem: the theorem is a sufficient condition, and Heckett's manuscript says a failed certificate "has not established nonlocality or nonconvergence".
- Fix: retitle to "…break the guarantee in Heckett's debate model?" and add that sentence to section 1.
- Novelty ledger, net:
  - Too generous: findings 4 and 5.
  - Too modest: P1 is the author's own heuristic, and the rule of thumb is, at the claim, a provable identity (finding 2).
  - Rule of thumb: state it as s^(1+γ), not s^1.9. It is tested at one σ and one hub size, and already misses at r = 4 (1.02 against 1.006).

**11. MINOR. Next steps.**
- "Stop simulating trees" is right.
- Step 3's "local quantity" already exists: it is P2 evaluated per tree. The open pieces are the infimal-convolution statement and the σ = 1 gap.
- Step 4 leans on "more rounds did not help", but rounds in Khan and Kenton are not reveals of verified facts, and the proposed experiment has no definition of link strength in text and no pass/fail rule. Cheapest adequate version: synthetic chains of length 1 to 4 with stated conditional probabilities, about 50 each, one model, judge shift compared with the Bayes shift, threshold fixed beforehand.
- The three registered anomalies are dropped without a sentence.
- Step 1 should send the author the crossing figure too.

**12. MINOR. Exponents.**
- Where: 3.5 header, "Exponent promised by the theorem"; section 6, "a floor on the decay rate".
- Problem: only one of the two registered windows is reported. On 8 to 32, spike-0.02 is 1.63 (1.51 to 1.76), below P1 = 1.79, so "floor" fails for local slopes.
- Fix: report both windows, rename the header "Minimum long-run exponent", and say local slopes drift from 0.8 to 1.0.

**13. MINOR. Provenance.**
- Where: section 6, "all decided before seeing results".
- Problem:
  - The prereg "Amendments" section was written at 22:10, after the results (22:01), and is uncommitted, so it is not yet "visible in the file's history".
  - `experiments/03_families.py` is untracked and its modification time is now 25 Nov 07:24.
  - The blind code review has no artifact in the repository.
- Fix: commit, and write "decided before the run; not independently verifiable".

**14. MINOR. Labels.**
- "Further links … Largest 7" sits beside "8 links"; say "children (7 children = 8 links)".
- "Extra reveals needed … times" should be "Reveals needed, hub ÷ no hub".
- One bound has four names: mean-routing, degree-aware, intermediate, "paper's formulas". Pick one.
- "(1.22 against 1.24)" does not say which is the game.
- "two- to fourfold" is 2.3 to 4.5.
- "boards", "ball-shaped" and "degree" are never defined.

Files: `ideas/D_debate-graphs/report.md`, `prereg.md` and `data/*.json|npz` in the same folder, and `docs/papers/browncohen2025-prover-estimator-debate.md`.
