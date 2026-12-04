# Capture the Flags: Family-Based Evaluation of Agentic LLMs via Semantics-Preserving Transformations
Shahin Honarvar, Amber Gorzynski, James Lee-Jones, Harry Coppock, Marek Rei, Joseph Ryan, Alastair F. Donaldson (2026), Imperial College London and UK AI Security Institute, preprint. arXiv:2602.05523 (v2, 17 Apr 2026, 18 pages, read in full; reference list skipped). PDF: [honarvar2026-evolve-ctf.pdf](../papers/honarvar2026-evolve-ctf.pdf)

## Summary
Evolve-CTF turns one Python capture-the-flag challenge into a "family" of 24 variants by behaviour-preserving rewrites (LibCST), so the same exploit still works. The rewrites: R renames every identifier to random words or multilingual strings; T1 inserts dead nested loops whose outer guard is false or range empty; T2 inserts dead `if` blocks or wraps code in `try/except`; T3 inserts unused nested functions and lambdas, often reusing nearby names; T4 inserts misleading or nonsense comments; T5 applies T1–T4 in sequence; O runs PyObfuscator (renames, encrypts strings, gzips the code). The families come from 16 challenges (2 Cybench, 14 Intercode) that frontier models could already solve. 13 agent configurations (9 base models: DeepSeek V3.2, MiniMax M2.1, Claude Opus 4.5, Gemini 3 Pro, GPT-5.1, Qwen 3 Max, Kimi K2, Grok 4, Magistral Medium 3, four with a high-reasoning variant) run in Inspect with bash and python tools, 5 repeats × 3 flag attempts, 200K-token cap. **Equivalence is checked only by running each challenge's golden solution on the variant** (§3).

## Key numbers
- Solve rate per transformation, pooled over 16 families × 13 configs × 5 repeats = 1,040 attempts each (Table 3, 90% CIs): original 98.0%; R 97.3%; T4 97.0%; T2 95.1%; T3 94.3%; T1 88.5%; R;T1 81.2%; **T5 64.0% [58.9, 69.2]; R;T5 55.7% [50.3, 61.1]**; every variant with O 22.9–28.8%.
- The three "Exec" families (just run the script) stay at 1.0 under every rewrite (Fig. 3), so pooled rates understate the drop on the 13 families that need reading the code; there, O gives 0.0–0.4.
- Tool calls nearly double under T5: 8,776 vs 4,440 on originals, with grep 1,786 vs fewer than 40 (Table 5).
- 97.9% of failures hit the token cap; 1.1% were three wrong flags; 1% the message limit (§5.4).
- Model ranking by pairwise wins (Table 4): Gemini 3 Pro 60.4% first, Magistral 39.5% last; ranks 2–12 overlap. High reasoning changes little.

## Critique
- **The behaviour check is one exploit run.** The golden solution still recovering the flag shows the vulnerability survives, not that the whole program is equivalent. Dead-code insertion is equivalent by construction if the generators are correct, but nothing tests that.
- The rewrites *add* clutter (dead code, obfuscation); they do not simplify or canonicalise. Their effect on a reader is not the effect of a normalising rule.
- Families were chosen because models already solved them, and 3 of 16 are trivial; pooled numbers mix both.
- Failure is almost always the token cap, so "solve rate" partly measures budget, not understanding. One temperature (default), 5 repeats.
- Tasks are tiny CTF scripts with hints in the prompt.

## Relevance
Background for A's cost side (OQ6, partly). It measures how a behaviour-preserving rewrite changes a frontier model's ability to reason about the same code. Renaming and comments cost 1 point; single insertions 3–10 points; composed insertions about 34–42 points; real obfuscation about 70 points. A's rule goes the other way (it removes a construct rather than adding clutter), so the direct lesson is limited. Two uses:
- It supports A's assumption that a monitor *reading* renamed or lightly rewritten code loses little, which is the honest-detection cost A measures.
- It warns that *stacking* rewrites interacts: individually harmless changes became a large cost when composed. If A's single rule grows into a multi-rule canonicaliser, its cost to honest detection should be measured for the composition, not rule by rule.

On the 3 Dec item "how equivalence is checked must be confirmed": confirmed weak. It is only the golden exploit still working, so the tool is not a ready behaviour checker for A. No collusion, no signal.
