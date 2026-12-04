# Thoughts on the conservative assumptions in AI control
Buck Shlegeris (2025-01-17), Redwood Research blog post (also on the Alignment Forum). https://blog.redwoodresearch.org/p/thoughts-on-the-conservative-assumptions. Source: [shlegeris2025-conservative-assumptions.html](../papers/shlegeris2025-conservative-assumptions.html) (post body via the Substack API)

## Summary
A position piece on why Redwood's control evaluations assume the worst about the AI. The listed assumptions include that the AIs "can follow a strategy that's coordinated between all their instances" and "are able to pick Schelling points perfectly". Shlegeris argues that each assumption is plausible and that together they make for a clean, hard-to-game evaluation. He also says that about half of control research should drop them, because AI companies seem unlikely to make legible safety cases.

On Schelling coordination, the AIs need "to pick coordination signals that other AIs also know about, but that humans don't notice". His view:
- "If AIs are wildly superintelligent, they can probably succeed at Schelling games."
- At the level of top human experts with an hour to think, "I am very unsure ... picking Schelling points doesn't seem that objectively hard (e.g. I suspect models can be trained to do it), but there's also no obvious mechanism by which training would cause them to have the ability to do this. So it could go either way."
- An alternative is to pass a short message between instances that "just name[s] a password".
- On evaluation: "I don't know how to evaluate how good models are at picking Schelling points without training them in a way that might drastically improve their performance at this task."

Among the techniques he thinks are undervalued by conservative evaluations: "Untrusted monitoring—it's a really easy technique that probably works great if the models aren't able to sneakily collude or (sometimes) don't have the propensity to collude."

## Key numbers
- None. The one figure is a forecast: he expects, at more than 50%, that if AI surpassing humans arrives within five years, no leading company will implement plans that legibly keep catastrophic risk below 1% per year.

## Critique
- An argument with no evidence. The Schelling paragraph states uncertainty honestly but gives no reason to lean either way.
- The evaluation worry (training to measure Schelling ability may create it) applies to fine-tuning-based elicitation. It does not apply to zero-shot measurement of whether copies converge more than different models do, which is a comparison, not a capability ceiling.

## Relevance
- **Source of the follow-up's framing.** The pre-agreed wink that A jams is the "conservative" affordance. Whether a wink can be found *without* agreement is exactly the Schelling ability Shlegeris says "could go either way". The follow-up's Schelling arm is a measurement of that.
- **On his evaluation worry:** the follow-up can avoid it by measuring zero-shot convergence across kinship levels (copy, same family, other lab) rather than training models to coordinate. Then nothing is taught.
- **OQ4 (copies vs different models): no.** He does not separate copies from other models. **OQ1: no.** He assumes coordination "between all their instances" without saying what makes instances coordinate. **OQ3: no.** A password message is offered as an alternative channel, without evidence.
- **For A:** this supports reporting A's result as a jammer for a known, pre-agreed signal: the worst case for agreement, not for discovery.
