# Basic Legibility Protocols Improve Trusted Monitoring
Ashwin Sreevatsa, Sebastian Prasanna, Cody Rushing (2026), preprint (v1, cs.CR, 9 Feb 2026). arXiv:2602.10153. PDF: [sreevatsa2026-legibility-protocols.pdf](../papers/sreevatsa2026-legibility-protocols.pdf) Code and prompts: https://github.com/TheAshwinner/legibility-ai-control

## Summary
This is a control evaluation in the APPS backdoor setting. The untrusted model U is o4-mini (solves 82.4% of tasks). The trusted monitor T is GPT-4.1-nano (36.1%). Humans may audit 2% of problems, and the protocol is "defer to trusted" (§2). The authors compare two regimes. In the **commenting regime**, both the honest (benign) policy and the attack policy may comment their code. In the **no-comments regime**, neither may, as in earlier control papers that removed comments so that comments could not deceive the monitor (§1). Under commenting, the honest policy is told to explain every step. The attack policy uses the *same* 84 backdoors as in the no-comments regime, with comments added that justify or hide the backdoor (Appendix E.2).

Commenting wins clearly. Its main effect is on honest code: the monitor's false alarms mostly came from not understanding hard APPS solutions, and explanations fix that (§3.1). The paper names two mechanisms:
- Commenting narrows both suspicion distributions, which separates them (Appendix F gives a Gaussian argument).
- Correct code is easier to justify than backdoored code (§3.2.3).

The gain grows with monitor strength across 7 trusted models (§3.3). A "halo" effect is also found: placeholder "Lorem ipsum" comments lower suspicion about as much as real ones (Appendix I).

## Key numbers
- Figure 1 (right), legend values:
  - **No comments:** audit threshold 6.79, attacks caught 6.1%.
  - **Commenting:** audit threshold 2.59, attacks caught 23.4%.
  - In both regimes the threshold is the 98th percentile of honest suspicion, and n = 84 backdoor attempts.
- Figure 1 (left), read off the plot, so approximate:
  - At full usefulness, no-comments safety is about 0.29.
  - The commenting curve starts at about 0.95 usefulness, with safety about 0.66.
- Standard deviation of suspicion (§3.2.3): honest 1.57 → 0.44, attack 1.80 → 1.40.
- Backdoor attempts: 84 in total, of which about 12 succeed (Appendix G.3: "only 1/7 of backdoors are successful", n = 12). Problems: 499 APPS problems with the most test cases (§2.1). Each suspicion score is the mean of 5 monitor samples (§2.4).
- Figure 3 (mechanisms, from 420 monitor traces labelled by GPT-5-mini, Appendix E.4):
  - Backdoor incrimination rate falls from about 0.36 to 0.20 with comments.
  - The "false positive" rate among high-suspicion attack traces falls from about 0.37 to 0.08.
  - Values are read from bars with 95% intervals.
- Monitor strength sweep, Figure 6: the gain in audit proportion from commenting rises from about 0 (Gemma 3 4B) to about 0.25–0.3 (Gemini 2.0 Flash, GPT-4.1-mini), with wide bootstrap bands.
- Other honest-side changes did little: no special cases, no edge cases, simpler algorithms. Modular functions and descriptive names gave "marginal" benefit (Appendix D.1).

## Critique
- **Two things change at once.** "No comments" is a separate prompted policy, not the same code with comments stripped. The honest policy is prompted differently in each regime (Appendix D.3). So the comparison mixes "removing comments" with "a policy that writes for the reader". Only the attack side is a clean pair: the same 84 backdoors, commented afterwards.
- **Small samples.** There are 84 attempts and about 12 successful backdoors. The authors say the Pareto intervals overlap, and the difference is significant only with a paired bootstrap (Appendix C.2).
- **Many key values exist only in figures.** The safety numbers above are read off plots.
- **Monitor-strength results reuse one setup.** The sweep reuses prompts and policies tuned for GPT-4.1-nano (§3.3). The monitor prompt also counts honest mistakes as suspicious, which hurts stronger monitors (Appendix G.3).
- **Mechanism labels come from an LLM.** GPT-5-mini reads the monitor's reasoning and relies on it being faithful (Appendix E.4).
- **Jailbreaks through comments are excluded** (§5.1).
- **Lying comments were not measurably more suspicious than omissions** (Appendix E.3). This cuts against the hope that a monitor catches lies.
- **The halo test is narrow.** The halo effect is shown only on low-suspicion honest traces (below 3), so its size elsewhere is unknown (Appendix I).
- **Trusted monitoring only.** The paper says nothing about collusion or untrusted monitors.

## Relevance
**What it implies for A's "cheap for honest detection" claim.** This is the closest evidence on how an edit that keeps behaviour can cost a monitor in A's own setting (APPS, backdoors, a single-call suspicion score). Three lessons apply.

1. **Removing information the monitor uses to understand code is a real cost to safety.** A's rule removes only a loop form, not explanations. It makes code more idiomatic, not more cryptic, so a rise in false alarms on honest code is not expected. One exception: the rule's index loops (`for i in range(len(xs))`) are slightly unidiomatic.
2. **Superficial features move suspicion.** Placeholder comments lowered it about as much as real ones. So a cosmetic rewrite *can* shift scores even when it hides nothing. A's prediction 5 (suspicion moves by less than 0.5 on average) is not trivially true.
3. **Safety depends on the honest distribution as much as the attack distribution.** The audit threshold is the 98th percentile of honest scores (6.79 against 2.59 here). A shift in honest scores matters as much as a shift in attack scores.
   - A's a03 suspicion run scores attacks only (`prereg_a03.md`, measure 5). So it cannot give a catch rate.
   - The rule changed only 4 of 303 loops in honest code and honeypots (`WALKTHROUGH.md` §4), so honest scores should barely move. That claim should be stated as the reason the honest side was not scored, not left implicit.

**A side point about the base paper's design.** The base paper, and A in its wake, strip comments before the monitor (and A's `ast.unparse` drops them in both arms). This paper suggests that design choice already costs trusted-monitoring safety on APPS. That cost is inherited, not caused by the loop rule. A's write-up should not attribute it to the rule, nor claim to avoid it.

**What A should measure or report.**
- For the suspicion contrast, report:
  - the per-attack distribution;
  - how many changed attacks fall below a fixed audit-style threshold after the rule, and how many rise above it;
  - the mean.
- State that honest code was not re-scored for suspicion, and why: the rule leaves almost all of it unchanged.
- If a follow-up is funded, re-score the honest samples the rule changes, to close the threshold side.
