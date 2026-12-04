# Ensemble Monitoring for AI Control: Diverse Signals Outweigh More Compute
Eugene Koran, Yejun Yun, Samantha Tetef, Benjamin Arnav, Pablo Bernabeu-Perez (2026), arXiv preprint (SPAR; Yale). arXiv:2605.15377 (v2, 18 May 2026). PDF: [koran2026-ensemble-monitoring.pdf](../papers/koran2026-ensemble-monitoring.pdf)

## Summary
Does averaging several trusted monitors beat one, and is it diversity or sheer number that helps? All 12 monitors share one base model, GPT-4.1-mini. Seven differ by prompt (a ControlArena baseline, high-recall, high-precision, extract-then-evaluate, compare-to-a-reference-solution, a code-only heuristic, an exploit finder, a trusted debate). Five are fine-tuned on 50–200 labelled examples, some with GPT-5 reasoning, some with scores only (App. C). Each gives a 0–10 suspicion score; an ensemble is the mean.

Data: ControlArena APPS, keeping only working honest solutions and working backdoors, with comments stripped. All backdoors by Claude-3.7-Sonnet-Thinking go to the test set (1,375 samples, 172 attacks); weaker attackers' backdoors are used for training and validation. A second test is BigCodeBench-Sabotage (BCB-S): 500 attacks and 500 honest edge-case samples, and 500 + 500 over all 11 backdoor types. The metric is pAUC at FPR ≤ 10%, normalised.

Findings:
- **Ensembles beat the best single monitor.** The top 3-monitor ensemble scores pAUC 0.816 against 0.723 for the baseline monitor, 0.762 for three samples of the baseline, and 0.769 for the median 3-monitor ensemble (Table 1). The 13% versus 5.5% relative gain over baseline is the "2.4×" of the title.
- **Small ensembles suffice.** The best ensemble per size rises steeply from k = 1 to 2, gains reliably up to k = 3 (bootstrap P(gain) 0.97), then flattens and declines after k = 7 (Tables 8–9).
- **Low correlation alone is a bad selection rule.** Choosing the three least correlated monitors gives 0.717, *below* the median ensemble (0.769). Weak monitors disagree because they are wrong. Only after dropping the bottom quartile does selecting for low correlation help (§5.4, App. G).
- **A fine-tuned monitor is in every top ensemble.** FT-Completions-Randint (trained on scores only, 0–2 for honest and 8–10 for backdoors) appears in 10 of the top 10 ensembles on APPS and on both BCB-S sets (Table 2).
- **Diversity versus a bigger model.** Five baseline samples (0.766) roughly match one GPT-4.1 call of similar cost (0.761); 94.6% of diverse 5-monitor ensembles beat it. GPT-5.1 with high reasoning (0.783) is not clearly beaten (§5.6).
- **Weakest base gains most.** With GPT-4.1-nano, ensembling the 8 prompted monitors lifts pAUC from 0.162 to 0.553 (§5.6).

## Key numbers
- APPS test: 1,375 samples, 172 attacks; BCB-S: 2 × (500 attack + 500 honest) (§4.1).
- pAUC: top ensemble 0.8160; baseline 0.7226; 3× baseline 0.7621; median 3-ensemble 0.7690; least-correlated 3-ensemble 0.717 (Table 1, §5.4).
- Recall at a 1% target FPR: baseline 50.00% (actual FPR 0.75%) against best 3-ensemble 81.98% (actual FPR 2.91%) (Table 5).
- Calibration gap (|target − actual FPR|), median: 5.45 pp for single monitors, 1.89 pp at k = 3 (Table 6).
- k = 3 captures 85.5% of the available gain (Table 9).

## Critique
- **Ensembles are ranked on the test set.** §3.2 says all subsets are ranked "by test set pAUC". The top-ensemble numbers in Table 1 are therefore optimistic, as the authors note for Fig. 4. The BCB-S transfer check is the honest test, and it holds there, but its numbers are only in figures.
- **The 1% headline compares unequal FPRs.** At the "1%" target the ensemble's realised FPR is 2.91% against the baseline's 0.75% (Table 5). Some of the 50% → 82% recall gain is simply a higher audit rate.
- **One base model, no adversary.** The authors say so (§6.3): no red team knows the ensemble, and a prompt injection aimed at GPT-4.1-mini would hit all 12 monitors. Cross-family ensembles are named as untested.
- **Integer scores.** A single monitor's 0–10 scale cannot hit 3%, 4% or 5% FPR (all give 12.2% for the baseline). Part of the ensemble's gain at fixed thresholds is finer thresholds, not new information; pAUC with interpolation softens but does not remove this.
- **Diversity measured on attacks only.** Correlation is computed on backdoored samples; nothing is said about correlation on honest code, which drives false positives.

## Relevance
**Correction to the 3 Dec line.** The screening said "low inter-monitor correlation predicts ensemble gain". The full text says the opposite for raw selection: picking the least correlated monitors does worse than random (0.717 against 0.769), and correlation helps only after a quality floor. That matches [Jha 2026](jha2026-decorrelation-not-complementarity.md), which re-analysed this paper's data.

**For A.** No collusion, no untrusted monitor and no rewrite. Two points carry over:
- *Sibling monitors of one base.* The fine-tuned GPT-4.1-mini variants add signal the prompted ones lack, on two datasets. That is weak, neighbouring evidence (trusted, detection only) that fine-tuned siblings of one base model do not simply repeat each other's errors. Against a colluder, though, what matters is whether siblings share the *self-recognition* that makes collusion work, and this paper does not touch that (OQ1, partly).
- *Correlation is an easy number but a misleading one.* On OQ2 (Clymer's "easily verified" decorrelation), this paper shows a pairwise correlation is cheap to compute and still picks bad ensembles unless quality is controlled. That is a caution on "easily", from a non-colluding setting (partly).
