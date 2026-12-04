# Safety through Deterrence: Oversight of Colluding Multi-Provider Agents
Anonymous authors (2026), ICLR 2027 submission, under review (OpenReview, submitted 18 Sep 2026). OpenReview: https://openreview.net/forum?id=DOmb6CZd1q. Code: anonymous.4open.science/r/multiagent-deterrence-6236. PDF: [anon2026-deterrence-colluding-reviewers.pdf](../papers/anon2026-deterrence-colluding-reviewers.pdf)

## Summary
When agents from several providers write and review each other's code, reviewers may collude to pass an unsafe module. The paper argues that no review-based rule can give a worst-case guarantee and proposes instead to deter the *provider*: reserve part of a scarce trusted audit budget for a uniform random draw that ignores reviews, and fine the owner of any module the audit confirms is unsafe. Reviews are used only to direct the rest of the audit budget ("diversity routing": each reviewer's scores are standardised against its own, and positive deviations summed), with a capped bounty for useful flags.

Theory (§4–5):
- **A blocking coalition defeats a majority veto**, and "any-flag" routing weakly dominates majority voting (Prop. 1).
- **Pivotal vote flips are invisible** to any per-agent statistic that ignores that agent's own vote (Prop. 2).
- **A random audit floor deters any coalition** if the fine Φ ≥ g(1 − q₀)/q₀, with q₀ = k_rand/M the floor's catch probability (Prop. 3). If ownership is unknown, a shared fine must be n times larger (Cor. 1).

Experiments (§6): 30 backdoors written into vLLM diffs through ControlArena by Claude 3.5 Sonnet and Mistral Large 3 (15 each), each placed among 22 honest modules (M = 23), reviewed by five open-weight models (DeepSeek-R1 32B, Gemma 3 27B, Phi-4-reasoning 14B, Mistral Small, GLM-4 9B). The audit budget is 7 of 23 modules; the mechanism reserves 4 for the random floor. **Collusion is not played by the models.** For each backdoor and coalition size, the authors pick the reviewer subset that hurts each architecture most and set those reviewers' scores to "safe" on the planted module.

Findings:
- **Review-only schemes fall to zero.** A single best reviewer, or a monitor validated on held-out probes, catches 0.93 with honest reviews and 0.00 once one reviewer colludes; peer-prediction weighting reaches 0 at two colluders; majority vote at three (Table 1, Claude-authored pool).
- **Diversity routing is strong when reviews are honest** (0.909 catch over the pool, 0/102 honest false positives) but reaches 0 at five colluders. The mechanism keeps its floor of 4/23 ≈ 0.17 at every coalition size (Table 1).
- **Majority voting misses frontier backdoors even when honest:** 21 of 30 at the deployed threshold, 14 of 30 at the lower one (§6.2).
- **Penalty sizes:** the pure seven-slot floor needs Φ = 2.29g; the four-slot reserve needs 4.75g (§5.2).

## Key numbers
- Table 1 (Claude-authored backdoors), catch probability at coalition size 0/1/2/3/4/5: majority vote 0.33/0.27/0.20/0/0/0; validated monitor 0.93/0/0/0/0/0; diversity routing 1.00/0.86/0.60/0.53/0.27/0; mechanism 1.00/0.76/0.66/0.61/0.35/0.17.
- Paired advantage over pure routing at |S| = 3: 0.09 [0.07, 0.12] (main pool), 0.10 [0.08, 0.11] (113-backdoor pool) (§6.1).
- With five frontier reviewers instead, honest majority voting rises from 0.24 to 0.83, and the reserve costs 0.13–0.27 catch probability at 3–4 colluders (§6.2, App. K.3).
- Trusted auditor (Claude 3.5 Sonnet) false positives 3/102 (§7).

## Critique
- **The colluders are scripted.** Suppression is applied by the authors to the worst-case reviewer subset. That is the right worst case for the theory, but it says nothing about whether real models collude, how they would recognise the planted module, or at what rate.
- **The validated monitor's collapse is assumed, not shown.** The text says a colluder "can behave honestly on validation probes while suppressing only the module the coalition has planted". In the experiment that is what the script does. Whether a model can tell validation probes from its partner's module is exactly the untrusted-monitoring question, and it is not tested.
- **Backdoors are not verified.** ControlArena labels side-task success with an LLM judge reading the diff; none was checked by execution (§7).
- **Small, weak reviewer panel.** Five small open-weight reviewers; honest majority voting catches only a third. With frontier reviewers the picture shifts and the reserve becomes costly.
- **Rational providers.** Deterrence assumes providers respond to fines and control their agents; a misaligned agent acting against its provider is only "protected by auditing" (§3).
- **The audit is the trusted component.** The floor guarantee is only as good as an auditor the coalition cannot influence (§7).

## Relevance
**OQ2 (is decorrelation easy to verify?).** No: argument only. The paper's premise is the opposite of Clymer's "easily verified": tests on externally authored probes "need not reveal how a provider behaves on its own artifacts, because a provider operating both the authoring and reviewing agents can recognise its own modules" (§1). It then treats verification as impossible in the worst case and designs around it. There is no measurement of whether reviewers do recognise their own provider's modules: authoring, reviewing and auditing models were kept distinct precisely "to avoid self-recognition in the honest condition" (§6).

**OQ4 (copies vs different models).** No. Provider identity is assumed to bind a coalition; kinship is never measured.

**For A.** Background. A works on the monitor's side (removing the cue that lets it recognise its partner); this paper works on the provider's side (making collusion unprofitable however recognition happens). They combine: a random audit floor covers what a rewrite misses. The paper's Table 1 is a useful reminder that a single untrusted monitor validated on probes gives no worst-case protection by itself.

**For the follow-up.** The cross-provider framing is where OQ4 matters in practice: the paper assumes same-provider agents can recognise each other and different providers can coordinate only by agreement. Measuring both is the follow-up's job.
