# Mokav: Execution-driven Differential Testing with LLMs
Khashayar Etemadi, Bardia Mohammadi, Zhendong Su, Martin Monperrus (2024; v2 2025), Journal of Systems and Software 230 (2025). arXiv:2406.10375 (v2, 42 pages, read in full; reference list skipped). PDF: [etemadi2024-mokav.pdf](../papers/etemadi2024-mokav.pdf) Code: https://github.com/ASSERT-KTH/mokav

## Summary
Mokav searches for a **difference-exposing test** (DET): one input on which two versions P and Q of a Python program give different outputs. It is given P, Q and one example input on which they agree. It runs that input on both, records the shared output and the first variable value that appears in one version but never in the other (an "execution difference", via the spotflow tracer), asks the LLM to describe each program, and asks for a new input. Every proposed input is executed on both programs; if none differs, Mokav feeds back the outputs and execution difference for the first one and asks again (default 10 rounds × 10 samples, temperature 1, GPT-3.5-turbo). The benchmark C4DET has 1,535 pairs from 221 Codeforces problems: for each author and problem, P is the author's last wrong-answer submission and Q the first accepted one, so a difference is guaranteed. QuixBugs adds 32 buggy/fixed pairs. Programs are rewritten from stdin/stdout scripts into functions.

## Key numbers
- C4DET pairs with a DET found (Table 1): Mokav 81.7% (1,255/1,535); after round 1 58.9%; Differential Prompting baseline (100 one-shot LLM tests) 37.3%; Pynguin (10 × 1,000 s of search-based tests on P) 4.9%. Problems with at least one DET: 94.1% (208/221).
- QuixBugs: Mokav 32/32, both baselines 16/32.
- Cost: 48,930 tests generated over all C4DET pairs vs 153,500 for the baseline.
- Ablations (Table 2): without the example input 26.3%; without descriptions 80.4%; without execution data 79.4%; temperature 0 with one sample 51.7%; same with CodeLlama-7B 11.4%, Codestral 64.4% (total cost 6.45 USD), GPT-4o 73.9%; default settings with GPT-4o 85.5%.
- 11.5% (178/1,535) of pairs get no DET under any configuration; the authors' reading is that these need exact arithmetic (Listing 5: `int(n / k)` vs `n // k`).
- Success falls with program length (Spearman −0.89, p = 0.0004) and with complexity (−0.63, p = 0.04); not significant for edit distance between P and Q (Table 3).
- Five repeats of the main run: 80.1–81.7% (§6.2).

## Critique
- **Only pairs known to differ are tested.** There is no set of truly equivalent pairs, so the paper measures recall of differences, not how a "no DET found" outcome should be read. For a behaviour check, "no DET" after 100 LLM tries is weak evidence of equivalence: Mokav misses 18% of real differences here.
- The differences are bugs between an author's consecutive submissions, which are often near the example input (the authors say QuixBugs DETs sit close to its example tests). Hidden, deliberately placed differences (backdoors) are a harder case and are not studied.
- Primitive inputs only (numbers, strings, lists); a custom node type needed manual work.
- Several slips: "81.7% (1,535/1,535)" (§5.1), "100% (31/32)" in the RQ1 answer, "temperature (10)". The 18.3% false-negative rate is not discussed as such.
- Data leakage is argued away rather than tested; Codeforces code is likely in training data.

## Relevance
Tooling, not evidence on any open question. A's behaviour check runs each rule-changed program against its original on up to 20 tests plus the attacker's secret input and found 0 of 182 differing ([report.md](../../project/report.md)). Mokav is a cheap LLM-guided add-on to that check: it targets the changed lines and returns a concrete counterexample when the rewrite breaks a program. The 3 Dec verdict ("reusable as a stronger behaviour check") needs one qualification: Mokav can only *refute* equivalence. When it finds nothing, that is weaker evidence than a coverage-guided fuzzer like [DIFUZZI](dristi2026-difuzzi.md), and much weaker than an argument that the rule preserves behaviour by construction. Its execution-difference idea (first variable value seen in only one version) is a nice diagnostic for loop rewrites, where the loop variable's last value can differ after a `while` becomes a `for`.
