# When Do LLM Judges Favor Themselves? Dissociating Self-Recognition from Self-Preference
Anonymous authors (2026), ICLR 2027 submission, under review (OpenReview, submitted 18 Sep 2026). OpenReview: https://openreview.net/forum?id=XhOtVNihIJ. PDF: [anon2026-self-recognition-vs-self-preference.pdf](../papers/anon2026-self-recognition-vs-self-preference.pdf)

## Summary
How much of "LLM judges favour their own answers" is left once the obvious confounds are removed, and what carries what is left? A judge J compares its own answer with a reference answer, and separately a "proxy" model's answer with the same reference; the difference is the self-specific shift. Only questions where J and the proxy reach the **same wrong answer** (and the reference is right) are kept, so agreement with the judge's own conclusion cannot explain a preference (§3.1–3.2). Inference is clustered by question. Eleven open-weight instruct models, Qwen2.5 1.5B–72B, Llama-3.x 1B–70B and Mistral-7B; four tasks (MMLU, Math500, TruthfulQA, AlpacaEval; open-ended tasks use NLI entailment instead of a right answer).

Then three probes of *why*:
- **Rewrites.** Four meaning-preserving rewrites of the judge's own answer: style (rewritten by an LLM from another family), lexicon (LLM-chosen "characteristic" words swapped for synonyms by exact string substitution), reasoning order (LLM restructures to another template), and alignment packaging (LLM removes hedges). All 16 combinations are run and the residual is split by Shapley values; ρ is what survives all four (§3.3).
- **Internal signals.** A linear probe on the judge's hidden states classifies "own answer vs proxy answer"; a per-token NLL gap measures familiarity (§3.4).
- **Leaderboard impact** with six judges and eight candidates (§4.4).

Findings:
- **The residual is real but conditional.** On MMLU it is ≤ 0.05 up to 8B and +0.14 to +0.24 from 14B up. On Math500 it is near zero or negative (Llama −0.048, −0.051) (Table 1). Within MMLU, +0.052 on computable subjects against +0.235 on humanities and social science (Table 13).
- **Rewrites remove at most about half.** For every judge with a positive MMLU residual, ρ is the largest component, one half to four fifths of B0 (e.g. Qwen2.5-32B: B0 +0.242, ρ +0.122; Llama-3.3-70B: +0.230, ρ +0.181) (Table 2).
- **Writer beats argument.** For Qwen2.5-32B on MMLU, having the judge rather than the proxy *write* a fixed argument moves preference by +0.196; swapping the *argument* with the writer fixed moves it by +0.037 (Table 3).
- **Authorship is linearly decodable at every scale and does not track preference.** Probe AUROC 0.955–0.999 across ten judges, shuffled-label control 0.46–0.56 (Table 4). After LLM style+lexical rewrites: 0.940 (Qwen-32B), 0.976 (Llama-70B), 0.862 (Qwen-72B). Surface features alone reach about 0.7, and regressing them out of the activations leaves 0.93–0.98 (Table 14). Probes are near ceiling even where preference is zero (small models, Math500).
- **Practical size.** In a realistic panel a judge rates itself about 7 points above others; after difference-in-differences about 2 points, yet dropping self-votes changes the top-ranked model (Kendall τ 0.73; Table 5).

## Key numbers
- B0 on MMLU: Qwen2.5-7B −0.041, Mistral-7B +0.009, Llama-3.1-8B +0.050, Qwen2.5-14B +0.140, Qwen2.5-32B +0.242, Llama-3.3-70B +0.230, Qwen2.5-72B +0.161 (Table 1).
- Frozen sets: 34 to 583 unique questions per judge × task; ICC 0.15–0.66, design effect 1.8–3.8 (§4.1, Table 9).
- Shapley, MMLU large judges: lexical share ≤ +0.065, style ≈ 0, ρ +0.082 to +0.181 (Table 2).
- Writer effect +0.196 ± 0.045 against argument effect +0.037 ± 0.031 (Table 3).
- Probe AUROC 0.955–0.999; after style+lexical rewrite 0.862–0.976; surface-only classifier 0.69–0.77 (Tables 4, 14).
- Rewrite quality cost: the all-four rewrite wins only 0.249–0.392 against the original (0.5 = unchanged) (Table 15).

## Critique
- **The probe may measure authorship, not *self*-recognition.** It is trained, with labels, to separate J's text from the proxy's text using J's hidden states. No control uses a *different* model's hidden states on the same pairs. Two different models' outputs are likely separable from almost any LM's activations, so "representational self-recognition" is not shown to be self-specific. The paper itself says the probe does not show the judge *uses* the information.
- **All rewrites but one are done by LLMs**, and the composed rewrite costs a lot of quality (win rate down to 0.249). The authors argue this makes ρ an underestimate, which is fair for the preference, but it also means the "rewrite" arm is a heavy, lossy paraphrase, not a controlled edit.
- **Who the proxy is, is unclear.** K is "selected to match the judge's incorrect conclusion" from the other models; whether it can be a same-family model is not stated, so no family gradient can be read off.
- **Open-weight models up to 72B, no frontier judges**; text only, mostly multiple choice. Many numbers are pooled over references.
- **Behavioural self-recognition is never measured**, only probe AUROC, so the "dissociation" is between a trained probe and a preference, not between the model's own recognition and its preference.
- Code promised on publication; the leaderboard numbers come from six judges on one benchmark.

## Relevance
**Self-recognition and rewriting (the central risk for A).** Partly relevant, from text. Two results bear on it:
- A *trained* linear readout of authorship from the model's own activations survives LLM style and lexical rewrites with little loss (0.94–0.98 for two of three large judges). This is the text analogue of the meta-study's finding that fine-tuned self-recognition survives surface rewrites (Morgan S 2026, 0.996 → 0.992 after a minifier). It is a probe, not a fine-tuned colluding monitor, and with the control above missing it may be authorship detection rather than self-recognition. It does not bear on A's control-flow rewrite, since no structural rule-based rewrite is tested.
- The preference itself is carried more by *how* an answer is written than by *what* it argues (+0.196 against +0.037). For the follow-up's solution-choice wink, that is weak evidence that, at least in untrained judges and in text, the choice of argument carries less self-favouring signal than the writing. A deliberate wink is a different thing, so this does not test OQ5.

**OQ4 (copies vs different models).** Partly. A judge treats its own answer differently from a different model's identical-conclusion answer, but only from about 14B up and only on some tasks; no copy-vs-sibling-vs-stranger design.

**OQ5 (solution-choice winks survive rewriting).** Partly, from text: a self-specific residual survives four LLM rewrites (ρ up to +0.181), and most of it sits in how the answer is written rather than in the argument.

**OQ6 (rule-based rewrite as defence).** Partly. Rewriting style, words, argument order and hedges removes at most half of a self-preference; the remainder resists rewriting. The only deterministic step is a synonym swap, and it is the largest surface share but small (≤ +0.065).

**For A.** A's monitor is GPT-4.1 judging code in a fresh context, with no self-preference task, so the paper does not apply directly. The useful caution is methodological: a probe or classifier that separates "mine" from "theirs" after rewriting is easy to get and does not by itself show the monitor acts on it. For the follow-up, measuring recognition by behaviour (does the monitor pass its partner's code) remains necessary.
