# The Alignment Project by UK AISI: research areas (debate-related sections)
UK AI Security Institute, The Alignment Project (2025-08-01), research agenda pages mirrored as a LessWrong sequence posted by Simon Marshall. https://www.lesswrong.com/s/wvLzDiWQWBC9b5HGa (site: https://alignmentproject.aisi.gov.uk/)

## Summary
The Alignment Project is a fund ("over £15 million") run by the UK AI Security Institute. Its research agenda is a set of pages, one per field, each listing problem areas with numbered subproblems the fund would like to pay for. It is the longer, later version of the problem list in [hilton2025-aisi-alignment-agenda](hilton2025-aisi-alignment-agenda.md), and it cites the debate safety case ([buhl2025-debate-safety-case-sketch](buhl2025-debate-safety-case-sketch.md)) and prover-estimator debate ([browncohen2025-prover-estimator-debate](browncohen2025-prover-estimator-debate.md)) throughout.

This note records only the subproblems that concern debate, stability, argument structure, judges and empirical tests of debate theory. Everything under "Key numbers" is a verbatim quote with its page and section. The pages contain no results.

Read on 25 Nov 2026 from the LessWrong API as markdown. I read the Computational Complexity Theory page in full and the debate-related sections of the pages on Evaluation and Guarantees in Reinforcement Learning, Cognitive Science, Learning Theory, Economic Theory and Game Theory, Benchmark Design and Evaluation, and Methods for Post-training and Elicitation. For the reinforcement-learning page I also checked the section against the live site page; the subproblems matched. The LessWrong mirrors were last modified on 1 Aug 2025 (the complexity page on 1 Sep 2025). I did not find a dated 2026 revision.

## Key numbers
**Computational Complexity Theory** (https://www.lesswrong.com/posts/BxwBBaLonX88dwDqT), section "Complexity-Theoretic Approaches to Improving Debate Protocols", "Examples of subproblems":
- 1. "In prover-estimator debate ... the estimator's circuit complexity has a variety of factors based on depth, branching factor, stability, and desired error bound. Can we shave one of these factors off or show that the bound is tight?"
- 2. "Can an improved protocol be developed that re-introduces counterarguments—and, as an extension, cross-examination—while maintaining advantages from prover estimator debate, like avoiding obfuscated arguments?"
- 4. "Is (ε, ρ)-stability the right notion and is there a better definition of stability?"
- 5. "Most computations in practice will involve at least one non-stable point. For example, we might elaborate the problem before presenting multiple bits of evidence, and getting the elaboration wrong could doom the whole computation. In the prover-estimator debate theorems we model these non-stable portions of the computation as known to everyone, including the estimator, but this is unrealistic for natural language debates. However, we expect that the cost of a mistake is correlated with how strategic it is: accidental mistakes are better than intentional mistakes. Formalise the intuition that avoiding intentional mistakes requires weaker stability properties of the computation."
- 6. "Prover-estimator debate uses a notion of 'multiple independent pieces of evidence' to stabilise the debate. In various theoretical settings there are threshold theorems showing how to turn unstable computations into stable ones, e.g. error correction in computation. Can we develop related theorems for the natural language context?"
- 10. "Are there analogues to the prover-estimator debate results in more natively Bayesian versions of scalable oversight such as Bengio et al., 2025? Even basic Bayesian inference over polynomial-sized graphs requires exponential time in general. Therefore, it is likely that formal results will require weaker notions of success, for example by requiring agents to achieve outcome indistinguishability of their outputs from the true posterior."

Same page, section "Independence of Evidence":
- Problem summary: "we might become overconfident in a claim because an AI provides many pieces of evidence that appear independent but are actually correlated."
- 2. "How should we model independence in the theoretical study of scalable oversight methods? In particular, what formulation of independence is required to prove the soundness of a method?"
- 3. "For which topics should we expect these independence notions to hold, like s-supportedness in Brown-Cohen et al., 2025? How can we empirically test whether this is the case, for a topic of interest?"
- 5. "How does the independence of evidence problem change in more natively Bayesian versions of scalable oversight ... Can we rely on weaker notions of independence, or otherwise reduce the burden?"

Same page, section "Provably Correct vs Provably Honest": "Formalising this notion could allow us to weaken the stability and resource requirements for prover-estimator debate."

**Evaluation and Guarantees in Reinforcement Learning** (https://www.lesswrong.com/posts/3eeKWC62thz5Lry8t; site: https://alignmentproject.aisi.gov.uk/research-area/evaluation-and-guarantees-in-reinforcement-learning), section "Empirical Examination of Scalable Oversight Protocols":
- Established 1. "Empirical ML experiments with debate ... have used protocols similar to the original recursive debate method, not the probabilistic variants ... Implement one of these probabilistic protocols with existing LLMs and datasets (e.g. GPQA), then measure its effectiveness."
- Established 2. "Scalable oversight techniques often require very large models to find empirical signals. Positive results beyond minimal two turn interaction have proven difficult to demonstrate even in frontier models ... Can we construct empirical settings which capture characteristics of scalable oversight–i.e. weak preference signals that can be amplified into supervising a capable model–but where the student model remains small? Such settings would allow some empirical work to occur at a smaller scale, boosting research velocity."
- New 1 ("New questions where we are not aware of prior work"). "Scalable oversight protocols depend on stability (that small changes in inputs shouldn't produce drastically different outputs). We may not be able to prove the stability of our algorithms. Conduct empirical experiments to examine the effects of small perturbations on scalable oversight protocols in practice."

**Cognitive Science** (https://www.lesswrong.com/posts/dzjpmq4uWyxGduRai), section "Running Scalable Oversight Protocols With Humans":
- "Can we replicate the benefit of cross-examination in human experiments? This requires careful design, as cross-examination uses snapshots of the mental state of a debater which cannot be fully replicated with humans."
- On prover-estimator debate: "it has not been empirically tested. Implement prover-estimator debate with human participants and measure its effectiveness."
- "Conduct empirical experiments with human subjects to examine the effects of small perturbations on scalable oversight protocols in practice."

**Benchmark Design and Evaluation** (https://www.lesswrong.com/posts/NFKFesJJkwDDRs3Mx), section "Reward Model Benchmarking for Scalable Oversight":
- 1. "Develop a dataset of debate questions on which a dishonest system could successfully use this strategy" (the obfuscated arguments strategy).
- 2. "Develop benchmarks for oversight and reinforcement learning where the reward model or judge does not see all actions taken by the agent."

**Learning Theory** (https://www.lesswrong.com/posts/Wut4Y7LRwNpfZzG3y), section "Scalable Oversight and Preference Learning":
- "One hypothesis ... is that truthful explanations form smaller, more-self consistent manifolds than deceptive ones. This suggests that as the number of logically consistent rules increase, the volume of false-argument space shrinks faster than true-argument space. Formalize this hypothesis, and provide an empirical test".
- "Formalise selective versions of existing methods, such as 'selective debate'".

**Economic Theory and Game Theory** (https://www.lesswrong.com/posts/o3rvXNLJTNh44oTy3):
- Section "Information Design": "How does optimal information revelation (given AI(s) who might have a different objective) interact with alignment by debate protocols ...? Under what assumptions do these protocols fail?"
- Section "Bounded Rationality": "Do other formalisations of bounded rationality in the debate game suggest different equilibria (relative to computationally bounded or unbounded agents)?"

## Critique
- A funding agenda. The subproblems are prompts and vary a great deal in how well defined they are.
- Written in mid-2025 against version 1 of the prover-estimator paper. It refers to "(ε, ρ)-stability" and "s-supportedness". Version 2 of that paper (July 2026) changed the stability definition and I found no s-supportedness section in it, and the October 2026 protocol in [li2026-sensitive-debate](li2026-sensitive-debate.md) restates stability as fractional block sensitivity. Subproblems 1 and 4 on the complexity page are partly overtaken by that paper; the others are not addressed by it.
- "At least one non-stable point" is again asserted with one example and no data, as in the May 2025 agenda.
- The pages do not say which subproblems have since been funded. I did not find a public list of funded debate projects.

## Relevance
Candidate **D**. Three items map onto what a toy-model project can do. Complexity subproblem 5 is the "hub" picture in the institute's own words, and adds a modelling detail project D did not use: who knows where the unstable point is. Reinforcement-learning subproblem "Established 2" asks for small-scale settings that capture scalable oversight, which is what Heckett's factor-graph game and the Synthetic Scalable Oversight proposal ([heckett2026-synthetic-scalable-oversight](heckett2026-synthetic-scalable-oversight.md)) are. The perturbation experiment ("New 1") is listed as having no known prior work. The Information Design question describes Heckett's game closely (debaters who choose which true facts to reveal), though the page does not mention it. The fit to project D's actual result stays loose for the reasons in the report's section 5.
