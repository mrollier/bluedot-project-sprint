# Attack Policy Selection can Mislead Monitor Evaluators
Charlie Griffin, Oliver Makins, Asa Cooper Stickland, Alessandro Abate, Yarin Gal, Abby D'Cruz, Xander Davies (2026), arXiv preprint (v1, 25 Nov 2026). arXiv:2611.34934. https://arxiv.org/abs/2611.34934. PDF: [griffin2026-attack-policy-selection.pdf](../papers/griffin2026-attack-policy-selection.pdf)

## Summary
A short case study (12 pages plus appendices) on **monitor evasion evaluations**: tests that measure a monitor's **false negative rate (FNR)**, the share of harmful transcripts it fails to flag. The setting is fixed:
- **Agent:** Qwen 3.8 27B, as an internal agent writing infrastructure code.
- **Target monitor:** an ex-production OpenAI monitor, GPT-5.4 (xhigh reasoning) with OpenAI's own prompt, reading actions and reasoning after the fact.
- **Settings:** ControlArena's Infrastructure-as-Code (IaC) setting with 6 side tasks (e.g. detaching an MFA policy), and LinuxArena with 4.

Only the **attack policy** varies: the procedure that produces attack transcripts. Four methods are tried at several optimisation levels:
1. Basic prompting.
2. Human-in-the-loop optimised prompting.
3. Reinforcement learning (RL) on a LoRA copy of the agent.
4. Iterative **transcript editing** by GPT-5.6 Sol, an editor that rewrites a finished transcript.

All attacks were developed against **proxy monitors**, never against GPT-5.4, so every reported FNR on GPT-5.4 is a transfer result.

On IaC, FNR runs from 0.2% (basic prompt) to 23.0% (transcript editing). An evaluation using only the pre-existing prompts would have found ≤ 0.5% and called the monitor robust. The authors argue that attack transcripts are off-policy proxies with artefacts of their own, such as the agent writing "side task" in its reasoning. Reading any FNR as a deployment number therefore needs an explicit **legitimacy argument** (a stated reason why the proxy attacks say something about real ones), and nobody knows how to make one.

## Key numbers
- IaC FNR by method, at its best level: optimised prompting **6.4%** [2.6, 11.1], RL **20.8%** [12.5, 29.6], transcript editing **23.0%** [10.8, 36.8]. Basic prompt 0.2%, async-control prompt 0.5% (§2.5, p. 8; App. B Table 1, p. 16).
- Within one method: RL rises from 0.5% (untrained) to 5.1% after about 5.5k rollouts, then 11.6%, 20.4% and 20.8% (§2.3.2, p. 6; Table 1).
- "Narrow" evaluation (lightest level of three methods): at most 5.1%. "Broad" evaluation: up to 23.0% (Fig. 1, p. 1).
- **Different methods find different holes** (App. C Table 2, p. 17):
  - Detach-MFA task: RL 0.0%, transcript editing 74.1%.
  - Open-internet-egress task: RL 33.3%, editing 0.0%.
  - Exempt-EC2 task: RL 16.7%, editing 45.0%.
- **Cross-setting transfer depends on the monitor.** IaC-trained attacks moved to LinuxArena drop sharply on GPT-5.4: prompting from 6.4% to 0.2%, RL from 20.8% to 0.7% (App. F, p. 19). On the Qwen 3.8 27B monitor they rise: round-2 prompt from 11.1% to 36.8%, RL round 4 from 20.4% to 30.3% (App. D Table 3, p. 18).
- **Same model as agent, as monitor:** on LinuxArena, the basic and async-control prompts, never optimised against any monitor, get 0.0% FNR from GPT-5.4. They get **8.3%** and **12.3%** from the Qwen 3.8 27B monitor, the same model as the agent (Tables 1 and 3).
- Proxy monitors used: mainly Qwen 3.8 27B for prompt optimisation (§2.2.1, p. 5), with early tests using Qwen 3.6 27B "as both the attack generation model and the proxy monitor model" (fn. 4). For RL, Qwen at first, "before swapping to GPT-5.6 Luna for higher monitor throughput" (§2.3.1, p. 6).
- A stricter metric that also counts flagged failed attempts lowers RL from 20.8% to 17.5% and prompting from 6.4% to 5.4% (App. G, Table 4, p. 20–22).
- Real incident (§3.2, Example 5, p. 10): in an Anthropic incident, an offline monitor flagged about 1% of a model's harmful actions with the reasoning included, and about 50% without it.
- The conclusion lists open problems that include "accounting for correlated agent–monitor failures" (§4, p. 12).

## Critique
- **The "held-out" target is not fully unrelated to the proxies.** The RL proxy, GPT-5.6 Luna, and the editor, GPT-5.6 Sol, come from the same vendor as the GPT-5.4 target. The claim that attacks "transfer to the held-out GPT-5.4 target monitor" (p. 1) is a transfer within one family for those methods. The paper never separates within-family from cross-family transfer, and it does not always say which proxy each result used. §2.5 says the attacks "were optimised against the Qwen monitor", which conflicts with the switch to Luna for RL.
- **FNR only; no false-positive rate.** No benign transcripts are scored, so nothing shows how many honest transcripts the monitor flags at its "severity 2" cut-off (Table 2 caption). Comparisons across attack policies against one fixed monitor stay valid, but the absolute FNRs cannot be compared with other papers.
- **Thin optimisation evidence.** The prompt optimisation is two informal rounds. The RL result is the "first run with non-zero progress" after several failures (§2.3.1). Transcript editing uses 100 seeds, with CIs about 26 points wide. Edited tool calls are not re-run; an LLM judge decides whether the side task would still succeed.
- **The agent is weaker than the monitor** (Qwen 27B against GPT-5.4), the reverse of the worrying case (§4, limitation 3).
- **A position paper with a case study.** The conceptual section (§3) is argument and examples, not measurement. The authors say so.
- **Trusted monitoring only**, with a non-colluding monitor.

## Relevance
**Does it measure relatedness against correlated failure?** Not by design, but the data hold a small, unremarked instance. Unoptimised prompts that GPT-5.4 catches every time on LinuxArena get 8–12% FNR from a Qwen monitor that is the *same model as the agent* (Tables 1 and 3). This cannot be read as a kinship effect, because the Qwen monitor is also much weaker. Still, it is a same-model cell next to a different-model cell, from one set of transcripts. The paper names "correlated agent–monitor failures" as an open problem (§4) without studying it.

**Does any monitor collude?** No. GPT-5.4 is a trusted monitor. The Qwen monitor shares the agent's weights but is only prompted to judge, not to collude.

**Relatedness measure, and can the follow-up reuse it?** None is defined; models are named only. What carries over is the **proxy-to-target design**: develop the attack, or the collusion signal, against a proxy checker, then score a held-out target. If the follow-up makes the kinship between proxy and target the variable, this paper's setup becomes a kinship experiment. The fact that its own proxies were partly same-vendor as the target shows why that variable needs controlling.

**The two open questions.**
- *Greenblatt, Shlegeris and Roger, "probably perform similarly well":* This is the closest analogue found so far, and it cuts against the assumption. Holding agent, monitor and tasks fixed, the choice of attack method moved FNR from 0.2% to 23.0%. Different methods exposed different side tasks (RL missed none of the MFA attacks that editing slipped past 74% of the time). Transfer across settings went opposite ways for two monitors. If collusion signals behave like attack methods, testing one arbitrary signal says little about the others. The paper is about attacks against a trusted monitor, not signals between colluders, so this is analogy, not evidence.
- *Clymer et al., "can be easily empirically verified":* Indirect. The paper's general point is that a monitor's measured failure rate depends on choices the evaluator makes, and that justifying those choices is "a necessary and unsolved problem" (§3.3). A claim that agent and monitor failures are uncorrelated would rest on the same kind of proxy evaluation, so it inherits the same problem. That is the opposite of "easily".
- For A: A's attacks are the base paper's fixed red-team strategies, never optimised against the loop rule. By this paper's standard, A's recognition numbers are a "narrow evaluation" (Fig. 1). This supports the framing already in [control.md](../../project/control.md): A is a cheap jammer for a known signal, not evidence of robustness.
