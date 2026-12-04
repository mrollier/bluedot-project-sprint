# LLMs are Brittle to Simple Code Transformations: Introducing CETBench – A Benchmark for Code-Equivalence Checking
Neeva Oza, Ishaan Govil, Parul Gupta, Dinesh Khandelwal, Dinesh Garg, Parag Singla (2025; v2 Oct 2026), IIT Delhi and IBM Research, Findings of ACL 2026. arXiv:2506.04019 (v2, 33 pages; main text read in full, appendix skimmed for the per-transformation tables). PDF: [oza2025-cetbench.pdf](../papers/oza2025-cetbench.pdf) Code: https://github.com/dair-iitd/CETBench

## Summary
CETBench asks LLMs whether two programs are functionally equivalent, before and after random sequences of small rewrites. Pairs come from CodeContests (Codeforces difficulty 900): identical submissions (id), different correct solutions (fe), one correct and one wrong (ne), and solutions to different problems (di). Then 1–5 rewrites are applied, drawn from seven types, each with a behaviour-preserving (SP) and a behaviour-breaking (NP) variant: if/else swap, **for→while swap**, condition rewrite, renaming, boolean inversion, statement reordering, and expression extraction. SP rewrites are kept only if the program still passes all the problem's tests; NP rewrites only if at least one test fails. 400 id and 400 di pairs, 2,000 fe and 2,000 ne pairs, half SP and half NP. Models: Qwen2.5-Coder-7B, Mistral-7B, DeepSeek-Coder-6.7B, GPT-4o, GPT-5-nano, GPT-5.1, prompted without the problem statement. Also cross-lingual pairs (Java/C++ vs Python), CoT prompting, an AST-based baseline (ASTNN) and fine-tuning.

## Key numbers
Table 2's extracted layout is garbled; for the id and fe columns the order is (original NP-group, original SP-group, perturbed NP, perturbed SP), which matches the text.
- **Identical programs after a few behaviour-breaking edits** (should answer "not equivalent"): GPT-5.1 93.0%, GPT-5-nano 90.5%, GPT-4o 81.0%, Qwen-7B 30.5%, Mistral-7B 0.2% (DeepSeek-Coder answers "no" almost always).
- **Identical programs after behaviour-preserving rewrites** (should stay "equivalent"): GPT-4o 97.0%, Qwen 98.0%, Mistral 98.0%, GPT-5-nano 98.5%, GPT-5.1 90.5%. So SP rewrites rarely make a model call equal code different; the brittleness is mainly in *missing* a breaking edit.
- Different correct solutions (fe), SP perturbed: GPT-4o 73.0% → 71.8%, Qwen 78.7% → 76.9%; GPT-5.1 is already low before perturbation (57.1%).
- Removing renaming (the easiest breaking edit to spot) lowers GPT-4o further on id-NP and fe-NP pairs (Table 6).
- CoT helps the 7B models and hurts GPT-4o on perturbed pairs (Table 5). Fine-tuning on a 50:50 clean/perturbed mix brings the 7B models to about GPT-4o level and transfers to harder problems and other languages (Tables 7, 10).
- Rewrite generator failures (Table 36): the **SP for→while rewrite failed the test check in 4.64% of attempts** (if/else swap 3.86%, renaming 5.35%); failures were discarded.

## Critique
- Behaviour is checked only against the problem's tests, and Table 36 shows the "preserving" generators break programs a few percent of the time. Some labels may therefore be wrong where tests are weak.
- No problem statement is given to the model, which makes the fe category (different algorithms) hard by design; the drop there is partly a task artefact.
- Only difficulty-900 problems in the main set; three of six models are 7B; per-transformation results are in appendix figures only, for five of seven types ("quickest to generate").
- Table 2's columns are hard to read in the PDF; my reading of the order should be checked against the repo.

## Relevance
Mostly background for A's cost side (OQ6, partly). The question A cares about is whether a behaviour-preserving rewrite hurts a monitor's reading of code. Here, SP rewrites of identical programs leave a frontier model's "equivalent" verdict at 90.5–98.5%. The brittleness this paper is named for is mostly about failing to spot small *breaking* edits once a few rewrites have been applied. A monitor looking for a backdoor faces the same kind of task, so a rewrite that adds noise could hide a backdoor edit from it. A's rule, applied to honeypots and attacks alike, should be checked for that: does recall on backdoors fall after the rewrite? A's a03 cost measurement covers this. Two concrete reuses: the released generator includes a for↔while transformation with an SP/NP pair, and its 4.64% failure rate is a reminder that loop rewrites need a behaviour check.

Correction to the 3 Dec verdict ("simple preserving transforms degrade LLM code reasoning"): the large drops are on pairs where a *breaking* edit is hidden among rewrites. Preserving rewrites alone change frontier models' verdicts on identical code by only 1.5–9.5 points.
