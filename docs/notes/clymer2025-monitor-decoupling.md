# Monitor decoupling: cheaply decorrelating monitors so they are less likely to collude
Josh Clymer (2025, undated; listed in Redwood's "Recent Redwood Research project proposals", 14 Jul 2025), public Google Doc project proposal. https://docs.google.com/document/d/19BXFP1N_5cwy47x2OE4mdWGvxDFCAMza7kwBGqLI2xo. Source: [clymer2025-monitor-decoupling.html](../papers/clymer2025-monitor-decoupling.html) (Docs HTML export, 4 Dec 2026; about 770 words)

## Summary
A one-page research proposal. The worry: if a monitor is a "shallow fine-tune" of the agent it watches, it can tell attacks the agent would produce of its own accord ("on-policy") from attacks the agent was told to produce for testing, and pass only the former. Clymer calls this **on-policy detection**, and the extreme case is a monitor that shares the agent's KV cache, which amounts to asking the agent "did you just do something bad?". He argues that developers will not pay "$100 million to train a separate model just so they have a decorrelated monitor", so strong monitors will be fine-tunes of the agent. The project is to find cheap training-time techniques that **decouple** monitor from agent. He explicitly separates this from inference-time data augmentation ("paraphrasing and redaction").

Proposed evaluation:
1. Fine-tune an agent to attack when a backdoor trigger is present ("deployment").
2. Make off-policy "testing" attacks by instructing the agent to attack and then deleting the instruction.
3. Train the monitor on those, then elicit and measure how often it can tell real on-policy attacks from the testing ones.
4. Repeat over many deployment/testing analogies.

Candidate techniques:
- training monitors to have "generally uncorrelated behavior" (from negative-correlation learning in ensembles);
- training them to answer questions about the agent's behaviour *wrongly* (anti-introspection);
- "learn to unlearn" the on-policy-detection ability;
- unlearning and ensembling in general.

## Key numbers
- None. The only empirical claim is: "Eric Wang and I have found that current LLMs can already weakly execute this 'on-policy detection' collusion strategy". It gives no numbers, models or link.

## Critique
- The pilot result is one unquantified sentence and cannot be checked.
- The cost argument ($100M for a separate monitor) is asserted. It ignores the cheap alternative of a monitor from another lab or family, which is the kinship question.
- The evaluation measures *ability* to tell on-policy from off-policy attacks, which is the right worst case. But "delete the instruction from the prompt" makes testing attacks that may differ from on-policy ones for trivial reasons, so the measured gap may partly reflect how the honeypots were built.
- The candidate techniques are untested ideas, and the author says he has "not deeply read this literature".

## Relevance
- **This names the follow-up's kinship mechanism precisely.** A monitor that shares weights with the writer recognises the writer's *natural* outputs (self-recognition / on-policy detection) without needing a pre-agreed wink. The kinship follow-up asks the same question by swapping the monitor's base model instead of decoupling it by training.
- **OQ2 (is decorrelation verifiable?): no.** It proposes a measurement (on-policy detection rate after decoupling) but reports none. **OQ4 (copies vs different models): no.** It assumes copies or fine-tunes are worse and gives one unquantified pilot. **OQ1: no**, for the same reason.
- **For A:** it marks A's lane as distinct. Clymer separates training-time decoupling from "data augmentations at inference-time for decorrelation (e.g. paraphrasing and redaction)", and A's loop rule is the inference-time kind. A also removes one channel of on-policy detection (the writer's loop habit), which is why A's honeypot-vs-attack recognition measure is close to Clymer's proposed metric.
