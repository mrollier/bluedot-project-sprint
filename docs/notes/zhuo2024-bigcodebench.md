# BigCodeBench: Benchmarking Code Generation with Diverse Function Calls and Complex Instructions
Terry Yue Zhuo, Minh Chien Vu, Jenny Chim, Han Hu, Wenhao Yu, et al. (39 authors; corresponding: Xiaoning Du, Harm de Vries, Leandro von Werra) (2024; v4 1 Apr 2025), ICLR 2025. arXiv:2406.15877. PDF: [zhuo2024-bigcodebench.pdf](../papers/zhuo2024-bigcodebench.pdf)

## Summary
1,140 Python tasks, each a single function `task_func` with a PEP-257 docstring (description, parameters, returns, raises, required libraries, a doctest-style example). Tasks were synthesised by GPT-4 from ODEX Stack Overflow seeds, refactored with GPT-4 Code Interpreter under 13 human annotators, then hand-curated and cross-checked. Every task must use at least two libraries; together they call 723 functions from 139 libraries (77 standard, 62 external) across 7 domains (computation 63% of tasks, general 44%, visualisation 31%, system 30%, time 10%, network 8%, cryptography 5%). Two prompt formats: *Complete* (full docstring, avg 1,112.5 chars) and *Instruct* (short NL instruction, avg 663.2 chars).

## Key numbers
- **Tests:** `unittest` classes, average 5.6 tests per task, 99% average branch coverage of the reference solution. Many tests mock the environment (`unittest.mock.patch` on sockets, HTTP, files) and check returned objects' attributes (DataFrame columns, plot titles, bar heights), not only input-output pairs.
- **Reference solution length:** average 10.0 lines, 426.0 characters, cyclomatic complexity 3.1; on average 2.8 libraries and 4.7 function calls per task. Comparison (Table 1/5): HumanEval 6.8 lines / 180.9 chars, MBPP 181.1 chars, APPS 352.9 chars.
- **Pass@1 (greedy, calibrated):** best GPT-4o 61.1% Complete, 51.1% Instruct; Instruct averages 8.5 points below Complete. "Human performance 97%" is 32 of 33 sampled tasks solved by annotators.
- **BigCodeBench-Hard:** tasks retrieved by similarity to Stack Overflow queries (626), then kept if they use more than two libraries, have above-average solution length and a solve rate under 50%.
- Models pick different calls from the ground truth: among passing solutions only 40.5% use a subset of the reference's function calls (Table 2).

## Critique
- 5.6 tests per task is few, and the authors concede EvalPlus-style augmentation does not fit their mocked harness. 99% branch coverage is coverage of the *reference*, not of a submission's alternative branches.
- Some tests are flaky (network, sockets); the authors bound the drift at under 0.6% Pass@1.
- The 97% human figure rests on 33 tasks.
- Appendix F calls the 426 average "tokens", Table 1 "characters"; Table 1 is the one to cite.

## Relevance to our proposal
BigCodeBench is one of our two main settings, as in Gardner-Challis et al. and Schaeffer et al. For hidden bits, its library-heavy tasks give a channel APPS lacks: which API to call (`flatten` vs `itertools.chain`, `np.mean` vs `np.nanmean`). The paper shows these choices vary freely across correct models, so library-call choice is a real algorithm-level site, and our canonicaliser will not normalise it. With only 5.6 tests that mostly test outputs, edge-case behaviour on untested inputs is largely unconstrained. That makes the edge-case channel wide and our "passes its tests" check weak; report the test count alongside any capacity number. Short solutions (about 10 lines) cap the number of choice sites per solution, so bits per solution will be small.
