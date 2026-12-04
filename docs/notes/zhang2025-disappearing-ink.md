# Disappearing Ink: Obfuscation Breaks N-gram Code Watermarks in Theory and Practice
Gehao Zhang, Mingzhe Li, Eugene Bagdasarian, Shiqing Ma, Juan Zhai (2025; v2 30 Aug 2026), University of Massachusetts Amherst, preprint. arXiv:2507.05512 (v2, 32 pages; main text read in full, appendices skimmed: SWE-bench extension, ideal-scheme test, defence sketch). PDF: [zhang2025-disappearing-ink.pdf](../papers/zhang2025-disappearing-ink.pdf) Code: https://github.com/zhang-ge-hao/CodeWM

## Summary
Generation-time code watermarks (WLLM/Kirchenbauer, SWEET, SynthID) all seed the next-token bias from the previous N−1 tokens, so the detector needs intact N-grams. The paper models obfuscation as a random walk over programs reachable by reversible behaviour-preserving rules. Inside each reachable set the walk forgets its start (standard Markov-chain mixing; proved). The one extra assumption, "distribution consistency", is that the detector's score has the same distribution in every such set as over all code. Under it, a sufficiently obfuscated watermarked program is detected only at the false-positive rate. Experiments use LLaMA-3.1-8B and DeepSeek-Coder-33B, HumanEval/MBPP+ (Python) and HumanEval-X/MBPP (JS), and four **off-the-shelf deterministic obfuscators** (Python-Minifier, PyMinifier, JS Obfuscator, UglifyJS), with sweeps over watermark settings.

## Key numbers
- Before attack, WLLM/SWEET/SynthID reach AUROC > 0.9 while keeping > 80% of unwatermarked Pass@1 on LLaMA (e.g. WLLM δ=4, γ=0.1: AUROC 0.97 at 84% of Pass@1).
- After obfuscation, AUROC clusters at 0.5. Python-Minifier and JS Obfuscator put *every* setting of every scheme within (0.4, 0.6); overall only 9 of 1,280 obfuscated points fall outside, none of them at ≥ 80% Pass@1 (§4.2).
- Changing N from 2 to 5 does not help: pre-attack AUROC 0.81–0.82, post-attack none above 0.6 (§4.3).
- An idealised N-gram watermark (rejection-sampled, AUROC 0.975) falls to 0.509 under UglifyJS (App. J).
- Distribution consistency holds (Anderson–Darling not rejected at 5%) in 1,557 of 1,620 equivalence sets (96.11%) sampled with their own randomised obfuscator (Table 1).
- Behaviour: three obfuscators keep all tests passing; PyMinifier breaks 0.21% (single-element tuples).
- Repository scale: 50 SWE-bench Verified tasks with Qwen3.5-35B-A3B; all seven quality-preserving settings go to AUROC ≈ 0.5 after obfuscation, 0.23 s per patch (App. M).

## Critique
- The impossibility rests on an assumption that is close to the conclusion (the detector score is independent of which equivalence set a program is in). The 96% test is with their own obfuscator, and a non-rejection at 5% is weak evidence of equality.
- Only N-gram, generation-time watermarks. The authors note that structural watermarks would also fall *if the obfuscator happens to implement the reverse rules*, but do not test that.
- The proposed defence, a watermark in the choice of third-party API calls (App. H), is pseudocode only.
- Small models (8B, 33B); results mainly as scatter plots.

## Relevance
The cleanest evidence so far that **cheap deterministic rewriting erases token-level signals in code** at almost no behaviour cost (0–0.21% broken). This is A's premise, shown for a watermark detector rather than a colluding monitor (OQ6, partly). The theory also says precisely which signals survive. A behaviour-preserving rewrite can only erase what varies *within* the set of programs its rules connect. Any property shared by the whole set survives by construction: for a rule set of renaming, dead code and syntax swaps, that includes the algorithm, the decomposition and the choice of library call. That is the formal version of the conceptual-wink worry: a rule-based canonicaliser cannot touch a solution-choice wink. The authors' own suggested fix is to watermark the *choice of API call*, a solution-level channel, though they do not test it (OQ5, no: argued, not measured). Two design notes for A:
- off-the-shelf minifiers already do much of a surface canonicaliser's job and are worth a baseline arm;
- the strong randomised walk they use is the opposite of A's design (one canonical output). Both erase surface signals, but a canonical form also removes any choice the rules cover.

The 3 Dec verdict holds (token-level signals erased, AUROC ≈ 0.5, formal model, detector not a colluding monitor).
