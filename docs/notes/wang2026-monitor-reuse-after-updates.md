# Evaluating Monitor Reuse After Language-Model Updates: Ranking Targets and Audit Evidence
Dan Wang (Dunhuang Academy) (2026), ICLR 2027 submission, withdrawn (OpenReview, submitted 20 Aug 2026; the author is named only in the OpenReview record, the PDF is anonymous). OpenReview: https://openreview.net/forum?id=6KuYw7arVs. PDF: [wang2026-monitor-reuse-after-updates.pdf](../papers/wang2026-monitor-reuse-after-updates.pdf)

## Summary
After a model update, should a monitor fitted on the old model be kept or refitted? The "monitor" here is not a safety monitor. It is a logistic-regression or hidden-state probe that predicts whether the model gives *different* final answers to a maths problem and an intended answer-preserving rewrite of it (GSM-Plus and InvariantBench, 1,230 held-out template groups; §2.1). Two open model families are studied, each with a training-stage change and a smaller within-stage revision: OLMo-3 7B Think (DPO → final RLVR; RLVR step 25 → 50) and Tülu 8B (DPO → GRPO step 1920; GRPO step 1840 → 1880).

The paper argues that three measurements each mislead when read alone:
- **Absolute quality depends on the ranking target.** Pooled AUROC rewards knowing which benchmark an item comes from. In Tülu, a predictor that only knows the benchmark reaches pooled AUROC .684 and exactly .5 within each benchmark. The best hidden-state probe has within-benchmark (macro) AUROC .701 and is still .0735 higher pooled (Table 3).
- **Comparisons between updates can flip sign.** On fixed OLMo predictions, the refitting advantage of the big update minus that of the revision is −.0099 pooled and +.0186 macro (Table 5). Resampling leaves the sign unresolved (pooled 95% interval [−.0858, .0627]), and Tülu does not reproduce the flip (§3.2).
- **Small audits mostly cannot certify reuse.** The reused Tülu probe keeps macro AUROC .689 against .723 after refitting, but 50-group audits approve reuse in at most 24% of samples (Table 6, §5.1). With 25 groups the OLMo audit returns no bound at all, so its "zero errors" are default distrust (§3.3).

## Key numbers
- Tülu, 1,196 common test pairs: benchmark-only .684 pooled / .500 macro; source-own hidden-state probe .774 / .701; reused at target .689 vs refitted .723 macro (Table 3).
- OLMo macro AUROC: original monitor .530 at the DPO source; .546 reused at final RLVR vs .583 refitted (Table 4). The original pre-registered diagnostic criteria were all unmet (§2.1).
- Update contrast on fixed OLMo predictions: −.0099 pooled, +.0186 macro (Table 5).
- Tülu audits at budget 50: approvals of the hidden-state probe 0–8 of 200 with subdivisions, 2–47 of 200 without; fit 0 (reference .566) gets 2 false approvals (Table 6).

## Critique
- **The "monitor" barely monitors.** Within each benchmark the original monitors are near chance (OLMo .530, Tülu .508). The decision being studied is reuse of a weak probe, so most of the paper is about evaluation bookkeeping.
- **Post hoc.** The OLMo study's pre-registered criteria failed; the macro scheme, the Tülu extension and the audits were added afterwards (§2.1, §5.2). The authors treat the sign flip as a worked example, which is fair.
- **Updates are not matched in size.** The big OLMo update moves the features 13.6× and 39.2× as far as the revision (§5.2).
- **Small, open models only, two maths benchmarks**, and the label is answer disagreement, not correctness. The full generation and fitting code is not released (Reproducibility statement).
- **Dense and hard to read.** Many numbers carry unusual qualifiers; the main claims are modest.

## Relevance
**For A: background only.** The question sounds like A's monitor-drift finding but is a different object.
- A found that today's GPT-4.1, given the base paper's prompts, does not reproduce the stored monitor scores (drift up to 21 points on borderline code). That is an *LLM judge* changing under a silent provider update. This paper is about a *fitted probe* that predicts a model's behaviour, refitted after a *known* checkpoint change in open models.
- One transferable point: a reused monitor can keep most of its ranking (here .689 against .723) while a small labelled audit still cannot certify it. For A, re-scoring the released logs is the analogue of refitting, and the advice to report ranking quality under a stated target and the uncertainty of a small audit applies to any claim that "old scores still hold".
- The "answer-preserving rewrite" in this paper rewrites the maths *question*, not code, and measures whether the model's answer flips. It says nothing about rewriting as a defence.

No open question is addressed. No collusion, no untrusted monitor, no code.
