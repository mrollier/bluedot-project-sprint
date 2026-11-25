# Misleading Authorship Attribution of Source Code using Adversarial Learning
Erwin Quiring, Alwin Maier, Konrad Rieck (2019), 28th USENIX Security Symposium, pp. 479–496. arXiv:1905.12386. https://www.usenix.org/conference/usenixsecurity19/presentation/quiring. Read by an agent on 2026-11-25: the USENIX page and arXiv abstract verbatim, the arXiv HTML (v2) verbatim up to section 3 and summarised after; the PDF did not decode. No PDF saved.

## Summary
An attack on tools that guess who wrote a piece of code. A black-box search (Monte-Carlo tree search) chains semantics-preserving source-to-source transformations of C++ (built on Clang) until the attribution model is fooled, either away from the true author or towards a chosen one. The 36 transformers fall into five families: control, declarations, API, templates and miscellaneous. The first example in the paper: "The first transformation changes the for-loop to a while-loop"; a `While` transformer does the reverse. No obfuscation or junk code is used. Behaviour is checked by running each Code Jam test input; the authors concede this "cannot guarantee strict semantic equivalence in all possible cases".

## Key numbers
- Data: Google Code Jam 2017, 204 programmers, 1,632 C++ files (summarised section).
- Two attribution methods (Caliskan et al., Abuhamad et al.), accuracy about 90% and 88%; abstract: "whose accuracy drops from over 88% to 1% under attack".
- Targeted impersonation: "each individual can be impersonated by 77% to 81%" (introduction).
- Layout features alone fall from 27.5% to 4.5% accuracy after clang-format (summarised section).
- 15-person study: participants spotted modified files at 60% against 50% chance (summarised section).

## Critique
- The attacker rewrites code to *hide* who wrote it. The defender never canonicalises; it is a search against one fixed classifier.
- C++ and competition code only; behaviour checked on test inputs only.

## Relevance
A (code steganography): the closest prior work on rule-based structural rewriting of code against a reader of style. It already uses `for` ↔ `while` as a transformation and shows that style features such as loop form carry authorship and can be erased while keeping behaviour. What it does not do is apply a fixed standard form as a *defence* against a collusion signal, or measure what a monitor still reads. A's novelty claim is narrowed to that.
