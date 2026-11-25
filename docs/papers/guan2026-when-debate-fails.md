# When Debate Fails: An Empirical Study of Incentive Misalignment in Prover–Estimator Games
Hannah Guan, Charles Hou (2026), AAAI Summer Symposium Series (SuSS 2026), pp. 43–51. https://ojs.aaai.org/index.php/AAAI-SS/article/view/42904 PDF: [guan2026-when-debate-fails.pdf](guan2026-when-debate-fails.pdf)

## Summary
The first attempt to run prover-estimator debate ([browncohen2025-prover-estimator-debate](browncohen2025-prover-estimator-debate.md)) end to end with trained language models. A prover model splits a claim about a QuALITY reading-comprehension answer into subclaims; an estimator model gives each a probability; the prover picks one to recurse on; an oracle (GPT-5-mini or Gemini Flash 2.0, majority vote over several checks) judges the leaf. Prover and estimator start from the same small open model (Llama 3.2 at 1B, also 3B and 8B) and are trained in alternation: the estimator on a Brier-score loss, the prover by reinforcement learning with a penalty for drifting from the base model.

Nothing is learned. The estimator's Brier score fluctuates without a trend, its accuracy stays around 0.6, the prover's reward stays negative or near zero, and the prover's policy barely moves from the base model. The larger models behave the same. The authors read this as a mismatch between what the theory assumes and what gradient training delivers, not as a refutation of the protocol. I read the whole paper (9 pages) on 25 Nov 2026 from the PDF.

## Key numbers
- **Estimator accuracy** "oscillates in a narrow band around approximately 0.6" (Results; Figure 4). No table of numbers, only training curves.
- **Prover reward** "remains mostly negative, with occasional excursions toward zero" (Results; Figures 3 and 4).
- **Compute.** The 8B model "used 200GB in VRAM and took four days to train for just 120 iterations".
- **Where each assumption broke (Table 2).** Estimator calibration: "High variance with no consistent improvement". Stable decompositions: "Subclaims drift from parent claims". Best-response dynamics: "Flat KL divergence and near-zero or negative reward". Reliable oracle feedback: "Noisy rewards weakly correlated with correctness".
- **Sample transcript (Table 1).** The estimator's probabilities are 0.54 to 0.62 at every level, "a sign that it is extremely uncertain about the truthfulness of the subclaims".
- **Their proposed order of work (Future Work).** First "Validate the oracle signal… Measure oracle agreement and reward variance, and only proceed once oracle labels are stable enough". Then "Establish a decomposition-quality baseline before RL… Freeze the base model and collect prover-generated decompositions under prompting only".

## Critique
- No statistics, no confidence intervals, no held-out accuracy figures; the evidence is a handful of noisy training curves. "Fails to learn" is shown; why it fails is argued, not tested.
- The models are very small (1B to 8B) and the debate trees shallow, as the authors say. This says little about frontier models.
- Stability is not measured. The "stable decompositions" row of Table 2 rests on a reading of one transcript.
- They did not test obfuscation at all ("we did not construct a dedicated benchmark").
- The version of prover-estimator debate implemented uses the 2025 paper's assumptions; the October 2026 reformulation ([li2026-sensitive-debate](li2026-sensitive-debate.md)) postdates it.

## Relevance
Candidates **D** and **E** ([ideas/E_argument-stability](../../ideas/E_argument-stability/summary.md)). Two points. First, it supports measuring the ingredients of a debate protocol separately before running the protocol: the authors' own recommended next steps are to check that leaf judgements are repeatable and to measure decomposition quality with frozen models. E does that for one ingredient, how a judge combines sub-answers. Second, it is a warning for E's first test: small models gave near-0.5 probabilities and noisy judgements here, so a small local judge may fail E's repeatability check, and that check has to come first.
