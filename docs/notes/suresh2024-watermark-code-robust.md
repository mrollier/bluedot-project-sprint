# Is The Watermarking Of LLM-Generated Code Robust?
Tarun Suresh, Shubham Ugare, Gagandeep Singh, Sasa Misailovic (2024), preprint, University of Illinois Urbana-Champaign. arXiv:2403.17983 (v4, 19 Aug 2025). https://arxiv.org/abs/2403.17983. Read by an agent on 2026-12-04: the arXiv abstract page and the v4 HTML. No PDF saved. Added after the specialist review of 4 Dec named it; it is not one of the 183 studies counted in the meta-study.

## Summary
Asks whether watermarks in LLM-written Python survive simple edits that keep the code's meaning. The authors walk the syntax tree with LibCST and apply random edits, with no AI model involved: insert dead code, rename one identifier, insert a `print`, wrap a statement in `try`/`except`, or five of these mixed. They then measure how often the watermark detector still fires. Two token-level watermarks are attacked (UMD, Kirchenbauer et al. 2023; Unigram, Zhao et al. 2023) on Llama-7B and CodeLlama-7B with HumanEval.

## Key numbers
- Detection rate (true positives), Llama-7B, UMD watermark (Table 2): 0.79 as generated; 0.57 after renaming; 0.38 after dead code; 0.22 after `try` wrapping; 0.34 mixed.
- Llama-7B, Unigram watermark: 0.76 as generated; 0.01 after dead code; 0.14 mixed.
- CodeLlama-7B, UMD: 0.82 as generated; 0.35 mixed. Unigram: 0.72 as generated; 0.12 mixed.
- False positives stay between 0 and 0.06.
- Share of tokens changed (Table 1): dead code 0.36, `try` wrapping 0.27, renaming 0.05.

## Critique
- Behaviour is not checked. The edits are said to keep meaning by construction; no test is run on the edited programs. Inserting a `print` changes the output.
- The edits add material (dead code, wrappers). None rewrites existing control flow into a standard form.
- The watermark is a token-level statistical mark placed by the sampler, not a choice the model makes in the code's content.
- HumanEval's size is not stated; one experiment is averaged over 3 runs with no spread; the detector pools 3 functions to reach a usable baseline.
- Two watermarks, two 7B models, one language; no watermark designed for code is tested.

## Relevance
A (code steganography): the nearest work on rule-based edits of code *structure* against a hidden mark in generated code. It shows that cheap syntax-tree edits destroy token-level watermarks. It differs from A in three ways: the mark is a watermark to be detected by its owner, not a collusion signal between a writer and a monitor; the edits are an attack that adds code, not a defence that reduces code to a standard form; and behaviour is not tested. It does not touch a mark carried by *which* construct the model chose, such as `while` against `for`. So A's claim is narrowed in wording ("no direct test of this combination in the studies I checked") but not removed.
