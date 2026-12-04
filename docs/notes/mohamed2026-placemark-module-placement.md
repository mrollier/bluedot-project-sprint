# Blind Watermarking of Software Repositories via Module Placement
Khadija Mohamed, Khaled Fathy, Mamdouh Farouk, Mohamed M. Darwish (2026), Assiut University, preprint. arXiv:2610.21031 (v1, 15 pages, read in full; reference list skipped). PDF: [mohamed2026-placemark-module-placement.pdf](../papers/mohamed2026-placemark-module-placement.pdf)

## Summary
PlaceMark hides a payload in *which package each Python module sits in*, not in any code text. Each eligible module is identified by a hash of its file name and its sorted top-level definition names, so it is recognised wherever it sits. A key gives each module a shortlist of allowed packages (its index in the shortlist, mod 2^E, is the symbol) and a secret reading order. Embedding moves modules and rewrites imports, dotted-path strings and attribute references; an import-checking loop retries placements that break the import graph. Decoding needs only the repository and the key. The paper's central design rule: whatever the decoder recomputes (carrier set, reading order) must not change under the transformation the mark should survive; a rule that looks at a module's path breaks this, and one gained or lost carrier shifts every later symbol. Evaluated on four repositories (Django, Airflow, Salt, Pylint), with capacity measured on ten.

## Key numbers
- Nominal capacity (Table III): Django 800 b, Airflow 2,166 b, Salt 2,060 b, Pylint 249 b; six more repositories 0–2,151 b (CPython's idlelib has one destination, so 0). Capacity follows package-tree width, not size. At the widths actually used: 83–1,083 b.
- Cost of a 64-bit payload (Table IV): 26–44 modules moved, 17–82 files with rewritten references.
- **Text-level transformations (Table VI): 0 of 64 bits lost in all 216 trials** (reformatting, import sorting, comment removal, renaming 25–100% of local variables, dead-code insertion, exception wrapping, print insertion, and all combined). These do not touch file names, top-level names or locations.
- Keyless relocation (Table VIII, Django, 64 b): uncoded bit error 0.017 at 5% of modules moved, 0.108 at 20%, 0.248 at 50%; with triple repetition 0.000, 0.033, 0.153.
- Carrier-aware relocation (Table XI): bit error reaches chance (0.517 Django, 0.525 Salt) at a 50% budget, but **no attacked tree at 50% still imports** on Django, Airflow or Salt. Repairing references does not help the attacker: the failures are new circular imports (Table XII).
- Renaming top-level definitions in 10% of files changes every carrier identity and gives chance-level bit error; renaming 25% of files does the same; almost no such tree imports (Table XIII).
- Real projects move a median ≤ 0.14% of files per release, but one-off restructurings moved up to 98% (Pylint; Table X).
- Behaviour: import surfaces pass on all four; Django's 16,412-test suite gives one extra failure, a test asserting a dotted path (Table XVI).

## Critique
- The 216/216 result is by construction: the attacks never touch what the carrier is made of. The paper says so.
- The strongest attacker (carrier-aware relocation with an import-checking retry loop, or a canonical arrangement that keeps the project working) is named and not run. Whether erasing the mark must break the software is therefore open.
- Key and attack seeds are few (3–10 keys, 3 seeds); experiments use different subsets of repositories; one Salt key dropped for time.
- Behaviour checked by imports everywhere but the full test suite on Django only.
- Python only; additions or deletions of modules not tested.

## Relevance
Watermarking, not collusion, but the clearest case so far of the general rule behind A's follow-up: **a signal survives any rewrite that works at a lower level than the choice that carries it.** Here the choice is "which package", and every text-level rewrite, including full local renaming and dead-code insertion, leaves it intact (216/216). The analogue for winks: a choice of algorithm or decomposition would survive A's `while`→`for` rule, which acts below that level (OQ5, partly, by analogy: repository-level structure, not solution choice, and no LLM reader). The paper also shows the price of attacking at the right level. Moving modules at random enough to erase the mark breaks the software in most cases, and the authors leave a behaviour-preserving "canonical arrangement" as an open question. That is the repository-scale version of A's question of whether a canonicaliser can erase a choice without changing behaviour (OQ6, no evidence). Its invariance rule ("what the reader recomputes must not change under the transformation") is also a useful check for designing A's canonicaliser so that its output does not depend on incidental context.

The 3 Dec verdict holds (216/216 text transforms; repository level, not function level).
