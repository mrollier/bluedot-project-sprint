# Mitigating collusive self-preference by redaction and paraphrasing
Taslim (Mahbub) (2026-03-07), LessWrong post (via the GreaterWrong viewer). https://www.lesswrong.com/posts/xSJuJBYCFQhAHRNJm/mitigating-collusive-self-preference-by-redaction-and. Saved copy: [taslim2026-self-preference-redaction.html](../papers/taslim2026-self-preference-redaction.html)

This is a short (5-minute) blog write-up of the same study as [Mahbub and Feng 2025](mahbub2025-authorship-obfuscation.md) (arXiv:2512.05379, AAAI 2026), by its first author. The saved copy has the full text but none of the figures, so no number in the figures can be read. Read the paper's note for the numbers; this note records only what the post adds or frames differently.

## Summary
The post frames harmful self-preference in pairwise reward modelling (a judge preferring its own wrong answer over another model's right one) as **collusion**, and links it to untrusted monitoring: an agent can embed cues for its monitor, and with a restricted channel it can still use steganography or Schelling points. The experiment is the paper's QuALITY study: two-word synonym replacement in the judge's own answer ("redaction"), and the judge paraphrasing the competitor's answer ("judge paraphrasing").

Same results as the paper, in words:
- Redaction lowers self-recognition and raises judge accuracy on harmful cases. Judges are more sensitive to perturbations of their *own* text than to perturbations of others' text, which the post reads as evidence of self-specific cues.
- Judge paraphrasing *increases* self-recognition and harmful self-preference. The post names the mechanism "shared belief": with style removed, the judge picks the answer it agrees with.
- In the cross-reason test, the three stronger judges switch towards the competitor's correct label when it is paired with their own reasoning; the two weaker ones do the opposite.

What the post adds beyond the paper's main text:
- With 4 extra judges against the 5 original models, 6 of 9 judges gain overall accuracy (harmful plus legitimate cases) under redaction.
- A comparison: a steering-vector method from other work flips legitimate self-preference from 0.47 to 0.93, which the post reads as risking about half of correct decisions; redaction does not.
- Open questions: standardisation pipelines that leave no stylistic cues, and how to counter self-preference that comes from shared belief rather than style.

## Key numbers
- Two words replaced per answer (n = 2).
- 6 of 9 judges improve in overall accuracy under redaction.
- Steering-vector comparison: legitimate self-preference 0.47 → 0.93 (another paper's result, quoted).

## Critique
- The paper's critique applies (style neutralisation assumed, not measured; one right and one wrong label per pair builds the content signal in; numbers mostly in figures). See the [paper's note](mahbub2025-authorship-obfuscation.md).
- The post has no code experiment; the paper's MBPP+ restyling arm is not mentioned.
- Calling harmful self-preference "collusion" stretches the term: there is no partner, no planted cue and no intent, only a judge favouring its own answer.

## Relevance
**Same study as `mahbub2025-authorship-obfuscation`.** It adds no new evidence for A. Its value is the framing, stated by the author: once a rewrite removes style, recognition falls back on *what* is said ("shared belief"). That is the text version of A's limit (the loop rule removes how code is written, not which solution was chosen) and of the follow-up's question. The post's call for "standardisation pipelines that reduce the answer to have no stylistic cues" is what A's rule is, for one feature of code.

**The 3 Dec line holds.** "Perturbation reduces self-recognition-driven collusion but can be hard to eliminate; text, pairwise reward modelling" matches the post. Coded like the paper (OQ5 partly), as for the `skaf2025`/`mccarthy2025` pair.
