# Scalable AI Safety via Doubly-Efficient Debate
Jonah Brown-Cohen, Geoffrey Irving, Georgios Piliouras (2023), Google DeepMind preprint; the 2025 follow-up cites it as ICML 2024. arXiv:2311.14125 (read v1, 23 Nov 2023)

## Summary
The original debate result needs debaters with unlimited compute. This paper asks what can be proved when the honest debater must run in polynomial time. The setting: a computation is a Turing machine M that can call an oracle O, which stands for human judgement. Two provers A and B exchange messages and a verifier V checks a small part. A protocol is "doubly efficient" when the honest prover runs in time polynomial in the input and the verifier makes few oracle queries, ideally a constant number. The honest prover must win even against a dishonest prover with unlimited compute (Definition 4.1).

The main results say that any polynomial-time computation whose every step a human could check can be verified with a constant number of human judgements. The simplest protocol uses cross-examination: A writes out the whole transcript of M, B points to one step it says is wrong, and V checks only that step. When human judgement is noisy (a stochastic oracle), the result needs an extra condition, K-Lipschitzness, and the number of human queries grows as K².

The price is that the honest debater writes out the entire human-checkable argument. There is no recursion, so no zooming in on a small part of a huge implicit argument. I read Sections 1 to 8 on 24 Nov 2026 from the arXiv PDF. I did not read the appendix proofs.

## Key numbers
- **Notation.** A (P_time, V_time, q)-debate protocol has provers running in time P_time and a verifier running in time V_time and making q oracle queries. T is the running time of M, S its space, l the length of an oracle query.
- **Theorem 5.1 (deterministic, no cross-examination).** A language decidable in time T and space S has a (O(T log T), O(S log T), O(1))-debate protocol. The protocol is bisection: A states a middle configuration, B picks a half.
- **Theorem 5.3 (deterministic, cross-examination).** Time T with queries of length l gives a (O(T log T), O(l log T), O(1))-debate protocol.
- **Definition 6.1 (K-Lipschitz).** M is K-Lipschitz at O if, for any other oracle O′, the largest change in P[M(x) = 1] is less than K times the largest change in any single oracle answer probability. "Observe that every time-T stochastic oracle machine is K-Lipschitz for K = O(T)."
- **Why the condition is needed (Section 6).** "changes on the order of O(1/T) in the oracle's distribution may add up to an O(1) difference in the final output probability over the course of a time T computation."
- **Theorem 6.2 (stochastic oracle).** A K-Lipschitz machine has a (O(K² T log T), O(K² + l log T), O(K²))-debate protocol with cross-examination, completeness 3/5 and soundness 2/5. The protocol runs for T rounds, one per transcript bit; B may abort at one round; V then draws r = 192·d²·log 100 samples with d = ⌈150K⌉ (Figure 1).
- **When it helps.** "Theorem 6.2 delivers non-trivial savings in verifier time and query complexity whenever K = o(√T)." The interesting case is K = O(1).
- **Theorems 7.1 and 7.2.** The same bounds when A first proposes a witness (a solution plus its justification), for NP and MA with a human oracle.
- **Formal check.** Theorem 6.2 is formalised in Lean 4. The paper says the algorithm formalised differs in details and "if unsure, trust the formalized constants".

## Critique
- The results cover only computations with a polynomial-length transcript a human could check step by step. The paper names this as the main limitation and as an open problem ("The Power of the Provers").
- It avoids the obfuscated arguments problem by giving up recursion, not by solving it. Section 8 says an intermediate model is an open question.
- The oracle is assumed to be right, up to independent noise. Systematic human error is an open problem ("The Power of the Verifier").
- K is a property of the whole computation and the paper gives no way to estimate it for a real argument. The bound K = O(T) is useless, since K² then exceeds T.
- No experiments.

## Relevance to project D
K-Lipschitzness is a sensitivity condition: it bounds how far the conclusion can move when every human judgement feeding it moves a little. In a tree-shaped argument that total is, roughly, a sum over leaves of the influence each leaf has on the root, which is the same kind of sum that Heckett's "branching × attenuation" controls. So the question "is K small?" and the question "does influence fade faster than the argument branches?" are close relatives. This is my reading; the paper has no graph and says nothing about hubs. A hub result from the factor-graph model would at most suggest where K comes from in a concrete case.
