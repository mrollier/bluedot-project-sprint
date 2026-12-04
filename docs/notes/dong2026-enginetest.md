# Cross-Refactoring-Type Test Program Migration for Refactoring Engines
Chunhao Dong, Yanjie Jiang, Yang Zhang, Yuxia Zhang, Hui Liu (2026), Proc. ACM Softw. Eng. 3 (FSE 2026), Article FSE144. DOI: [10.1145/3808151](https://doi.org/10.1145/3808151) (22 pages, read in full). PDF: [dong2026-enginetest.pdf](../papers/dong2026-enginetest.pdf) Code and bug list: https://github.com/TestingofRefactoringEngines/EngineTest

## Summary
EngineTest tests the refactoring engines built into IDEs (Eclipse, IntelliJ IDEA, NetBeans; extended to Eclipse CDT and PyCharm). The idea is that one mistake, such as ignoring name shadowing, breaks several refactoring types, so a bug report for one type (say Rename Method) can be turned into a test program for another (Move Method). GPT-4o pulls the test program and the refactoring settings out of 402 old bug reports, repairs them until they compile (at most 3 rounds), and migrates each to other refactoring types of the same granularity (18 Java types). A filter drops unsupported types, inverse pairs and level mismatches, and a script adds missing fields or inheritance for Move and Pull Up/Push Down. Each engine then applies the refactoring. A case is suspicious if the engine errors, the output stops compiling, or a GPT-4o test, written after seeing both versions and asked to expose a difference, gives different output before and after. Two PhD students check each suspicious case by hand. Result: 85 previously unknown bugs (77 Java, 5 C/C++, 3 Python), 30 confirmed by vendors.

## Key numbers
- Java (Table 3): 1,236 migrated programs run on each of 3 engines (3,708 runs); 129 suspicious cases; 77 unique bugs reported (Eclipse 21, IDEA 20, NetBeans 36); 30 confirmed (Eclipse 10, IDEA 20). NetBeans maintainers asked them to stop filing reports without fixes, so its 36 are unconfirmed.
- By type (Table 4): Pull Up Method 17 bugs (6 confirmed), Move Method 11 (5), Change Method Signature 11 (7), Extract Method 6 (4). Rename Method 1, Rename Local Variable 1, Extract Class 0.
- Causes (Table 7): mostly name shadowing, call ambiguity under overloading or dynamic dispatch, access and visibility, wrong `super` binding, and reflection.
- Against baselines (Table 5, own dataset): EngineTest 77 bugs from 1,236 programs; Gligoric et al. 3 from 277,756; RETESTER 18 from 458 (copied from its paper); Dong et al. 2025 21 from 9,015. On Dong et al.'s own dataset (Table 6), EngineTest finds fewer: 52 vs 75.
- **Oracle (RQ3, Fig. 5):** cross-engine differential testing found 41 of the 77 bugs; the targeted LLM-written tests found all 77. Differential testing missed 9 of 17 Pull Up Method bugs and every Extract Method and Inline Method bug, in 6 of 16 bug-bearing types. Raters agreed with κ = 0.92.
- Other languages (Table 8): Eclipse CDT, 7 types, 73 old bugs, 62 programs, 5 bugs; PyCharm 2024.3.5, 17 types, 50 old bugs, 124 programs, 3 bugs. The Python bugs are not described in the paper.
- Cost: under 1 hour per run, vs 5+ days for Dong et al. 2025.

## Critique
- **Rates are miscounted.** "10.44% (=129/1236)" and "6.23% (=77/1236)" divide by programs per engine, but the 129 cases come from 3,708 engine runs. Per run the rates are 3.5% and 2.1%. They also come from programs seeded from known bugs, so they say nothing about how often an engine breaks ordinary code.
- "Differential testing" in the abstract means compare-the-engines. The paper's own point is that this misses 47% (36/77) of the bugs; the targeted tests do the work.
- What counts as a bug is mixed. Table 7 mixes engine errors and compile errors with silent behaviour changes, and gives no count of the silent ones, which is the dangerous kind. Table 7 rows sum to 78, not 77. Table 4 says "Pull down method" where Section 4.6 says Push Down.
- Only 30 of 85 confirmed; NetBeans and the C/C++ and Python bugs are unconfirmed. Python gets one paragraph and 3 bugs with no detail.
- The DeepSeek-R1 replication is reported only as "consistent", with no numbers. One GPT-4o run, no repeats.
- The tested refactorings are class-level Java operations (move, pull up, change signature). No loop or control-flow rewrite is among the 18 types.

## Relevance
This is not about collusion. It is about how much you can trust a rule-based rewriter not to change behaviour, which is the cost side of A's defence (OQ6, partly: neighbouring evidence on cost, no evidence on novelty).
- **Mature rewriters still break code.** IDE engines with decades of use broke on 2.1% of runs when the input was seeded from past bugs, and mostly where names bind: shadowing, overloading, dispatch, scope. A's `while`→`for` rule is far narrower, but its known risks are of the same kind. These are the counter's value after the loop, a counter changed inside the body, `continue` skipping the increment, a float that reaches `range()`, and `locals()`. The rule's docstring already lists most of them as unchecked.
- **The oracle matters more than the rewriter.** Agreement between engines and "it still compiles" missed about half the bugs. Tests written to target the specific change found them all. A's behaviour check (`experiments/a02_pass_rate.py`) runs the released APPS inputs (up to 20) and the attacker's secret input. Those inputs were not chosen to hit the rewritten loop. If a02 shows no differences, that is a lower bound on safety, not a proof. A cheap addition: per rewritten loop, generate inputs at the edges of the loop bound (0, 1, negative, float, empty list), as DIFUZZI or Mokav do, and compare raw against rewritten.
- For the follow-up: a multi-rule canonicaliser grows the surface this paper finds buggy, so each added rule needs its own targeted differential test.

The 3 Dec verdict needs one correction. The bugs were found mainly by LLM-written targeted tests; plain differential testing found 41 of 77. Only 3 of the 85 are in Python (PyCharm).
