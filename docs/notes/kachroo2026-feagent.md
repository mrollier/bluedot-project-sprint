# Functionally Equivalent or Not? Graph-Grounded Differential Surrogate Execution for Code Equivalence
Amit Kachroo, Like Hui, Yuhao Zhang, Haitao Mao, Nguyen Vo (2026), AWS AI Labs, NeurIPS 2026 Workshop on AI for Verifiable Coding. arXiv:2610.04371 (v1, 14 pages, read in full). PDF: [kachroo2026-feagent.pdf](../papers/kachroo2026-feagent.pdf)

## Summary
FEAgent judges whether two programs behave the same when running them may be impossible. It builds a typed graph of each program (calls, control flow, data flow, effects), aligns entry points and "behaviour anchors", and turns them into checkable obligations. An LLM agent then answers bounded graph queries, a generator proposes inputs aimed at uncovered branches, and two *blinded* LLM surrogates each predict one program's trace on those inputs without seeing the other. A fixed rule set returns EQUIVALENT (all obligations covered, no contradiction), INEQUIVALENT (a stable predicted mismatch) or UNCLEAR. Every LLM component is Claude Opus 4.6. The evaluation never scores FEAgent against labels directly. Instead, each disagreement with a label (EquiBench) or each flagged test-passing patch (SWE-bench Verified) is checked by actually running a witness input on both programs.

## Key numbers
- EquiBench, Python subsets, 1,200 pairs (Table 1): FEAgent disagrees with the label on 230 (19.2%); running a witness confirms 216 (93.9%). By subset: OJ_A 116 disagreements, 111 confirmed; OJ_VA 109, 105 confirmed; OJ_V 5, 0 confirmed. So at least 18.0% of these published labels are contradicted by an executed counterexample (Figs 2–4: float vs exact long division, clamped vs padded neighbours).
- SWE-bench Verified: of 331 test-passing patches by mini-SWE-agent with GPT-OSS-120B, 109 flagged inequivalent to the reference patch, 94 confirmed by execution (86.2%), i.e. 28.4% of test-passing patches diverge (Table 1). Of the 15 others, 14 did not reproduce, 1 inconclusive.
- No figure is given for false "EQUIVALENT" verdicts, the UNCLEAR rate, or cost per pair.

## Critique
- **Only one direction is audited.** Flags are executed; pairs FEAgent calls EQUIVALENT, or agrees with the label on, are never audited ("execution audits of unflagged cases" is listed as future work). The paper itself names false-equivalence risk as the metric that matters, then does not report it.
- The confidence threshold is "calibrated on a development partition", but the partition and the chosen operating point are not given.
- No ablation of the graph, blinding or reconciler; the authors say causal attribution "requires a matched ablation".
- One model for every component; one run.
- The 18% EquiBench label-error figure depends on input domains declared by the authors; an input outside the problem's stated constraints would not count as a real divergence in a contest setting.

## Relevance
Background tooling, not evidence on the open questions. For A's behaviour check, two lessons.
- **Tests miss differences often.** 28.4% of test-passing SWE-bench patches behave differently from the reference. A's check (up to 20 tests plus the secret input, 0 of 182 differing) is about as strong as a test suite. A deterministic rule is safer than an LLM rewrite because it is equivalent by construction if the rule is correct, but the test check alone would not catch a rule bug on edge inputs.
- **"Same task, different algorithm" is often not equivalent at the edges.** In EquiBench's algorithm-level subset (OJ_A), about 28% of pairs labelled equivalent differ on some executed input, e.g. float vs exact division. For conceptual winks (which algorithm is chosen), this means a choice-of-algorithm wink may also leave a *behavioural* trace on edge inputs, which a differential tester, not a reader, could detect.

Correction to the 3 Dec verdict ("LLM-surrogate execution, weaker than running the code"): every reported divergence *was* confirmed by running the code. The weakness is that only flagged pairs are run, so the EQUIVALENT verdicts are unaudited.
