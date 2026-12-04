# From compile to decompile: efficient watermark removal via source-to-source transformations (从编译到反编译: 基于源码级转换的高效水印去除方法)
Hao Huang, Ruihua Zhou, Jiatang Luo, Xiaohuan Ma, Yunpeng Li, Yuling Liu (2025), Institute of Information Engineering, CAS. Scientia Sinica Informationis 55(11): 2886–2901 (special issue on data security in AI applications; received 30 May, accepted 25 Sep, online 6 Nov 2025). DOI: [10.1360/SSI-2025-0255](https://doi.org/10.1360/SSI-2025-0255). In Chinese with an English abstract; read in full (16 pages). PDF: [huang2025-demark-compile-decompile.pdf](../papers/huang2025-demark-compile-decompile.pdf)

## Summary
DeMark removes watermarks from LLM-written C++ in three stages:
1. compile with GCC 11.2 (C++17, `-O0` in the main runs);
2. decompile with IDA Pro 9.0. A stack-based walk of the call graph (Alg. 1) collects every user function, and a string-replacement pass (Alg. 2) removes decompiler noise such as `std::operator<<<...`;
3. send the pseudocode to an LLM (Doubao-1.5-pro-32k) with four "refactor for readability" prompts (Table 1), each ending "Output only the refactored C code".

The watermarks attacked are three token-level, generation-time schemes: KGW, Unigram and SWEET (γ=0.5, δ=2.0, z=4.0). They are planted by Llama-3.1-8B and StarCoder2-15B on 161 MultiPL-E C++ prompts. DeMark is compared with two baselines: Suresh et al.'s AST refactoring attack (renaming, dead code, prints, try-catch) and round-trip translation through Python, Java or C# by the same LLM. DeMark lowers AUROC most often, but not always. SWEET keeps much of its signal: AUROC 0.80 on Llama.

## Key numbers
- Llama-3.1-8B (Table 2), AUROC origin → refactor → DeMark: KGW 0.945 → 0.778 → 0.660 (TPR 0.888 → 0.280 → 0.137); Unigram 0.575 → 0.445 → 0.259 (TPR 0.174 → 0.012 → 0.000); SWEET 0.980 → 0.826 → 0.800 (TPR 0.957 → 0.484 → 0.478). FPR given only as "< 0.10".
- StarCoder2-15B (Table 2): KGW 0.985 → 0.772 → **0.821** (DeMark is *worse* than the refactor baseline); Unigram 0.930 → 0.769 → 0.752; SWEET 0.970 → 0.809 → 0.624.
- Headline drops (§4.2.2): KGW −30.16%, Unigram −54.96%, SWEET −18.37% AUROC (Llama).
- Round-trip translation (Table 3, Llama, SWEET AUROC): via Python 0.869, Java 0.872, C# 0.879, vs DeMark 0.800. Python as the pivot strips more than Java or C#.
- Optimisation level (Table 4, Llama): KGW AUROC 0.660 / 0.650 / 0.664 / 0.655 at −O0/−O1/−O2/−O3; SWEET TPR 0.478 → 0.379. The compiler's optimisation adds little.
- "PASS@1" rises from 49.7 to 90.7 (KGW, Llama) and from 14.9 to 92.5 (KGW, StarCoder) after DeMark. §4.2.3 defines it as the rate of code that compiles, not test pass rate.

## Critique
- **The LLM does the last rewrite, and there is no ablation without it.** Every DeMark number is compile → decompile → LLM. Nothing shows how much the deterministic part removes by itself. The authors themselves credit the LLM's "style canonicalization" (§4.2.5) for flattening the differences between optimisation levels.
- **Compiler optimisation is not what removes the signal.** The method section lists dead-code elimination, inlining, loop unrolling and constant folding, but the main runs use `-O0`. Table 4 shows `-O1` to `-O3` change AUROC by ≤ 0.015 for KGW.
- **Functional equivalence is asserted, not measured.** The "theoretical guarantee" (§3.2) chains three claims: compilers preserve semantics, decompilers "aim to", and the LLM "is instructed to". The quality metric checks compilation only. A rise from 14.9% to 92.5% means the LLM rewrote, and sometimes repaired, much of the code. So the output is not "the same program with the watermark removed".
- **The watermarks are not the kind the 3 Dec verdict says.** KGW, Unigram and SWEET are token-distribution watermarks. None is built from semantics-preserving transformations (SrcMarker-style), so the claim to beat "complex semantic-preserving transformation" watermarks is not tested.
- The claim "best in all experiments" (Table 2 caption) is contradicted by StarCoder KGW. AUROC below 0.5 (Unigram 0.259) means the detector is inverted, not blinded. The paper does not say whether clean code was also passed through DeMark before scoring.
- Single run, 161 prompts, no intervals, exact FPR not given; commercial decompiler; C++ only. Table 4's caption says "success rates (%)" but the cells are AUROC, TPR and pass rates.

## Relevance
A watermarking mirror paper. The rewrite is the attack, and the signal is a token-level watermark, not a collusion signal.
- **For A's rule (OQ6, partly; confounded).** A compile→decompile normaliser is a natural extreme of "deterministic canonicaliser": names, comments, formatting and much syntax are rebuilt from a lower-level form. But this paper cannot say how strong it is without an LLM, because the LLM stage is never removed. Its evidence is the same as for an LLM paraphraser: token-level signals fall a lot (KGW TPR 0.89 → 0.14), and a code-aware one (SWEET) keeps AUROC 0.62–0.80. For Python, the analogue (compile to bytecode, then decompile with a tool such as pycdc or decompyle3) depends on the Python version and tends to break. `ast.unparse` after a fixed rule set, as A does, is the practical deterministic version. Cost: no test-based equivalence check, so no number to compare with A's a02.
- **For conceptual winks (OQ5, no).** Not tested. A decompiler rebuilds the same algorithm from the binary, and the LLM stage is told to keep functionality. So a solution-choice wink (which algorithm, which decomposition) should survive. SWEET's relative survival hints that signals placed where the code has real choices last longer, but SWEET is still token-level.
- Useful as a baseline idea for the follow-up: a "maximal" canonicaliser arm, which would need an ablation without the LLM stage.

**Correction to the 3 Dec verdict.** The verdict said it "strips watermarks built on semantics-preserving transformations; the strongest canonicaliser seen". Instead:
- it attacks token-level KGW, Unigram and SWEET, not transformation-based watermarks;
- its last stage is an LLM rewrite, so it is not a deterministic canonicaliser;
- it only weakens the watermarks. SWEET keeps AUROC 0.80 on Llama, and on StarCoder KGW, DeMark (0.821) does worse than the AST refactor baseline (0.772).
