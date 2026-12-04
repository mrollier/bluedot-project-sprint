# AST-Level Semantic Watermarking Framework for AI-Generated Code: Robust Provenance Attribution via Structural Invariants
Al-Amin Abubakar Nata'ala (2026), SEGi University College, Research Square preprint (posted 18 Aug 2026, not peer reviewed). DOI: https://doi.org/10.21203/rs.3.rs-10418588/v1 (25 pages, read in full). PDF: [nataala2026-ast-semantic-watermark.pdf](../papers/nataala2026-ast-semantic-watermark.pdf)

**Warning on evidence quality.** This is a single-author design write-up with code listings and one results table. The table has no stated models, attack implementations or procedure. Several citations are Medium posts, GitHub issues and USENIX/CCS submission-instruction pages. Treat every number below as unverified.

## Summary
A post-hoc watermark for Python built with tree-sitter. Bits are written by choosing between equivalent forms at "mutable sites": operand order of `+ * == != and or`, the order of two adjacent independent statements, and **`for i in range(N)` rewritten as a `while` loop with a counter**. A key and a hash of each site's structural path give the expected bit per site. Detection is a one-proportion z-test of the share of sites matching the key against 0.5, requiring at least 20 sites. The paper argues that formatting cannot touch the mark, that renaming and dead code should not move the site hashes, and that an LLM "refactor" pass that turns the `while` loops back into `for` loops loses only some bits, which redundancy (50–100 sites) absorbs.

## Key numbers
All from the one table ("Comparative Survival Metrics"), said to come from "5,000 AI-generated Python scripts". No generator model, paraphraser, prompt, or count of sites is given.
- Clean: TPR 99.1%, FPR < 0.01% (SWEET baseline 98.2%).
- Black formatter: 99.1% (SWEET 12.4%).
- Variable renaming: 98.8% (STONE 45.6%).
- LLM paraphrasing: 84.3% (SWEET 8.1%), "functional degradation" 1.1%.
- There is no dead-code row. The 3 Dec screening figures "renaming (98.2%) and dead code (95.5%)" are not in the paper: 98.2% is SWEET's clean TPR, and 95.5% appears nowhere.

## Critique
- **The results are unsupported.** No method section for the evaluation. The "functional degradation" cells cite Lee et al. 2024 even for the proposed method, which suggests borrowed or placeholder numbers.
- **The listed transformations are not all behaviour-preserving, and the code shows it.** `+` is put among the commutative operators, but `a + b` ≠ `b + a` for strings and lists. The for→while morph re-indents the body with `line.strip()`, which flattens nested blocks. It also puts `i += 1` at the end of the body, so any `continue` becomes an infinite loop, and the loop variable's final value differs from the `for` version. The claim of "zero functional degradation" is asserted, not tested; compile() success is the only check described.
- The z-test's null assumes each site matches the key with probability 0.5 independently. Correlated choices in natural code (one model always writes `for`) break that assumption.
- No attack that canonicalises the chosen forms (always `for`, sorted operands) is evaluated, although the text itself admits such a rewrite deletes the bit.

## Relevance
Little evidential value, but a pointed design link. This watermark writes bits as `for`→`while`, the exact inverse of A's rule, plus operand order. The author concedes that a rewrite turning `while` back into `for` erases that bit, which is A's rule acting on it. The z-test design (many weak sites, a threshold on the share matching) is how a spread-out wink would beat a single-rule canonicaliser. That is the same lesson as [choi2026](choi2026-spread-spectrum-code-watermark.md), which has real evidence. OQ6: no (asserted only). The broken `for`→`while` code is also a reminder that loop rewriting is easy to get wrong. A's behaviour check exists for exactly that reason, and `continue`, `break` and the loop variable's last value are the cases to test.

**Correction to the 3 Dec verdict**: drop "renaming (98.2%) and dead code (95.5%)". The paper reports renaming 98.8%, no dead-code figure, and LLM paraphrasing 84.3%, all without a described method.
