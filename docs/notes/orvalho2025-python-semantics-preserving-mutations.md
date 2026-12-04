# Are Large Language Models Robust in Understanding Code Against Semantics-Preserving Mutations?
Pedro Orvalho, Marta Kwiatkowska (2025), University of Oxford; no venue stated (arXiv v3, cs.SE, May 2026). arXiv:2505.10443. PDF: [orvalho2025-python-semantics-preserving-mutations.pdf](../papers/orvalho2025-python-semantics-preserving-mutations.pdf)

## Summary
Nine LLMs (seven open models, plus GPT-5.2 and Gemini-3) predict program outputs on LiveCodeBench (479 programs) and CRUXEval (800). Experts labelled the reasoning traces blind to model identity: 10–55% of correct answers rested on flawed reasoning. Five semantics-preserving mutations then change accuracy a lot. Loop unrolling costs 20–70 points, with the closed models among the worst hit. Renaming mostly helps the open models but costs Gemini-3 31.9 points.

## Critique
- Semantic preservation is checked only by tests: a mutant is kept if it passes the benchmark's assertions. There is no proof.
- The paper describes the mutations only briefly. It does not say how they handle `continue`, `for`-`else`, iterators or comparisons with side effects. A naive for-to-while rewrite loops forever on `continue`.
- "Correct only after mutation" counts a success if either of up to two variants is right. That is a pass@k effect, with no baseline that just resamples the unmutated program.
- No temperature or repeated runs are reported. GPT-5.2's baseline is 97.5% in Table 1 but 97.1% in Table 2.
- The task is output prediction, not detecting hidden signals.

## Relevance to our proposal
- **The five mutations:**
  - renaming variables, arguments and functions to fresh, non-clashing names, consistently per scope;
  - comparison mirroring (`a == b` to `b == a`);
  - if-else swap with a negated condition;
  - for-to-while using an index, `len()` and subscripting;
  - partial unrolling of the last one or two `while` iterations.
- **Canonicaliser rules:** renaming matches our alpha-renaming. Mirroring and the if-else swap suggest rules that fix one operand order and one branch polarity.
- **Randomisation moves:** mirroring and the if-else swap are cheap. Pitfalls:
  - mirroring is not exactly equivalent with custom `__eq__`/`__lt__` or with side-effecting operands;
  - renaming arguments breaks keyword calls (the benchmark tests call `f(n=1, ...)`);
  - for-to-while fails on anything that is not a sequence.
- **Monitor cost:** unrolling and for-to-while may hurt the monitor's understanding about as much as they disrupt the colluder's signal. Avoid them.
- **Code:** no code, repository or tool is released.
