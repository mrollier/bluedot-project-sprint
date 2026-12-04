# GDM AI Control Roadmap
Mary Phuong, Erik Jenner, Laurent Simon, Lewis Ho, Rohin Shah, Sebastian Farquhar, Scott Coull (2026-06-22; blog post "Securing the future of AI agents", 2026-06-18), Google DeepMind report (v0.1). arXiv:2607.13087. https://deepmind.google/blog/securing-the-future-of-ai-agents/. PDF: [phuong2026-gdm-ai-control-roadmap.pdf](../papers/phuong2026-gdm-ai-control-roadmap.pdf) (about 18,500 words; the threat model, detection ladder and assurance sections were read in full, and the rest was searched for collusion, paraphrasing and steganography)

## Summary
Google DeepMind's plan for internal AI control. It has a threat taxonomy (TRAIT&R, after MITRE ATT&CK), two invariants (detect misaligned actions, and prevent and respond to them), detection tiers D1–D4 and response tiers R1–R3 tied to model capability, and 15 mitigations. Untrusted monitoring enters at **D4**: models that "cannot be overseen by a trusted model", can reason opaquely or steganographically, and are oversight-aware. At D4 the "two main remaining hopes for detection" are untrusted monitoring and activation monitoring. Untrusted monitoring is "using a separate instance of the untrusted model to oversee itself". The variants are a model from another family, an honesty-trained fork, and self-report. "The challenge with all these variants is in managing the risk of collusion."

The assurance section names two problems with testing an untrusted monitor on synthetic attacks:
- **Evaluation awareness:** the monitor could pass the tests and still skip real attacks.
- **Attacker collusion:** "because in untrusted monitoring both the monitor and the agent being overseen are the same model, they could collude more actively and easily, for example the attacker could insert a secret code or steganographic message telling the monitor to not flag the trajectory (Mallen et al., 2025). This strategy would likely evade our evaluations because the synthetic data we create is unlikely to contain such signals."

The proposed answers:
- "trusted paraphrasing, where a trusted model is used to strip out potential collusion signals before the untrusted monitor rates the transcript";
- a control evaluation "in which the red team plays the role of both the agent and the monitor";
- footnote 18: "Using an untrusted model from another model family as a monitor could reduce collusion."

A monitor counts as "trusted" if it is at D2 or lower "and has a low rate of verbalised collusion reasoning". That rate is a proposed metric: how often a model's chain of thought spontaneously considers not flagging the agent when used as a monitor.

## Key numbers
- None on collusion. The blog post says GDM's internal asynchronous monitoring prototype has reviewed about 1M coding-agent tasks, and that it currently uses "other, trusted AI systems as supervisors".

## Critique
- A plan with no evidence on collusion. Its central claim, that same-model monitors collude "more actively and easily", is asserted from Mallen et al. 2025 (which tests stateless strategising, not cross-model comparison).
- The cross-family monitor appears only in a footnote, with no argument for how much it would help. The reference given for the "another family" variant (Za et al. 2026) is about persuasion attacks on CoT monitors, not collusion.
- Paraphrasing is the only signal-stripping defence named. The anti-steganography ideas for inter-agent messages (footnote 24: trusted paraphrasing, restricted write locations, "only allowing human-legible communication") are labelled "speculative".
- "Verbalised collusion reasoning" as a trust criterion assumes collusion would show in the chain of thought. Kinship-driven leniency could stay unverbalised (compare [Cassel et al. 2026](cassel2026-welfare-regard.md), where in-family bias was admitted in 10% of chains of thought).

## Relevance
- **OQ4 (copies vs different models): no.** A frontier lab's plan states the premise of the follow-up: a same-model monitor colludes more easily than one from another family. It gives no evidence, and says its own evaluations would likely miss a pre-agreed signal.
- **OQ6 (deterministic rewrite as a defence): no.** The named anti-collusion defence is LLM paraphrasing by a trusted model, with "better strategies may be discovered over time". A deterministic rewrite is not mentioned. That leaves room for the follow-up to propose one.
- **OQ3 (other collusion signals): no.** "Secret code or steganographic message" is the only signal type considered.
- **For A:** related. A measures the gap the roadmap names: whether a pre-agreed signal lets a same-model monitor pass attacks while still catching honeypots. A's red-team-plays-both design is the control evaluation the roadmap asks for.
