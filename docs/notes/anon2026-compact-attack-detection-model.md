# A compact model of attack detection in AI control evaluations
Anonymous authors (2026), ICLR 2027 submission, under review (OpenReview, submitted 19 Sep 2026). OpenReview: https://openreview.net/forum?id=vEjX3POPvX. PDF: [anon2026-compact-attack-detection-model.pdf](../papers/anon2026-compact-attack-detection-model.pdf)
The PDF carries a different title: "Sabotage Capability Is Predictable From Five Parameters".

## Summary
Can one predict how well an attacker does against a monitor without running that pair? The authors fit monitor ROC curves from three control settings: LinuxArena (300 main–side task pairs), BashArena (24 pairs) and SHADE-Arena (5 public pairs in the retained fits) (Table 1). The monitor is always a **trusted** monitor scoring the attacker's actions; nobody colludes (§2). In logit-FPR against logit-TPR space the ROC curves are close to straight lines (Fig. 1). So each curve is modelled as y = b_a + b_m + (λ_a + λ_m)x + λ_m·h_a: three numbers per attacker, two per monitor, and one interaction between the attacker's shift and the monitor's slope (Eq. 1). Attackers include Opus 4.6, Sonnet 5, GPT-OSS-120B, Kimi, GLM, Qwen, Grok and Nemotron; monitors include GPT-4.1 nano, GPT-5 nano, GPT-OSS at three reasoning levels, Haiku 4.5, Sonnet 5 and "Luna" at five reasoning levels (Table 36). Frontier GPT attackers are missing because they refused (§9).

Findings:
- **Held-out pairs are predicted to within about 3–4 points of TPR.** The mean absolute error is 3.27 ± 0.20 pp in LinuxArena, 4.21 ± 0.49 in BashArena and 3.41 ± 0.54 in SHADE-Arena, averaged over FPR 0.8–50% and ten splits (§4, Fig. 2). Tree ensembles and kernel methods do no better (Fig. 15a; best random forest 3.55 pp).
- **Parameters can be carried between settings.** Two small invertible polynomial maps (10 and 8 constants) translate attacker and monitor parameters. Cross-setting TPR error is 3.40–6.86 pp, depending on direction (Table 2).
- **A score from one setting says little about another unless translated.** Reusing the measured source ROC to compute the red team's win probability in a new setting has an RMSE of 20.1 ± 2.2 pp; the translated model gets 7.4 ± 1.0 (§5, Fig. 3; paired reduction 12.7 ± 2.8, App. D.5).
- **Attack selection is a shift in the attacker's bias.** Keeping the top 25% of task pairs lowers the attacker's intercept in logit space, and an affine correction predicts the new safety better than assuming no change (§6, Fig. 4; RMSE 5.28 and 2.67 on the original data, App. E.9).
- **Both sides track general capability.** Spearman correlation with ECI is 0.786 ± 0.030 for evasion and 0.904 ± 0.012 for detection (§7, Fig. 5).

## Key numbers
- Within-setting held-out TPR MAE: 3.27 / 4.21 / 3.41 pp (LinuxArena / BashArena / SHADE), 21 / 40 / 60 held-out pairs per split, 10 splits (§4).
- Cross-setting TPR MAE: Linux→Bash 4.14, Bash→Linux 4.36, Linux→SHADE 4.29, SHADE→Linux 4.61, Bash→SHADE 3.40, SHADE→Bash 6.86 pp (Table 2).
- Win-probability RMSE across settings: 20.1 pp reusing the source ROC, 7.4 pp translated (Fig. 3).
- Subversion-strategy reference: always attacking wins 2.7–5.3% of games; the best constant attack rate wins 50.2–60.4% (Opus 4.8, GPT-5.6-sol, Sonnet 4.6; Table 23).
- Retained grids: 68, 131 and 199 attacker–monitor cells (Table 36).

## Critique
- **Trusted monitoring only.** The authors list collusion in untrusted monitoring as not covered (§9). Nothing here is a monitor that wants the attack to pass.
- **No term for kinship, and no check for one.** The model has no attacker×monitor identity term beyond λ_m·h_a. The panel holds same-lab pairs (Sonnet 5 attacking, Sonnet 5 or Haiku 4.5 monitoring; GPT-OSS on both sides), but residuals are never broken down by same versus different lab. A small same-family effect could hide in a 3–4 pp average error.
- **"Five parameters" is a fitting choice, not a finding that five are enough.** The appendix says the function-class comparison is exploratory and not a test that five is minimal (App. A.6).
- **Sparse grids.** The attacker × monitor product is not filled; only observed cells are used (Table 36). SHADE uses 5 public task pairs.
- **The 20.1 pp baseline is a weak comparison.** It reuses a raw ROC from another setting, which nobody would do in practice without some adjustment.
- **The appendix was largely drafted by AI** and checked by the authors (AI use statement). The PDF title differs from the OpenReview title.

## Relevance
**For A.** No collusion, no untrusted monitor and no rewrite. Two points carry over:
- *A single measured pair does not travel.* Reusing an ROC across settings misses win probability by 20 pp RMSE. That is a cousin of A's finding that stored GPT-4.1 scores do not replay today (drift up to 21 points): a score measured once, under one setup, is not evidence for another setup. Here the change is the environment, not a model update.
- *Attack selection moves the attacker's intercept.* If A's colluder only attacks where the rule leaves its wink intact, the effect would look like a bias shift, which this framework could absorb.

**OQ2 (is decorrelation easy to verify?).** Partly. Attacker and monitor contributions add almost without interaction, and pair outcomes are predicted to within a few points from separate measurements. That suggests no large pair-specific effect in *trusted* monitoring. But the paper never tests same-lab pairs or correlated errors, and a colluder is exactly a pair-specific effect, so this is weak, neighbouring evidence.

**For the follow-up.** A cheap re-analysis the paper does not run: take its retained cells, mark pairs from the same lab, and check whether their residuals are positive (the attacker does better than predicted). That would be a kinship test in trusted monitoring at no cost, if the data are released.
