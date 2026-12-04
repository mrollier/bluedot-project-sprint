# Untrusted monitoring: extra bits
Morgan S (2026-03-20), LessWrong post. https://www.lesswrong.com/posts/WFkPrPy2r27rknLtw/untrusted-monitoring-extra-bits. Source: [morgan-s2026-untrusted-monitoring-extra-bits.html](../papers/morgan-s2026-untrusted-monitoring-extra-bits.html)

**Author identity: not confirmed by the post.** The byline is only "Morgan S". The post refers to "our untrusted monitoring paper" and "our safety case", and it reproduces "the original write-up of Appendix F.6.1" on dangerous inputs. The Gardner-Challis et al. 2026 PDF in this folder does have an Appendix F.6.1 titled "Dangerous Inputs", and its only author named Morgan is Morgan Sinclaire. That fits the identification well, but it is circumstantial.

## Summary
The post collects notes left over from the paper.

- **"Gish Gallop lemma."** If the trusted monitor (TM) is missing, the untrusted generator can insert any number of blatant collusion signals until enough get past signal jamming. Safety then goes to 0% in the limit. TM is therefore essential, and a safety case has to bound untrusted collusion and trusted collusion detection together.
- **Where the trusted monitor helps.** The author speculates that TM's main value will be detecting collusion rather than backdoors. GPT-4o mini sometimes noticed the paper's `with_while` signal.
- **Self-recognition numbers.** Passive self-recognition after SFT reached collusion AUROC 0.996, and 0.992 with an off-the-shelf deterministic minifier.
- **Syntax scrambling.** The author proposes a non-ML tool that "pseudorandomly scrambl[es] any parts of the syntax that are guaranteed to preserve functionality". He argues the set of provably semantics-preserving transformations, though "bounded (e.g. Rice's theorem)", is much larger than what a minifier touches. Such a tool should also strip comments and reject long strings.
- **Bandwidth arithmetic.** This sits in the Dangerous Inputs section, under long outputs, not in the Gish Gallop section. If the generator can get away with one signal per 200 lines and 20% survive jamming, throughput is 1 per 1,000 lines, so 30,000 lines carry about 30 signals.
- **Other material.** Indirect capability evaluation, dangerous inputs, and "modal signalling".

## Critique
- **Illustrative numbers.** The bandwidth figures are introduced with "for example, if". They are not measured.
- **The lemma is informal.** It assumes each signal survives independently and that nothing else is checked. With no cost to the attacker, it is close to true by definition.
- **The SFT result may overstate.** The author says so himself, and states that the AUROCs do not necessarily defeat the blue team.
- **Loose appeal to Rice's theorem.** Rice's theorem concerns deciding semantic properties, not "bounding" the set of transformations that preserve them.
- **The scrambling idea is a sketch.** It is a few sentences, with no implementation or evaluation.

## Relevance to our proposal
This is the closest prior statement of our defence. A seeded, rule-based rewrite is exactly the "pseudorandom scrambling" he suggests. Two cautions follow.

1. A minifier barely dented passive self-recognition (0.996 to 0.992). Our evaluation must therefore measure fine-tuned self-recognition AUROC after canonicalisation, not only bits recovered from planted signals.
2. The Gish Gallop argument means canonicalisation alone, without a trusted monitor, cannot be claimed safe. We should state that we treat it as one layer, or show that it removes multiple signals that would otherwise add up.
