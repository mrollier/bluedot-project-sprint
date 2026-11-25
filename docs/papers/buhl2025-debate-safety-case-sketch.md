# An alignment safety case sketch based on debate
Marie Davidsen Buhl, Jacob Pfau, Benjamin Hilton, Geoffrey Irving (2025), UK AI Security Institute preprint. arXiv:2505.03989 (read v3, 23 May 2025)

## Summary
A safety case is a structured argument that a system is safe in a given setting. This paper sketches one for an AI research agent trained by debate. It does not claim the argument works today. It lays out the claims a developer would have to defend and marks which ones have no evidence yet. The setting is narrow: a slightly superhuman agent doing AI R&D inside a company, in a sandbox, where a small number of wrong outputs can be tolerated ("low-stakes") and the agent keeps being trained during deployment.

The top-level argument has four key claims. (1) Training has reached an approximate global equilibrium of the debate game. (2) In such an equilibrium the system is wrong in at most a small fraction of cases. (3) The error rate does not drift during deployment, because of online training. (4) That error rate is safe in this setting. The sketch is written with prover-estimator debate in mind ([browncohen2025-prover-estimator-debate](browncohen2025-prover-estimator-debate.md), "forthcoming" at the time).

I read the abstract, Sections 1, 3, 4.4, 5 and 6, and the start of 4.5, on 24 Nov 2026 from the arXiv PDF. I did not read Section 2 (related work), Sections 4.3 and 4.6 (key claims 1 and 4) beyond their headings, or the full diagram in Appendix A.

## Key numbers
The paper has no measurements. What can be quoted is the structure.

- **Three key assumptions (Section 1).** Exploration guarantees; no obfuscated arguments; good human input. On the second: the protocol "requires a stability assumption – that the computation accelerated by debate is not sensitive to small variations in input probabilities – to function."
- **Stability and safety (footnote 4).** "for queries where stability does not hold, the protocol will simply return no answer, so instability does not imply false outputs. However, the protocol is not very useful if stability fails to hold for a large fraction of relevant queries."
- **What debate is compared against (Section 4.4).** A hypothetical computation M that expands the whole tree of arguments and counter-arguments and has a human judge every path. Debate is meant to give the same outputs as M at far lower cost. Key claim 2 splits into C3.4, the equilibrium "approximates big computation M", and C3.5, "Any approximate M-execution is approximately correct".
- **Claims that depend on the shape of the argument (Figure 7, Section 4.4.2).**
  - C4.4: "Truth can be approximated via a recursive tree debate process". Evidence: "Theoretical arguments". Two listed defeaters: D5.4, some true statements "cannot be argued for via recursive tree debate, e.g. rely on heuristics"; D5.5, some false claims "can be compellingly defended via recursive tree debate, e.g. by gerrymandering claims".
  - C4.6: "M is stable, i.e. minor changes to input probabilities will not substantially change the outputs of M". Its evidence box, E5.5, is empty: "We are not yet sure how to support this claim, so we leave the evidence box blank".
  - C3.4 rests on E4.3, a "Debate protocol proof". The named failure mode is obfuscated arguments.
- **Why stability is there at all (Section 4.4.2).** Training reaches only an approximate equilibrium, so debate reproduces "a slightly perturbed version of M". The authors "expect that most protocols which avoid obfuscated arguments – including prover-estimator debate - will only approximate M and so require stability."
- **Open problems (Section 5.2), five areas.** (a) Improved debate protocols: avoid obfuscated arguments; be computationally efficient; "Does not require stability"; avoid gerrymandering; avoid systematic human error. (b) Empirical testing, including "whether stability is a real problem, and whether obfuscated arguments actually emerge as predicted". (c) Exploration hacking. (d) High-stakes contexts. (e) From honesty to alignment.
- **State of evidence (Section 5.2).** "most previous experiments use the QuALITY dataset (Pang et al., 2022) and simple debate protocols with low recursive depth."
- **The authors' own verdict (Section 6).** "Overall, the argument in this sketch is not strong with current techniques."

## Critique
- It is a sketch. Several boxes are empty by design, and the one for stability is among them.
- It was written against a protocol whose main theorem was later corrected (see the version warning in the prover-estimator note). The safety case's wording of stability is informal enough to survive that, but any quantitative reading should use the 2026 version of the protocol paper.
- "Stable" is stated for the whole computation M. The paper does not say how to check it for one question, or what fraction of real research questions would pass.
- The low-stakes assumption does most of the safety work. The paper says key claims 3 and 4 break in high-stakes settings.
- The tree M is described by analogy with a Go game tree. Nothing is said about its branching, depth, or how unevenly claims are shared between branches.

## Relevance to project D
This is the clearest place where a result about argument shape could attach to a safety argument. Claim C4.6 (M is stable) has no evidence, and the open-problems list asks whether stability holds in practice. A toy result saying when one heavily used claim does or does not wreck stability speaks to the kind of evidence that box would need. The fit is loose: C4.6 concerns a Boolean computation with human-judged leaves under prover-estimator rules, and Heckett's model is a soft factor graph with omniscient debaters and a different game. Project D can motivate itself from this gap. It cannot claim to fill box E5.5.
