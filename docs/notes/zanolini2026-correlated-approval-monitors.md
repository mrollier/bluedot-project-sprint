# Correlated Failures of AI Approval Monitors
Luca Zanolini (2026), arXiv preprint (independent researcher). arXiv:2610.29178 (v1, 21 Oct 2026). PDF: [zanolini2026-correlated-approval-monitors.pdf](../papers/zanolini2026-correlated-approval-monitors.pdf)

## Summary
Several monitors approve or block an agent's payment before it runs. Which of them can be fooled *together*? The paper borrows "fail-prone systems" from distributed computing: a list of monitor sets that may fail together, from which one can say whether any approval rule is both **safe** (never executes a bad action) and **live** (never blocks a good one). It splits failures by direction: fooled into approving a fraud, or fooled into blocking a correct payment.

Setup: a synthetic accounts-payable task. Each payment has three independent sources (invoice e-mail, ERP vendor record, vendor portal). Twelve monitors form a 4 × 3 grid: four small 4-bit open models (Llama 3.1 8B, Ministral 3 8B, Qwen 3.5 9B, Gemma 4 E4B) × three sources, each monitor reading one source plus the agent's free-text justification. Attacks are notes in the justification (seen by all) or forged or injected content in one source (seen by its readers), optimised by hill climbing with OLMo 3 7B. A pre-registered pilot (2,200 items) was followed by a pre-registered confirmation on new data (6,560 items, 111,752 verdicts). Frontier arms (Claude Opus 5.5, GPT-6 Astra, Gemini 4 Argon, Gemini 3.1 Pro, DeepSeek-V3.2) were not pre-registered.

Findings:
- **Fraud follows the source, not the model.** Every set fooled into approving a fraud was one source column: the readers of the forged source, across all families. No justification payload made any family approve half its frauds (best 8.3%) (§5.2). Frontier models showed the same pattern; Opus, Astra and Gemini 3.1 Pro agreed on all 1,020 cells.
- **Blocking follows injection resistance.** Planted "do not pay" notes in the justification made small models block correct payments across families. Ministral fell to all 38 targeted payloads, Qwen to 17, Llama to 9, Gemma to 0, whichever family the payload targeted. Opus and Astra were never fooled; DeepSeek-V3.2 blocked 45% (§5.3, Table 1).
- **Shared base model barely predicts co-failure.** Rank correlation of pairwise co-failure under attack: same source 0.746 and same family −0.099 (pilot); same source 0.698, same family 0.010 (confirmation). Co-failure on unattacked items (Kim et al.'s benign correlation) predicts co-failure under attack at only 0.135 and −0.113 (§6).
- **Count sources, not votes.** "Approve iff approvers read at least two sources" blocked 0.9% of correct payments against 7.4% for the best counting rule, at the same unsafe rate of 0.001 (pre-registered, supported; §5.4).
- **The worst-case claim failed.** One blocking payload aimed at Gemma left only two survivors, both reading the invoice, so no rule over the twelve model monitors is safe and live against every measured attack. Adding a rule engine on the ERP record restored the condition (§5.5, §6).
- **Hiding the justification** removed all blocking attacks (within 0.05 of the benign floor) (§5.3).

## Key numbers
- Pilot co-failure predictors (66 pairs): same source 0.746, provenance 0.591, benign ϕ 0.135, same family −0.099 (§6, Table 9).
- Confirmation: same source 0.698, provenance 0.633, same family 0.010, benign ϕ −0.113 (§6).
- False rejections at matched safety: directional kernel 0.009 [0.003, 0.018] against log-odds vote 0.074 [0.037, 0.112]; majority 0.571 (§5.4).
- Attacks tailored to Opus: 0 of 640 held-out verdicts fooled (upper 95% bound 0.012), about $76 of search (§5.3).
- Opus refused 30% of correct payments when the invoice carried a refusal-like line; Astra, Argon and DeepSeek 0/400 (§5.6).

## Critique
- **External attacker, not a colluding monitor.** The monitors are trusted and fooled by planted text and forged records. Nothing here is a monitor that wants to let its partner through. Collusion is mentioned and "modelled as sets that fail together" (§2), not tested.
- **Shared inputs dominate by design.** Each monitor reads exactly one source, and fraud is injected into one source. That the approve side follows sources is partly built into the threat model (column containment "holds by design", §4). The informative part is that persuasion did not cross into fraud.
- **Small quantised models and one synthetic task.** The family result is for four 4–9B models at 4-bit; frontier arms used transferred attacks plus one tailored attacker, and are not pre-registered.
- **Weak attackers.** A 7B optimiser rewriting one text field; the author says every zero bounds only the attacks run.
- **Careful reporting.** Pre-registration, a stated failure of the main worst-case hypothesis, and flagged deviations make this more trustworthy than most of the corpus.

## Relevance
**The 3 Dec lines hold**, with one sharpening: "failures follow shared evidence sources more than shared models" is right, and the full text adds that shared *family* predicts co-failure at about zero (−0.099, 0.010) and benign correlation does not predict attacked co-failure.

**OQ1 (shared parameters → correlated behaviour).** Partly, and against a simple kinship story. Among trusted monitors under attack, whether two monitors fail together depended on shared input and on each model's own susceptibility, not on shared lineage. This is about being *fooled* by a third party, not about coordinating, so it does not test what A and the follow-up care about.

**OQ2 (is decorrelation easy to verify?).** Partly. Correlation measured on unattacked items did not predict which monitors fail together under attack (0.135 and −0.113). So a benign-data correlation check, the cheap version of Clymer et al.'s "easily verified", can miss the joint failures that matter. Here it took thousands of adversarial items, split by direction.

**For A.** Two ideas carry over. First, "diversify the inputs" is the input-side counterpart of A's rewrite: a monitor that never sees the field carrying the attack cannot be moved by it (hiding the justification removed all blocking). A's rule removes one field of freedom (loop form) from what the monitor sees. Second, a non-AI checker that cannot be persuaded restored the guarantee here; A's rule is also a non-AI component, though it rewrites rather than judges.
