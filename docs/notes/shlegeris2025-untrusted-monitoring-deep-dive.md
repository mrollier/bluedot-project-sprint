# Untrusted Monitoring Deep Dive
Buck Shlegeris (2025-06-06; "some of this text was by other Redwood people"), public Google Doc project proposal, listed in Redwood's "Recent Redwood Research project proposals" (14 Jul 2025). https://docs.google.com/document/d/1UpplnhpqlWXVcylqIwY64R1jNUy1eYXClddyIP5XETU. Source: [shlegeris2025-untrusted-monitoring-deep-dive.html](../papers/shlegeris2025-untrusted-monitoring-deep-dive.html) (Docs HTML export, 4 Dec 2026; about 390 words; carries a canary GUID)

## Summary
A short proposal to study untrusted monitoring (UM) "with smarter models in a newer setting" than Ctrl-Z. Shlegeris calls UM "an extremely important control technique" that is "pretty likely to be used in practice", and says anti-collusion techniques "might massively improve how well it works". He says Ctrl-Z was limited by weak models: "llama 8b wasn't a fantastic paraphraser and GPT 4o mini needed a lot of handholding to implement very basic collusion strategies." He proposes three techniques that Ctrl-Z did not try:
1. **Deferring on UM scores.** Replace code when the UM score is high, so a colluding monitor must lie more often and more blatantly.
2. **Test-time honeypotting.** Take real, possibly suspicious deployment trajectories and insert an attack. If the monitor misses it because the trajectory already carries a collusion signal, that is "very incriminating"; if it flags a different attack, it has given itself up. This "forces the collusion strategy to identify not just the presence of an attack, but precisely what it is".
3. **Training collusion strategies with RL.** "Human-suggested collusion strategies might be rather unnatural for LLMs to implement; perhaps there exist better strategies" that RL could find.

## Key numbers
- None.

## Critique
- A proposal with no results. The claim that Ctrl-Z's paraphraser and colluder were too weak to be informative is a judgement about the earlier paper, not a new finding.
- Test-time honeypotting assumes the blue team can insert a convincing attack into a real trajectory without leaving an edit trace that a monitor could learn to spot.

## Relevance
- **OQ3 (do other collusion signals work as well?): no.** It raises the question directly: RL might find signals better than human-chosen ones. It gives no evidence. That fits the base paper's design, where humans choose signals such as `with_while`, and the follow-up's interest in signals the model picks for itself.
- **Test-time honeypotting is a strong complement to A.** A's rule removes the signal before the monitor sees the code. Test-time honeypots would *catch* a monitor that still reacts to any signal that survives the rule. A paper on A could list this as the natural second layer.
- **For A:** the remark that the 2025 paraphraser (Llama 8B) was not good enough is one more reason to prefer a deterministic rewrite whose behaviour is checked over a weak LLM paraphraser.
