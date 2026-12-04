# An overview of areas of control work
Ryan Greenblatt (2025-04-09), Redwood Research blog post (also on LessWrong). https://blog.redwoodresearch.org/p/an-overview-of-areas-of-control-work. Source: [greenblatt2025-areas-of-control-work.html](../papers/greenblatt2025-areas-of-control-work.html) (post body via the Substack API; about 8,200 words, read in full)

## Summary
A research agenda in three parts: control settings, control-relevant capabilities and model properties, and countermeasures studied on their own. Most of it is outside this project's scope. The parts on collusion pose, as open research questions, several of this project's open questions:
- **Self-recognition:** "How good AIs are at recognizing their own outputs/actions for the purposes of collusion: When is this robust to paraphrasing? Can AIs do this reliably enough that adversarially evaluating/training untrusted monitors won't work well?"
- **Schelling points:** "Can they otherwise coordinate around Schelling points that aren't obvious to humans?"
- **Single-bit steganography for collusion:** it needs a low bit rate but "very reliably" few false positives, so the monitor survives adversarial evaluation, and a high enough true-positive rate.
- **Collusion strategies:** "They could collude on inputs, steganographically encode a single bit signal in outputs, or utilize their ability to recognize their own generations. How well can AIs carry out collusion given various countermeasures? ... What do the scaling laws of collusion look like?"
- **Countermeasures:** "Measures for eliminating or detecting steganography: This includes paraphrasing, steganography detection, and various types of regularization." "Collusion busting ... is a pretty important countermeasure" but is left to [Shlegeris 2024](shlegeris2024-preventing-collusion-untrusted-monitors.md).
- **Monitor control over its own outputs:** a model trained to report its own bad actions is "a version of untrusted monitoring where collusion is trivial". How well can it still lie when told to?

## Key numbers
- None. It is an agenda.

## Critique
- A list of questions with short justifications. It makes no claims that could be checked.
- It names paraphrasing as the steganography countermeasure but does not mention deterministic or rule-based rewriting. Neither does the companion countermeasure list ("An overview of control measures", 6 Apr 2025, grepped in full but not noted). It offers only "various paraphrasing methods" and adds that models may infer their own latent state from long outputs because "LLMs just naturally end up recognizing their own cues".

## Relevance
- **It confirms that the project's open questions are on Redwood's open list as of April 2025.** Self-recognition robust to paraphrasing is A's question in the self-recognition form (OQ5/OQ6). Schelling points that are not obvious to humans is the follow-up's question (OQ4). Single-bit reliability is the honeypot-versus-attack bar that A's 2% budget measure tests. None is answered here.
- **OQ3 (do other collusion signals work as well?): no.** It lists collusion on inputs, single-bit steg and self-recognition as alternatives, and asks how they fare against countermeasures. **OQ5: no.** It asks when self-recognition is robust to paraphrasing. **OQ6: no.** Its rewriting countermeasure is paraphrasing; a deterministic rewrite does not appear. That gap is consistent with A's novelty claim.
- **For the follow-up:** the "scaling laws of collusion" question fits a kinship design that varies writer and monitor across model sizes and families.
