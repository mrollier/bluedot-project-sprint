# The Consistency Dilemma in LLMs: Generator-Evaluator Agreement and Vulnerability to Mistakes
Marina Mancoridis, Zoë Hitzig (2026), ICML 2026 (PMLR 306) (MIT; Harvard Society of Fellows; funded in part by OpenAI). arXiv:2606.30653 (v1, 16 Jun 2026). PDF: [mancoridis2026-consistency-dilemma.pdf](../papers/mancoridis2026-consistency-dilemma.pdf)

## Summary
Does a model apply a concept the same way when it **generates** an output and when it later **evaluates** that output? The test is always within one model: generate something with a stated property (a multiple-choice question rewritten so "none of the above" is correct; a deliberately flawed rationale; a list of true attributes of a concept), then ask the same model whether the output has that property. Agreement is chance-corrected so that 0 is chance and 1 is perfect. Concepts come from MMLU, BBH, MedicalQA, GDPVal and FinanceQA. Ten models: GPT-4o, GPT-5, 5.1, 5.2, Claude Opus 4.5, Sonnet 4.5, Gemini 2.5 Pro, Gemini 3 Pro, DeepSeek Chat, Mistral Large. In all, 3,951 instances over 491 concepts.

Findings:
- **Self-consistency varies a lot by model and test** and is not explained by benchmark accuracy. Chance-corrected agreement ranges from −1.00 (Opus 4.5 on "correct for incomplete reason") to 1.00; the suite average per test runs from −0.08 to 0.91 (Table 1). Re-running 200 instances 5 times gives the same modal outcome 92% of the time.
- **More consistent models reproduce more validated mistakes.** Against MedMistakes-Validated (physician-validated clinical errors), model–concept self-consistency is positively associated with how often a model repeats a known mistake, controlling for MedQA accuracy: β = 1.116 (SE 0.224 clustered on concept; SE 0.533, p = 0.036 clustered on concept and model), N = 440 model–concept pairs (§6).
- **The link is between models, not within a model.** With model fixed effects the coefficient falls to 0.147 (p = 0.66). Dropping the "correct for incomplete reason" test largely removes the effect (§6, App. P).

## Key numbers
- 10 models, 5 benchmarks, 491 concepts, 3,951 instances (§5).
- Fractional logit, consistency → mistake vulnerability: β = 1.116; two-way clustered p = 0.036; with model fixed effects β = 0.147, p = 0.66 (§6).
- Benchmark accuracy on the medical concepts averages 0.90 (§6).
- Test-level agreement, all models: "valid example" 0.89, "none of the above" 0.40, "correct for incomplete reason" −0.08 (Table 1).

## Critique
- **Effectively ten data points.** The headline association is across models, and disappears within a model. With two-way clustering it is p = 0.036 on ten clusters, and one test drives it.
- **Agreement may be a yes-bias.** The authors say endorsement bias (a tendency to answer "yes") is not separated from consistency (§8). A model that endorses whatever it produced would score as consistent and would also repeat mistakes, which could explain the dilemma by itself.
- **Model-chosen concepts and gates.** Each model labels its own concept, and items failing prerequisites are dropped per model, so models are scored on different subsets.
- **Observational, one medical dataset** with uneven coverage.

## Relevance
**Correction to the 3 Dec line.** The screening said "more self-consistent models share more mistakes". The full text says more self-consistent models *reproduce more clinician-validated mistakes*, an association across ten models that vanishes within a model; it is not a measure of mistakes shared between generator and evaluator, or between models.

**For A and the follow-up.** No monitoring, no adversary, no code, and no second model. One point is relevant as neighbouring evidence:
- A copy of the writer used as a monitor is the case "same weights, different role". Here, the same model in generator and evaluator roles often does *not* apply a concept the same way: several tests sit near or below chance for some frontier models. The follow-up's conceptual winks assume that writer and checker copies read a solution choice the same way. This paper suggests that role and framing can break that even within one model, so self-agreement across roles should be measured, not assumed (OQ1, partly; non-adversarial and within one model).
- The yes-bias caveat matters for untrusted monitoring too: a monitor that tends to endorse code like its own would look "consistent" and pass its partner's attacks without any wink.
