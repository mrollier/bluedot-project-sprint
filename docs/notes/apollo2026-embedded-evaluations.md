# Embedded Evaluations for AI Monitoring
Apollo Research (no named authors) (2026-11-19), Apollo Research blog, third post in the embedded-evaluations series. https://www.apolloresearch.ai/blog/towards-embedded-evaluations-for-ai-monitoring. Source: [apollo2026-embedded-evaluations.html](../papers/apollo2026-embedded-evaluations.html) (page HTML, about 4,000 words, read in full)

## Summary
A proposal for how independent evaluators placed inside a developer (Apollo's pilot is with OpenAI) should test the developer's monitoring of internally deployed agents against rogue internal deployment. The premise: "AI monitors, built from the developers' own internal models, are now the main oversight of internally deployed agents." There are six claims to verify, each with three steps (review the developer's evidence, gather new evidence, assess adequacy):
1. coverage;
2. capability, measured as attack success rate against red-teamed attacks;
3. **monitors are trusted**;
4. disclosure;
5. no missed attempts in the past three months;
6. monitoring stays adequate for the next model.

Claim 3 is the relevant one. "By trusted we mean that the monitor does not collude with the agent it oversees and has undergone alignment assessments." It names failure modes ("collude with the agent, for example through steganographic signals", sandbagging by selective under-reporting) and proposed checks:
- "check if they share training data or lineage with the agents they monitor";
- review developer evidence "on model family bias, collusion, steganography, selective under-reporting";
- run honeypots and "other untrusted monitoring evaluations", where "planted cases must be indistinguishable from production traffic".

On adequacy: "Evaluating monitor trust is a nascent research area and negative results should not be seen as definitive evidence of trust. The science to verify this claim does not yet exist."

Claim 6 adds that if the monitor is upgraded with each generation, "the gap stays roughly constant and the question becomes whether the new monitor is itself trusted (Claim 3)". Claim 5 proposes re-sweeping logged traffic "with one or multiple different monitors" and inspecting disagreements.

## Key numbers
- None. The pilot with OpenAI is described as six evaluators over four months.

## Critique
- A proposal with no results. Claim 3 lists what to check but no method or threshold. "Shared lineage" is named as a risk factor, but nothing says how much lineage matters or how to measure it.
- The realism check (a classifier separating real from synthetic, or "paraphrased attack vs original", at chance) is a useful idea. But it tests the evaluator's attacks, not whether a monitor recognises its own family's output.
- No mention of signal-removal defences (paraphrasing, canonicalisation). Collusion is treated as something to *test for*, not to *prevent*.

## Relevance
- **OQ2 (is monitor decorrelation verifiable?): no.** An evaluator states the need: check shared "training data or lineage" and "model family bias". It also says plainly that the science to verify monitor trust "does not yet exist". That is a statement of the gap OQ2 names, from an organisation that would run the check.
- **OQ4 (copies vs different models): no.** It treats shared lineage as a risk factor without evidence.
- **For the follow-up:** the "re-sweep with a different monitor and inspect disagreements" step (Claim 5) is a practical form of the cross-family check. A kinship result (same-family monitors more lenient on same-family agents) would tell evaluators which re-sweep monitor to choose.
- **For A:** background. A's honeypot-versus-attack design is the kind of "untrusted monitoring evaluation" Claim 3 calls for.
