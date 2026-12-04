# Multi-Channel Spread-Spectrum Code Watermarking
Soohyeon Choi, Debin Gao, Yue Duan (2026), Singapore Management University, preprint (ACM template with the venue placeholders left unfilled). arXiv:2607.06009 (v1, 15 pages, read in full). PDF: [choi2026-spread-spectrum-code-watermark.pdf](../papers/choi2026-spread-spectrum-code-watermark.pdf)

## Summary
A post-hoc, keyed, training-free watermark for Python that writes a 24-bit model identifier into code by choosing among equivalent forms. Two channel families carry the bits: the naming convention of each multi-word variable (snake_case, camelCase, PascalCase, ALL_CAPS: 2 bits) and eight 1-bit structural pairs (Table 2): `x = x + 1` vs `x += 1`, `a < b` vs `b > a`, operand order in `==`, for+append vs list comprehension, if/else vs ternary, `a + b` vs `b + a`, `[]` vs `list()`, `== None` vs `is None`. Before embedding *and* before detection, the code is normalised to a canonical form (snake_case names, comparisons turned to `<`, operands sorted), and single-word names are lengthened (`n` → `n_count`) so they can carry a convention. A key-seeded permutation spreads every codeword bit over several sites (majority vote), and an outer Reed-Solomon-style code fixes the rest. On 1,750 files (five CodeNet size buckets plus 250 GPT-4.1 and 250 Llama-4-Maverick solutions) it decodes 100% clean with 0 false positives. Survival depends on votes per bit: under "attacks" that normalise one channel at a time it keeps 30–100%. Under a plain "refactor, keep behaviour identical" prompt to a strong LLM it falls to 0–1.6% (Table 10), which the authors prove is unavoidable for any watermark made only of behaviour-preserving syntactic choices (Theorem 5.7).

## Key numbers
- Clean: 100% recovery, 100% parse, 0/1,750 false positives for unwatermarked code and for the wrong key (Table 4).
- Average sites: D56 bucket ≈ 21 variables + 22 structural sites; `operand_order` gives 8.1 sites per file (37% of structural capacity), `ternary` 0.2 and `none_check` 0.3 (§4.3).
- One-channel normalisation attacks, smallest files (D32, t=2, Table 5): `operand_order` 41.6%, `equality_dir` 58.0%, `compare_dir` 76.0%, `aug_assign` 78.8%, `list_comp` 82.0%, `empty_coll` 83.6%, `ternary` 97.6%, `none_check` 100%. On the largest files (D152): `operand_order` 81.6%, the rest 96–100% (Table 14).
- Renaming: 8 renames 1.6% at t=2 on D32 but 97.6% at t=8 on D56 (Table 5).
- Random flips of 10% of sites: 9.8% recovery at 0.66 votes/bit (D32), 94.1% at 4.29 votes/bit (D152); 20% flips: 0.0% and 58.0% (Table 15).
- Real LLM code (t=2, Table 9): GPT-4.1 files carry 92.1 bits, Llama-4 51.7; `operand_order` attack 78.8% vs 71.2%; 8 renames 58.8% vs 24.4%.
- LLM rewrite (t=8, n=250, Table 10): survival GPT-4.1 0.0%, GPT-4o-mini 0.4%, Qwen2.5-Coder-32B 0.4%, Qwen3-Coder-30B 1.6%, GPT-3.5-turbo 32.8% (partial rewrites).
- Baselines on D32 (Table 6): ACW (presence-only, 45 Sourcery rules) 100% clean, 0% under any single attack; a reimplemented SrcMarker 89.8% clean, ≈24% under renames.
- Speed: embed 65–145 ms, detect 28–50 ms on CPU (Table 11).

## Critique
- **"Semantic-preserving" is asserted and checked only by parsing.** The only fidelity test is "watermarked code parses" (Table 4); no program is run. Some pairs are not equivalent in Python in general: `a + b` vs `b + a` for strings and lists, `== None` vs `is None` for objects with custom `__eq__`, `[]` vs `list()` if `list` is shadowed. The text says commutative operands are "sorted by type" but does not say which types are swapped.
- **No attack normalises all channels at once.** Every structural attack touches one channel. A canonicaliser that resets all eight pairs and all names (which their own normalisation step already is) is the obvious attack, and it is not run. It would plausibly take survival to near zero without an LLM.
- The attacker is assumed not to know which sites matter, yet knows the channel types; with the types known, full normalisation needs no key.
- The STONE comparison runs on a different dataset and model (HumanEval+, Qwen2.5-Coder-3B) with three changes to STONE's code.
- One seed of each LLM rewrite at temperature 0.3, n=250, no intervals.
- Template left unfilled (venue, 2018 copyright), so this is an unreviewed draft.

## Relevance
This is the watermarking mirror of A's question, from the other side: here the *signal-maker* wants the bits to survive, and the rewrite is the attack.
- **For A's rule (OQ6, partly):** the paper confirms that a deterministic, one-pair normalisation erases the bits in that pair (0% for the ACW baseline, and large drops per channel here). It also shows the defence's limit: a signal spread with redundancy over *many* surface choices survives any one rule (≥ 76% for 6 of 8 channels on the smallest files, ≥ 96% on large files). A one-rule canonicaliser like A's `while`→`for` would be the weak attacker in this table. A wink built like this would need a canonicaliser covering every channel. Their channel list (Table 2) is a ready checklist of Python equivalent pairs, and their normalisation step is close to an off-the-shelf multi-rule canonicaliser. Cost to honest detection is not measured.
- **For conceptual winks (OQ5, no):** Theorem 5.7 says that a rewrite whose output depends only on the program's behaviour removes every syntactic signal. That is the formal version of "surface winks die, semantic ones may not". But a real LLM rewrite keeps the algorithm, so it does *not* depend only on behaviour, and the paper never tests a choice-of-algorithm signal. No evidence on solution-choice signals.
- The 3 Dec verdict holds: LLM refactoring takes survival to 0–1.6% for strong models.
