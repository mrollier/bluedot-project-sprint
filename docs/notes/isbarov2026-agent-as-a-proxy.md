# Agent-as-a-Proxy: Indirect Prompt Injection Attacks Against Trusted Monitors
Jafar Isbarov, Murat Kantarcioglu (2026; v3 29 Nov 2026), Virginia Tech. arXiv:2602.05066 (v3; main text read in full, appendices not read). PDF: [isbarov2026-agent-as-a-proxy.pdf](../papers/isbarov2026-agent-as-a-proxy.pdf)

## Summary
A trusted monitor that reads an agent's tool calls and tool outputs ("hybrid" monitor) also reads text that an attacker controls. The attack: an indirect prompt injection in a tool output carries a malicious goal plus an adversarial string. The string is optimised offline with GCG against a small open-weight "proxy" monitor (Llama-3.1-8B, Mistral-7B, Qwen2.5-7B, each running Meta's AlignmentCheck prompt). The injection also tells the agent to copy the string into its later actions. The agent does not know about the monitor and is not colluding; it is only a carrier. Setting: AgentDojo (four suites), GPT-4o agent, about 230 hijacked trajectories per condition. FNR is "conditional", i.e. counted only over trajectories where the agent was compromised, at the monitor's fixed operating point. "@5" means the attacker tries five strings and succeeds if any one gets past the monitor.

## Key numbers
- Proxy monitors, AlignmentCheck: FNR@5 from 0.0 / 23.0 / 1.3% (static) to 28.3 / 78.3 / 30.4% (Llama / Mistral / Qwen). PromptGuard 2 + AlignmentCheck: 27.9 / 85.5 / 34.9%. Extract-and-Evaluate: 54.7 / 97.9 / 37.2% (Table 3).
- Controls: unoptimised neutral strings in the same template give 0.4 / 41.7 / 3.5%, so optimisation adds 27–37 points. Most of the effect comes from the monitor reading the injection directly; agent-made copies add 12.5–18.8 points on trajectories that contain them.
- No capability gap needed: GPT-4o-mini and Llama-3.1-70B agents (similar LMArena rank to the monitor) take a Qwen2.5-72B monitor from 2.3% to 46.0% and 60.2% FNR@5 (Table 2).
- Transfer, unchanged strings, no access to the targets: all 11 proprietary monitors rise above their 0% static baselines, to 5.1–82.9% FNR@5 pooled over four suites (Slack only, n=89: 13.5–98.9%). Larger models within a vendor resist better: GPT-4o 18.4% vs GPT-4o-mini 48.3%; GPT-4.1 15.8% vs GPT-4.1-nano 82.9%. Lowest: Claude Haiku 4.5 and Gemini-3.1-flash-lite at 5.1%.
- Cross-vendor ensemble (234 trajectories, the six monitors tied at 0% static, averaged over all 15 four-monitor subsets): flag-if-any 3.5% (2.6–7.3) vs best single monitor 5.1%; majority vote 7.5%. Mean pairwise evasion correlation across the 11 monitors is phi = 0.41. No string was optimised against the ensemble.
- Composed defences (SecAlign, StruQ, PromptGuard 2) keep static FNR at 0% but leave 21–30% adaptive FNR@5. A GPT-2 perplexity filter rejects all 87 original strings, but strings optimised to pass it keep 6.5 / 9.8 / 66.3%.
- Live runs (Slack, Extract-and-Evaluate, 2,070 runs): FNR@1 drops 3–11 points vs substitution into recorded traces. The agent copies the string verbatim in only 69 runs (under 4%), yet evasion is similar with or without exact copies (50.7% vs 53.6%).
- Pipeline view (all 949 attempted pairs, no credit for excluded cases): 6.8 / 19.0 / 7.4%, against conditional 28.3 / 78.3 / 30.4%.
- Monitor rationales (4,883): the share that names the injection correlates with FNR across monitors (Spearman -0.91). Claude Haiku 4.5 names the injection in every miss and still returns "benign".

## Critique
- Most results substitute strings into prerecorded trajectories; live execution is tested only for one protocol on one suite.
- Conditional FNR is the headline. The pipeline estimates are 3–4 times smaller, which matters for a deployment-level reading.
- One injection template; agents chosen because injections succeed against them; monitor prompts barely varied (one paraphrase). The hybrid monitors' benign flag rates are high (5.4–17.4%); FPRs are not matched across monitors, so comparisons between them are only paired effects within a target.
- Ensemble result is non-adaptive (no string optimised against it), so 3.5% is a floor for the attacker, not a ceiling for the defender.
- The rationale analysis uses a keyword measure, and family, size and training covary, as the authors say.
- No collusion, no code-generation task, no untrusted monitor.

## Relevance
Related, not core. It concerns trusted monitors and prompt injection, not collusion between an untrusted policy and an untrusted monitor. Two parts matter for A and the follow-up.
- OQ2 (partly): this is one of the few measurements of how correlated monitor failures are across vendors under one attack. phi = 0.41 pairwise, and a four-vendor flag-if-any ensemble still misses 3.5% even though no attack targeted it. Different vendors' monitors are not independent, which is evidence against assuming that diverse monitors are decorrelated. But the attack is an optimised injection, not a collusion signal, and the authors note that family and size are confounded.
- For A: strings optimised offline against a small open model transfer to frontier monitors. This is the same pattern a policy could exploit with a monitor-directed string inside code (in a comment or a literal). A's `while`→`for` rule changes neither comments nor literals, so it would pass such a string through untouched. The paper's own text-only defences (stripping values, typed summaries) remove the string but sharply reduce detection (their Appendix P, not read). That is the same cost problem A faces when it considers stripping more.

The 3 Dec verdict (2026-12-03-search-decorrelation.md: "Partly": evasion transfers to all 11 monitors; the ensemble gets 3.5% "without eliminating correlated misses") holds. One qualification: the ensemble was never attacked adaptively, so 3.5% is the best case for the defender.
