# CLASP: Training-Free LLM-Assisted Source Code Watermarking via Semantic-Preserving Transformations
Rui Xu, Jiawei Chen, Weizhi Liu, Zhaoxia Yin, Cong Kong, Xinpeng Zhang (2025; v2 Apr 2026), East China Normal University and Fudan University, preprint. arXiv:2510.11251 (v2, 9 pages, read in full; appendix not in this PDF). PDF: [xu2025-clasp.pdf](../papers/xu2025-clasp.pdf)

## Summary
CLASP watermarks a function by applying, or not applying, one behaviour-preserving transformation per bit, chosen by an LLM (GPT-4o) from a private fixed rule set with four classes. The classes are naming style; loops (**for→while, while→for**, flatten, do-while, step increment, reverse); maths rewrites; and code organisation (swap conditions, reorder declarations, inline temporaries). Bit k = 1 means a rule of class k was applied. Extraction is **not blind**: the defender keeps the original code, retrieves the closest original for a suspect function (name, variables, structure, normalised text), and an LLM compares the two to infer which classes were applied. Tested with 4-bit marks on CodeSearchNet (Java, JS) and MBXP (C++, Java, JS, Python), against SrcMarker, CodeMark and two adapted text watermarks.

## Key numbers
- Clean bit accuracy (Table 3): CLASP 98.05% CSN-Java, 99.47–99.72% on MBCPP/MBJP/MBJSP, 97.85% MBPP (Python); test pass rate 99.31–99.87%.
- Under attack (Table 4, MBJP; my reading of the flattened table, columns: 1–3 random transformations, 25–100% variables renamed, GPT-4o rewrite): CLASP 88.84 / 86.84 / 84.46% after 1/2/3 transformations; 96.03% → 82.29% from 25% to 100% renaming; **76.93% after a GPT-4o "keep functionality" rewrite** (chance is 50%). SrcMarker and CodeMark fall to 48.8–50.1% under the rewrite.
- Python (MBPP): 93.85 / 92.96 / 90.80% after 1/2/3 transformations; 89.1–95.8% under renaming; 79.72% after the GPT-4o rewrite.
- Ablations (Table 7): extraction without the original code gives 52.01% (chance); without the fixed rule set 31.33%.
- Capacity: stays high up to 32 bits per function on MBJP while baselines fall to chance after 8 bits (Fig. 4, figure only).
- Cost: about $0.002 and 4.7 s per function with GPT-4o (Table 5).

## Critique
- **Reading the mark needs the original code.** Without it, accuracy is 52% (Table 7). The robustness comes from comparing with the original, not from the code alone.
- The attacker's "random code transformations" are not specified; no attack that canonicalises each class (e.g. always `for`, fixed naming style) is tried, though such an attack would make every class look applied or not applied.
- With 4 bits per function and 50% chance, 77–80% bit accuracy after an LLM rewrite still leaves most 4-bit messages wrong (if errors were independent, about 0.77^4 ≈ 35% fully correct; not reported).
- Table 4 is badly flattened in the PDF; the column reading above should be checked. [mohamed2026](mohamed2026-placemark-module-placement.md) quotes 76.93% as CLASP's full-renaming figure, which conflicts with my reading (renaming 82.29%, LLM rewrite 76.93%).
- Rule set private, prompts not given, one main LLM.

## Relevance
Weaker for A than the 3 Dec verdict suggested. The bits *are* carried by the choice among equivalent forms, including `for`/`while`, which is the carrier A's rule erases. But reading them depends on having the unmarked original. A colluding monitor never has that: it sees only the submitted code, the setting where CLASP falls to chance (52%). So CLASP is not a model for a wink; it shows that equivalent-form choices are easy to read *relative to a reference* and hard to read without one. Two takeaways:
- On rewriting as a defence (OQ6, partly): random behaviour-preserving edits and even a GPT-4o rewrite leave 77–94% of reference-relative bits, so rewriting erases such signals only partly unless it targets the very forms used.
- A's honeypot design is the "reference" analogue: if honeypots are built from the same task without the wink, a monitor could compare. A's rule removes the `while` difference whichever way it points.

Correction to the 3 Dec verdict ("bits carried in the choice among equivalent forms, robust to removal attacks"): robust only with the original code at hand. Without it, extraction is at chance.
