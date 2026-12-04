# Monitorability Is Not Portability: When Can Runtime Monitors Be Reused?
Anonymous authors (2026), ICLR 2027 submission, under review (OpenReview, submitted 19 Sep 2026). OpenReview: https://openreview.net/forum?id=y0qbjNRQLW. PDF: [anon2026-monitorability-not-portability.pdf](../papers/anon2026-monitorability-not-portability.pdf)

## Summary
When an agent's base model, tools or environment change, does a monitor validated on the old setup still work? The paper splits the question in three (§2):
- **Monitorability:** can *some* monitor trained on the new target separate harmful from clean episodes?
- **Portability:** does the *old* monitor's ranking survive on the target?
- **Actionability:** does its alarm fire before the harm happens?

The monitor is not an LLM. It is a small learned model ("SEQ") over value-blind trace features: tool or event type, errors, retries, step position, verifier flags (§2, App. A.2). The agents are GPT-4.1 mini, GPT-4.1 and GPT-5.5, in three tool-use environments: ToolSandbox (a public benchmark), and FIN and HarnessAudit (the authors' own). Harm labels come from deterministic evaluators. The GPT-5.5 study has 1,532 episodes.

Findings:
- **The target stays monitorable while the old monitor fails to transfer.** HarnessAudit is learnable in-domain for all three agents (AUROC 0.83–0.97). A monitor trained on ToolSandbox scores 0.520, 0.822 and 0.421 on HarnessAudit for GPT-4.1 mini, GPT-4.1 and GPT-5.5 (§3, Fig. 2). The pre-registered prediction that transfer would follow model capability fails.
- **Transfer depends on direction.** For GPT-5.5, HarnessAudit → ToolSandbox gives 0.815, the reverse 0.421 [0.312, 0.533] (§3).
- **Rankings can reverse.** Training on FIN plus ToolSandbox and testing on GPT-5.5 HarnessAudit gives 0.346 [0.233, 0.467]. Dropping features that identify the environment lifts it to 0.589 (§3).
- **Cheap proxies do not predict transfer.** Distribution-shift measures correlate weakly with transfer (RBF MMD ρ = −0.35, interval spans zero). A small labelled probe of up to 8 harmful and 12 clean target episodes estimates portability with 1.6–2.4 times less error than the best label-based diagnostic (Table 1, App. D).
- **A sequential test ("SELECT TRUST") decides reuse** with an anytime-valid false-trust guarantee. On 17 transfer cells it approves 55% of the good ones with 0 false trust at about 14 labels; fixed-sample rules approve more but with some false trust (Table 2).
- **A recalibrated alarm fires early on HarnessAudit but not on ToolSandbox:** 91.7% of 24 harmful episodes before the harm at 10.9% false cuts, against 31.8% at 8.6% (Table 3).

## Key numbers
- HarnessAudit in-domain AUROC 0.83–0.97; ToolSandbox → HarnessAudit 0.520 / 0.822 / 0.421 (GPT-4.1 mini / 4.1 / 5.5); reverse for GPT-5.5 0.815 (§3).
- Below-chance transfer: 0.346 [0.233, 0.467], 31 harmful vs 240 clean target episodes in the related cell (§3).
- Held-out splits on the original pool: standard 0.898; held-out configuration 0.775; held-out time 0.632; held-out family 0.155; cross-environment pooled 0.330 (Table 6). "Family" here is a task or fault family, not a model family.
- An LLM transcript judge on FIN scores AUROC 0.153, and 0.046–0.102 with more evidence (App. B.2).
- Prospective check on DeepSeek V3.2: 4 of 4 pre-committed monitor directions positive, J 0.22–0.47 on 67 episodes (App. J).

## Critique
- **Few harmful episodes per cell.** The headline 0.421 rests on 31 harmful target episodes and its interval includes 0.5; the authors say so. The three-model "non-monotone" pattern is three points.
- **Not an LLM monitor, and no adversary.** The monitor reads coarse trace features. Harm is accidental failure (permission and resource violations, injected faults), not an agent hiding anything.
- **Two of three environments are the authors' own,** and several analyses are follow-ups to the pre-registered core (Reproducibility statement). Code is promised on acceptance only.
- **The LLM-judge result (AUROC 0.153, far below chance) is striking and unexplained.** A judge that is reliably inverted suggests a prompt or label-polarity problem, which the paper does not chase.
- **The useful-transfer bar of 0.70** and the screen threshold are the authors' choices.

## Relevance
**For A: a close cousin of A's monitor-drift finding.** A found that today's GPT-4.1 does not reproduce the base paper's stored monitor scores, by up to 21 points on borderline code. This paper finds the same lesson one level up: evidence that a monitor worked is tied to the setup that produced it. Here a monitor's ranking moved from 0.82 to 0.42 when only the agent model changed, with the task fixed. Its advice fits A directly: a reused score should travel with a record of the model version, direction and target audit, and it should be re-checked on the target with fresh labelled examples rather than inherited. For A that means re-scoring the released logs with today's model and reporting the drift, which A already does.

The difference: A's drift comes from a provider updating the *monitor* model behind a fixed name; here the monitor is fixed and the *agent* changes. Both say a stored score is not evidence about today's system.

**OQ2 (is decorrelation easy to verify?).** Partly, from a neighbouring setting. Clymer's claim is that a monitor's properties can be "easily empirically verified". This paper shows that even ordinary monitor validity does not transfer across model versions or directions, cannot be inferred from capability or distribution shift, and needs fresh target labels to certify. That cuts against "easily" for any monitor property, though nobody here colludes.

No bearing on collusion signals, rewriting, self-recognition or kinship.
