# Are LLM Belief Updates Consistent with Bayes' Theorem?
Sohaib Imran, Ihor Kendiukhov, Matthew Broerman, Aditya Thomas, Riccardo Campanella, Rob Lamb, Peter M. Atkinson (2025-07-23), arXiv preprint (cs.CL). arXiv:2507.17951v1. https://arxiv.org/abs/2507.17951

## Summary
The paper asks whether larger language models update their "beliefs" more in line with Bayes' rule when given a piece of evidence in context. It measures three probabilities straight from the model's token probabilities: a prior for a class c, a likelihood for evidence x given c, and a posterior for c given x. Each is computed in a separate run of the model. For a pair of classes it then compares:

- the **expected update**, the log likelihood ratio log P(x | c1) / P(x | c2);
- the **observed update**, the log posterior ratio minus the log prior ratio.

Under Bayes' rule the two are equal. The paper's metric, the Bayesian Coherence Coefficient (BCC), is the correlation between them across a dataset. It also reports the slope of observed against expected ("update gradient"), which would be 1 for a perfect Bayesian, and how often the two have the same sign.

The dataset was written with GPT-4o: 10 hand-picked categories, each with at least five classes, 20 pieces of evidence and three conversation histories, giving 6,460 comparisons. Models are pre-trained only (no instruction tuning), from five families (Falcon 3, Llama 3, Qwen 2.5, GPT-2, Pythia), up to 14 billion parameters. Temperature is 1.

Findings: every model correlates positively with Bayes, larger models more so, and every model under-updates.

I read the whole main text (Sections 1 to 6) and Table 1 on 25 Nov 2026 from the arXiv PDF, and skimmed Appendices A and B. I did not read Appendix C (dataset construction) in full.

## Key numbers
- **All models under-update.** "the gradient of observed vs. expected updates is less than 1 for all models" (Section 4). Table 1 gives slopes from 0.295 (Falcon 3, 1.67B) to 0.482 (Qwen 2.5, 14.77B). So the observed move in log-odds is about a third to a half of the Bayes-correct move.
- **Table 1, largest model per family (BCC / slope / same sign %).** Qwen 2.5 14.77B: 0.743 / 0.482 / 75.8. Llama 3 8.03B: 0.739 / 0.457 / 74.7. Falcon 3 10.31B: 0.688 / 0.352 / 74.3. Pythia 12B: 0.681 / 0.396 / 73.7. GPT-2 1.61B: 0.595 / 0.329 / 67.9.
- **Direction.** The update has the Bayes-correct sign in 64 to 76% of comparisons. A quarter or more go the wrong way.
- **Size helps.** Correlation between BCC and log parameter count: r = 0.906, p < 10⁻⁶ (Section 4). BCC also correlates with scores on several benchmarks.
- **Scale.** 6,460 comparisons per model.

## Critique
- **Token probabilities of base models, not stated beliefs.** The authors say so: "It is unclear whether this is an accurate proxy for action-relevant belief states." The probability a base model gives to a string depends on wording and length as well as on belief.
- **The under-updating may be partly an artefact.** The paper notes the slope is related to how improbable the evidence string is as text (Appendix B). A long, specific evidence sentence gets a tiny token probability under every class, and noise in those tiny numbers flattens the slope. The paper leaves the cause to future work.
- **Small, old models.** Nothing above 14B parameters, nothing instruction-tuned, no API models.
- **Single evidence, no structure.** One evidence sentence bears directly on the class. There are no chains, no intermediate claims, no multiple pieces of evidence.
- **The reference is the model's own likelihood.** This tests internal consistency, not agreement with a true posterior.
- **Synthetic data from one model** (GPT-4o), with 10 categories.

## Relevance to project D
This gives a baseline for the proposed judge experiment: for evidence that bears *directly* on a claim (distance one), small open models measured by token probabilities move about 0.3 to 0.5 of the correct distance in log-odds, with the right sign about three times in four. Two consequences for the design:

- A finding that "a fact two steps away moves the judge less than Bayes says" is not evidence of fading with distance unless the one-step shortfall is measured in the same setup and divided out. The quantity of interest is how the ratio of observed to correct update changes per step, not its level.
- The measure used here (slope of observed against expected log-odds update) is the right shape for the experiment's outcome variable, and the "same sign" rate is a useful second number.

It does not transfer directly: the measurement is on base models through token probabilities, and work on instruction-tuned API models with stated probabilities finds slopes near or above 1 (Farmer et al., arXiv:2603.19262, report about 1.16 for GPT-5.2 and Claude Sonnet 4; read in the HTML version only). The method of measurement may matter as much as the model.
