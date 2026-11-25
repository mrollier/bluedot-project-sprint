# Debate update: Obfuscated arguments problem
Beth Barnes (2020-12-23), Alignment Forum post. The post credits the research to "Elizabeth Barnes and Paul Christiano"; later papers cite it as Barnes 2020 or Barnes & Christiano 2020. https://www.alignmentforum.org/posts/PJLABqQ962hZEqhdB/debate-update-obfuscated-arguments-problem

## Summary
The authors ran the debate protocol of [irving2018-ai-safety-via-debate](irving2018-ai-safety-via-debate.md) with human debaters and human judges, on physics questions. They fixed several problems with added rules (structured rounds, cross-examination, scoring rules for probabilities). One problem they could not fix. A dishonest debater can build an argument that has a fatal error, where neither debater can say where the error is. The post calls this an obfuscated argument.

An obfuscated argument has three features. It is wrong because of a small number of bad steps. It is too large to find a bad step by walking through it naively. And neither debater knows where the bad steps are, so the honest debater can only say that each step has a small chance of being wrong. The trouble is that an honest argument can look the same from the judge's seat: large, conjunctive, and attacked by an opponent who says "there is a flaw somewhere, I cannot tell you where". In the honest case every step checked is correct. In the dishonest case every step checked is almost always correct.

The conclusion drawn is a limit on what debate can verify when debaters have bounded compute. I read the whole post, including the appendix and footnotes, on 24 Nov 2026 (fetched as markdown from the Alignment Forum API). I did not open the linked argument trees or Google Docs.

## Key numbers
- **What can still be trusted ("Key takeaways").** "we can only trust arguments when we could find flaws by recursing randomly---e.g. because the argument is small enough that we could find a single flaw if one existed, or because the argument is robust enough that it is correct unless it has many flaws."
- **Complexity version (Appendix, "Original debate hope").** "if the debaters are in P then we can only trust conclusions in MA." The earlier results (PSPACE, and NEXP with cross-examination) "needed to assume that the debaters are computationally unbounded".
- **Toy example.** "Does RSA-2048 have any prime factors?" The dishonest debater picks X and claims there is no factor below X and none above X. The honest debater knows one claim is false but would have to factor the number to say which. The post says it does not believe this particular example would defeat debate; it is an illustration.
- **Honest trees are large and need extreme confidence.** In one honest argument tree, "Less than half the tree is expanded, and there are already around 30 nodes". "The largest disagreement in the leaves is ~100% vs 96%". "the judge often needs to be >=99% confident, which is probably unreasonable". In another, ">20 nodes and we have only reached a leaf in one branch".
- **Recipe (Appendix, "Formal logic example").** To defend a false F, pick A with probability 50% and claim A and A ⇒ F. Split each again with fresh 50% claims B and C. After one split exactly one of four leaves is false, each with equal probability. Repeating to any depth gives "an arbitrarily small chance of any particular leaf being false".
- **Scope of the claim.** "As far as we can tell, it's possible to construct obfuscated dishonest arguments that aren't distinguishable from honest arguments for all of the physics questions we've been studying."

## Critique
- The evidence is a handful of hand-built argument trees and informal debates. There are no win rates and no count of debates.
- The post gives no test that separates obfuscated from honest arguments, and says so. It is a statement of a problem, not a result about how often it occurs.
- "Robust enough that it is correct unless it has many flaws" is never made precise. That gap is what [browncohen2025-prover-estimator-debate](browncohen2025-prover-estimator-debate.md) later fills with a stability definition.
- Whether trained AI debaters would find these strategies is left open.

## Relevance to project D
Heckett's model cannot represent this problem: its debaters know every table and have no compute limit, so no flaw is ever hard to find. The connection is one step removed. The post says debate is safe only for arguments that are small, or robust to a few flawed steps, and robustness is a property of how the argument is put together. A hub claim that many others lean on is the plainest case of an argument that is not robust to one flaw. That is an analogy from the factor-graph result to this post, not something either source states.
