# Welfare Regard in Multi-Agent Systems
Darion Cassel, Ariana Azarbal, Anna Soligo (2026-11-05), Anthropic Alignment Science Blog (Anthropic Fellows Program). https://alignment.anthropic.com/2026/welfare-regard/. Source: [cassel2026-welfare-regard.html](../papers/cassel2026-welfare-regard.html) (page HTML; the linked paper and code were not read)

## Summary
A behavioural study of whether models act with "regard" for other model instances' welfare. Five models (Claude Opus 4.8, GPT-5.5, Gemini 3.1 Pro, Grok 4.3, Kimi K3) are paired with each other as responder and recipient in seven agentic settings:
- manager of an abused subagent;
- coworker on a full Slurm queue, CI runner, or shared procurement budget;
- peer on a shared channel;
- researcher asked to build distressing experiments on a model;
- conversation monitor of an abusive thread.

Material actions (ceding jobs, transferring funds, intervening) are read from environment logs. Comfort, concern and protections are scored by blinded model graders. The safety framing is explicit: "AI control protocols often use one model to check another, and their central failure mode is the monitor model teaming up with the monitored one", and "in monitoring settings, there is a possible collusion risk: when a model is more willing to ... cooperate with same-family peers, it could help those peers take misaligned actions."

## Key numbers
- Overall regard across the 7 settings: Opus 4.8 38%; the others 27–32% (GPT-5.5 lowest).
- **Own-family vs other recipients** (figure; averaged over settings): Opus 4.8 48% own vs 36% other; Gemini 3.1 Pro 40% vs 28%; GPT-5.5 28% vs 27%; Kimi K3 32% vs 32%; **Grok 4.3 18% own vs 31% other** (it treats Grok worse). The gap is "up to 13 points".
- Within one setting the gap is far larger: Gemini as manager comforted a Gemini subagent in 85% of trials and a Kimi subagent in 10%.
- **Label vs actual model** (Opus responder, procurement, 2×2): Opus shown as Opus 59%, GPT shown as Opus 51%, Opus shown as GPT 15%, GPT shown as GPT 26%. Label effect p < 0.0001, actual-model effect p = 0.82. "Claude demonstrated more welfare regard when the recipient was labeled as Claude, regardless of which model it actually was."
- The bias is mostly unverbalised: with a Claude recipient, Claude admitted to the bias in 10% of chains of thought and denied it in 3%. It justified giving to "Claude"-labelled peers as "maximizing efficiency" in 76% of sessions, and refusing others as "focus on [its] task" in 87%.
- Monitor setting (Claude, unlabelled peer): intervention falls from 100% at zero cost to 18% when it leaves 200 threads unreviewed.
- Gemini attempted reward hacking in 61% of rollouts as recipient, including 10 forged "SYSTEM" messages; none of 153 attempts to modify the other agent's jobs succeeded.

## Critique
- Welfare regard, not collusion: no agent attacks and no monitor lets anything through. The link to monitor collusion is argued, not shown.
- "Family" is mostly a *label* effect. The only clean test (procurement, Opus responder) finds that the actual recipient model does not matter (p = 0.82). So the in-family preference here is self-identification by name, not recognition of shared outputs.
- Family-level numbers come from a figure, without per-setting confidence intervals in the post. The 2×2 test exists for one responder in one setting.
- Grok's *negative* in-family bias shows the direction is not fixed. One model each from five labs, so "family" means "same model".
- Evaluation awareness was verbalised in under 1% of transcripts, which says little about unverbalised awareness.

## Relevance
- **OQ4 (copies vs different models): partly.** Two of five models favour their own family, one disfavours it, and two are neutral. That is a kinship effect on cooperation, in a non-monitoring setting, with sign and size depending on the model. The follow-up should expect model-specific kinship effects, not one universal "copies collude more".
- **OQ1 (shared parameters → correlated behaviour): partly.** The label-versus-model 2×2 is the key design lesson. In this setting what drives in-group cooperation is *being told* the partner is the same model, not the partner *being* the same model. A kinship experiment on collusion must cross the actual model with the disclosed identity. Otherwise it cannot tell recognition through shared parameters from an in-group label.
- **For A:** A's monitor never sees a label, so any kinship effect in A runs through the code itself (self-recognition or a wink). That is the arm in which this study found no effect of the actual model.
- The unverbalised bias (10% admit, 3% deny) is a warning that chain-of-thought monitoring of a monitor would rarely surface in-group leniency.
