# DIFUZZI: A Differential Fuzzing Tool for Code Functional Similarity Assessment
Simantika Bhattacharjee Dristi, Matthew B. Dwyer (2026), University of Virginia, tool-demo paper (no venue stated). arXiv:2610.38337 (v1, 4 pages, read in full). PDF: [dristi2026-difuzzi.pdf](../papers/dristi2026-difuzzi.pdf) Code: https://github.com/Dristi123/difuzzi_tool

Not a duplicate of [dristi2026-refactoring-equivalence-fuzzing.md](dristi2026-refactoring-equivalence-fuzzing.md). That note covers the authors' February study of LLM refactorings; this is the later, released tool that automates the same differential-fuzzing method, with its own small evaluation.

## Summary
DIFUZZI takes a reference program R, a candidate C, at least one example input and an optional task description, and estimates how often they behave the same. An LLM (Kimi K2.5 or Gemini) writes an input generator that turns fuzzer bytes into valid inputs for R. Three automatic checks follow (it compiles; it runs on 100 random byte strings; R accepts every generated input), with up to three LLM repair rounds, else the pair is reported unresolved. A coverage-guided fuzzer (Atheris for Python, Jazzer for Java) then feeds the same inputs to R and C, guided by coverage of both, until 1,000 distinct inputs or 60 s. The similarity score is the share of inputs with the same outcome (same output, or both failing); "equivalent" means score 1. Evaluation: 500 pairs from 50 tasks each of CodeContests-Python, HumanEval+, MBPP+, CodeContests-Java and HumanEval-X; each task has one single-edit mutant and one independent solution (human, or Qwen2.5-Coder-32B). Ground truth is agreement on the benchmarks' own test suites.

## Key numbers
- Spearman ρ with ground-truth similarity over all 500 pairs (Table I): DIFUZZI 0.94; Kimi K2.5 judge 0.86; Gemini 2.5 Flash 0.81; Qwen2.5-Coder judge 0.63; CodeScore 0.35. Per cell DIFUZZI 0.81–0.92.
- Non-equivalence found (Table II): mutants 100% for DIFUZZI and the two strong judges; independent solutions DIFUZZI 92%, Kimi 82%, Gemini 75%, Qwen 51%.
- Counterexample validity: DIFUZZI 100% by construction (each is executed); LLM judges on independent solutions 86% (Kimi), 72% (Gemini), 11% (Qwen).
- Mean branch coverage of references 96% (Python), 99% (Java); 8 of 459K generated inputs (<0.01%) crashed the reference.
- Implementation: ≈2,600 lines of Python; `--early-stop` returns at the first disagreement.

## Critique
- Ground truth comes from finite test suites (median 108 tests for MBPP+ to 944 for HumanEval+), so "equivalent" in the ground truth is itself an estimate; the authors say so.
- 8% of independent non-equivalent solutions are missed even here. Fuzzing is a lower bound on difference, not a proof of sameness.
- Only return values and stdout are compared; side effects (global state, files) are out of scope.
- The number of pairs where generator synthesis failed after three repairs is not reported.
- Small evaluation (500 pairs, one run each) in a 4-page demo paper; no intervals.

## Relevance
Tooling for A's behaviour check, not evidence on any open question. A's check ([report.md](../../project/report.md)) ran the 182 rule-changed APPS programs against their originals on up to 20 test inputs plus the attacker's secret input, and found 0 that differ. DIFUZZI would push that to about 1,000 coverage-guided inputs per pair with no hand-written generator, and the `--early-stop` mode gives a counterexample when a rewrite breaks a program. For a *deterministic* rewrite like A's, a proof by construction plus fuzzing is stronger than tests alone. The 92% detection rate on independently written programs, against 100% on single edits, also says that rewrites that change structure a lot are the harder case; A's `while`→`for` rule is close to a single local edit, the easy case. Reusing it needs Kimi or Gemini API access for generator synthesis.

The 3 Dec verdict ("the tool form of dristi2026") holds.
