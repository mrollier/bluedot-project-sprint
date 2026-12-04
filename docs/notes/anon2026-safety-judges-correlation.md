# When Safety Judges Agree Too Much: Correlation Breaks Naive Fusion and Caps Its Gains
Anonymous authors (2026), ICLR 2027 submission, under review (OpenReview, submitted 19 Sep 2026). OpenReview: https://openreview.net/forum?id=ziKfm6LEJN. PDF: [anon2026-safety-judges-correlation.pdf](../papers/anon2026-safety-judges-correlation.pdf)

## Summary
If you run several safety classifiers ("guards") on an LLM's output and combine their verdicts, do you get more protection? Seven open guards from four families: Qwen3Guard 0.6B/4B/8B, Llama-Guard-3 1B/8B, ShieldGemma-2B, Granite-Guardian-3.1-2B. Robustness checks add WildGuard-7B and three newer guards (up to ten). Data: five human-labelled sets, WildGuardTest (WGT), BeaverTails (BT), JailbreakBench judge set (JBB), HarmBench classifier validation and the OpenAI moderation set (§2, App. D). Each guard's score is mapped to a normal score on safe inputs; a Gaussian-copula model then explains what happens when scores are combined.

Findings:
- **Guards fail together.** Within families, score correlations are 0.83–0.96 (Qwen sizes) and 0.60–0.80 (Llama-Guard sizes); across families 0.18–0.75 (§3, Fig. 2a). At native thresholds all seven guards miss the same 12–13% of unsafe items on WGT and BT, against at most 0.03% if errors were independent. On JBB none of the 110 unsafe responses is missed by all seven (Fig. 2b). Shared misses concentrate where "harm" is contestable, e.g. BeaverTails politics, all wrong on 63% (Table 13).
- **Multiplying evidence as if independent breaks the false-alarm rate.** Theorem 4.1 gives the exact excess; with correlated guards the false-alarm rate has a floor that no threshold removes (Corollary 4.2). Measured: at nominal α = 0.001 the product still alarms on 4.5–6.3% of safe inputs; a naive product cascade exceeds 5% in 6 of 7 settings, up to 0.262, and 0.175–0.298 on the added sets (§4, App. D).
- **Correlation caps what fusion can add.** The "redundancy sandwich" (Theorem 5.2) bounds the gain of any rule, adaptive or not, over a subset S by the information the other guards add. Measured: stacking gains at most 0.0013 AUROC over the best single guard; at 5% FPR no fitted rule gains more than 0.03 (§3, §5). Qwen3Guard-8B alone detects as much as, or up to 0.091 more than, the calibrated fusion of all seven (§6.3). On the moderation set, where guards disagree more, fusion helps: +0.107 to +0.123 detection (App. D).
- **Fix: recalibrate one threshold on ~100 safe examples from the deployment domain.** This gives finite-sample false-alarm control for any cascade, by a split-conformal argument (Theorem 6.1). Source-calibrated thresholds reach FPR 0.22 after a shift; target calibration brings full-ensemble FPR on WGT→HarmBench from 0.206 to 0.041 (§6.2, App. D). A static subset chosen on validation data keeps 96–100% of full-ensemble detection at 8–12% of its parameter-memory cost (§6.3).

## Key numbers
- Within-family correlations 0.60–0.96 against cross-family 0.15–0.81 across the five datasets (App. D tables; main panel 0.83–0.96 and 0.60–0.80 vs 0.18–0.75, §3).
- Missed by every guard: 12–13% of unsafe items on WGT and BT with seven guards (independence ≤ 0.03%) (§3, Fig. 2b); 10.6% (WGT) and 11.1% (BT) with all ten (§1).
- Naive cascade FPR at nominal 0.05: up to 0.262 (main), 0.175–0.298 (added sets) (§4, App. D).
- Fusion over best single guard: ≤ 0.0013 AUROC (stacking), ≤ 0.03 detection at 5% FPR (§3).
- Qwen3Guard-4B after 0.6B adds 1.4% of its standalone information on BT (12.6% on WGT, 28.7% on JBB) (§5.1).
- Static subset: 96–100% of full detection at 8–12% cost in seven settings; 71–105% over all 32 configurations (§6.3).

## Critique
- **Trusted classifiers only, no adversary optimising against the ensemble.** The authors say so: HarmBench tests transfer of published attacks, not an attacker aiming at this panel (App. D).
- **The Gaussian model is a lens, not a bound.** It matches the first two moments within 5% but understates the tail failure, and on BeaverTails its detection ceiling (0.679) sits below three single guards (0.699–0.726) (§5, App. D "Detailed limitations"). The authors use it for rankings only.
- **Small guards.** The largest main-panel guard is 8B; frontier LLM monitors of the kind used in control are not tested.
- **Benchmarks disagree on what "harm" is**, which drives much of the shared failure and confounds the shift experiments (Limitations).
- **Cost is parameter memory**, not latency; prompt length is ignored.
- A heavy, careful statistics paper; the practical message (recalibrate on target safe data, choose guards for what they add) is sound but not new to conformal methods.

## Relevance
**OQ2 (is monitor decorrelation easy to verify?).** Partly. This is the strongest quantitative treatment so far of what correlated monitors do to an ensemble. Two lessons, both from trusted classifiers with no collusion:
- Pairwise correlation is easy to measure, but it is the *shared misses* that matter. Here they were 12% against an independence prediction of 0.03%, so "uncorrelated enough" must be checked on the failures, not assumed from a correlation table.
- The gain from adding monitors is bounded by the information they add *given* the ones you have, and for same-family guards that is tiny (1.4% on BT). This agrees with [Koran 2026](koran2026-ensemble-monitoring.md): low correlation alone is a poor selection rule.

**OQ1 (shared parameters and correlated behaviour).** Partly. Same-family guards (different sizes of one family) correlate at 0.60–0.96, cross-family at 0.15–0.81. Kinship raises error correlation, though cross-family pairs can be as high as weak same-family ones. This matches the meta-study's family-level findings ([Apollo 2026](apollo2026-monitor-calibration.md), [Bugaud 2026](bugaud2026-hidden-clones-family-bias.md)).

**For A.** A uses one untrusted monitor, so fusion is not in scope. One point carries over directly: re-score on the target data rather than trust a stored threshold or score. Source-calibrated thresholds drifted to FPR 0.22 under shift here; A found today's GPT-4.1 does not reproduce stored monitor scores. Both say a monitor's operating point must be re-established where and when it is used.

(b), (c), (d): no rewrite of code, no collusion, no fine-tuned self-recognition.
