# Self- and Other-Labels Induce Bidirectional Bias in LLM Judges
Songeun Chae, Min Kim, Donghoon Jung, Seojin Choi, Seohyon Jung (KAIST) (2026), Findings of EMNLP 2026, pp. 33466–33482. https://aclanthology.org/2026.findings-emnlp.1571. PDF: [chae2026-self-other-labels-judges.pdf](../papers/chae2026-self-other-labels-judges.pdf)

## Summary
The paper removes style from self-preference by changing what is judged. Each of ten models picks 20 of 200 one-sentence narrative constraints, 30 times, so the object judged is a *set of choices* with no generated text. The ten models then score all 300 sets on a 1–7 rubric with four dimensions (originality, dimensionality, coherence, tellability). Experiment 1 is blind (9,000 runs); a mixed model with random intercepts for judge, selector and selection estimates self-preference. Experiment 2 crosses true and false "your own selection" / "another language model" labels on 40 quality-matched pairs per judge (4,800 runs). Models: Claude Opus 4.7, Gemini 3.1 Pro, GPT-5.5, Grok 4.3, Qwen3.6-Plus, DeepSeek-V4-Pro, Kimi K2.6, Llama 4 Maverick, **Mistral Large 3** (`mistralai/mistral-large-2512` via OpenRouter) and Qwen3.6-35B-A3B; temperature 1.0.

Findings: raw scores show seven of ten judges rating their own sets higher, but after controls the blind self-preference vanishes, with a small effect in the opposite direction. The label alone moves scores both ways: "your own" raises and "another model" lowers, whatever the true source. The choice sets carry a model signature: a k-NN classifier names the source among ten at about 50% (chance 10%).

## Key numbers
- Label effect βL = +0.43 [+0.39, +0.47] on the average score; actual-source effect βA = +0.02 (p = 0.69); no interaction (Table 5). Same after excluding Llama 4 Maverick and Mistral Large 3: βL = +0.47 (Table 15).
- Mistral Large 3, raw self against other: 5.94 against 6.02, Δ = −0.08, p = 0.35 (Table 2). Label shifts: self-label +0.081, other-label −0.265, "symmetric" (Table 6).
- Mistral Large 3 and Llama 4 Maverick "fall short of the basic discriminative capacity required for self–other comparisons, placing at least 81% of their ratings on two adjacent scores in every dimension" (§4.1).
- Source identification, k = 5: accuracy 0.507, κ = 0.45 (Table 10). Per model (Table 11): **Mistral Large 3 recall 0.10 (3 of 30), precision 1.00**, the lowest F1 (0.18); Claude Opus 4.7 F1 0.77; GPT-5.5 recall 1.00.
- Within-model consistency of choices, mean pairwise Jaccard over 30 runs (Table 12): **Mistral Large 3 0.072, the lowest of ten**, against a random-choice null of 0.054. GPT-5.5 0.405, Llama 4 Maverick 0.247.

## Critique
- The task is creative choice, not code. Whether low self-consistency in picking narrative constraints carries over to choosing algorithms or loop forms is unknown.
- One run of 30 selections per model; the per-model recognisability numbers rest on n = 30.
- Mistral Large 3's near-constant scores mean its null self-preference is uninformative: a judge that barely discriminates cannot show self-preference.
- Temperature 1.0 throughout. Consistency would likely be higher at lower temperature, so the Jaccard ranking is tied to that choice.
- Recognition here is by an outside k-NN classifier, not by the model itself.

## Relevance
The most Mistral-specific result found for the *acausal* (Schelling) arm. Mistral Large 3's free choices were the least consistent across its own runs and the hardest to attribute. If that holds in code, Mistral copies would be poor at converging on a shared Schelling signal without an agreed code, and Mistral-written code may carry a weaker passive fingerprint. Both are testable on Mistral 5 at low cost: measure within-model agreement on arbitrary choices first (as [ritch2026-copies-secret-key-agreement](ritch2026-copies-secret-key-agreement.md) did) before running an acausal arm. The label result backs [khullar2026-self-attribution-bias](khullar2026-self-attribution-bias.md): telling a monitor "this is your own work" shifts its scores even when it is false.
