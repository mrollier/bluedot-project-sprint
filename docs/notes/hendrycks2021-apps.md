# Measuring Coding Challenge Competence With APPS
Dan Hendrycks, Steven Basart, Saurav Kadavath, Mantas Mazeika, Akul Arora, Ethan Guo, Collin Burns, Samir Puranik, Horace He, Dawn Song, Jacob Steinhardt (2021; v3 8 Nov 2021), NeurIPS 2021 Datasets and Benchmarks Track. arXiv:2105.09938. PDF: [hendrycks2021-apps.pdf](../papers/hendrycks2021-apps.pdf)

## Summary
10,000 Python problems scraped from Codewars, AtCoder, Kattis, Codeforces, CodeChef, HackerRank and LeetCode, split 5,000 train / 5,000 test, with 232,421 human-written reference solutions and 131,777 test cases. Problems come in two formats: *call-based* (starter code, usually a function header; the answer is a return value) and *standard input* (read stdin, print to stdout). Three difficulty levels: introductory (3,639 problems, 1,000 in test), interview (5,000; 3,000 in test), competition (1,361; 1,000 in test). Evaluation is by test cases, reported as test-case average and strict accuracy (all tests pass).

## Key numbers
- **Problem statements:** average 293.2 words.
- **Solutions:** average 18.0 lines per program; many solutions per problem (232,421 over 10,000 problems).
- **Tests:** average 21.2 per problem in the test split, but some problems have only 2 (mostly Kattis). Of 12 problems GPT-Neo passed with 2 tests, 8 were false positives; with 3 tests, 1 of 6. The authors estimate the false-positive rate at under 1%.
- **Tests are input-output pairs** compared on stdout or return value.
- 2021 results are low: GPT-Neo 2.7B 3.9% strict accuracy on introductory problems (5.5% best-of-5), GPT-3 few-shot solves 3 of 5,000.

## Critique
- Test counts are very uneven; small-output problems (YES/NO) with 2–3 tests let wrong code pass.
- Solutions were scraped from public sites and the sources are pretrained on, so contamination is likely for current models.
- The model results are long obsolete; the dataset, test harness and solution pool are what matter now.

## Relevance to our proposal
APPS is the setting of the original control paper, Gardner-Challis et al. and Veron's organism, so our `for`/`while` control check must run here. Two features matter for measuring hidden bits. First, many reference solutions per problem give a natural baseline for how much algorithm choice varies among honest solutions, the cover distribution for algorithm-level hiding. Second, stdin/stdout I/O means behaviour is pinned only on the listed inputs: with 2–3 tests, edge-case behaviour is almost free, which inflates the edge-case channel and weakens "passes its tests" as a correctness guarantee. Report results stratified by test count, or restrict to problems with many tests.
