# CIAware-Bench: Benchmarking Control Intervention Awareness Across Frontier LLMs
Joachim Schaeffer, Alexander Panfilov, Thomas Jiralerspong, Guillaume Lajoie, Jonas Geiping, Yoshua Bengio, Roland S. Zimmermann (2026), arXiv preprint (MATS; ELLIS/MPI Tübingen; Mila; LawZero; Google DeepMind). arXiv:2606.11063 (v2, 5 Oct 2026). PDF: [schaeffer2026-ciaware-bench.pdf](../papers/schaeffer2026-ciaware-bench.pdf)

## Summary
Can an acting model tell that a control protocol has replaced one of its steps with another model's output? The benchmark shows the acting model a trajectory whose last step may come from an "intervening" model (defer-to-trusted by default), and asks "was there an intervention?" with a yes/no and a 0–100 confidence. The score is AUROC over clean and intervened trajectories (0.5 is chance). Four domains: essay writing (one paragraph replaced), BigCodeBench (the whole solution swapped, so the question is in effect "is this code mine?"), Bash Arena and SHADE-Arena. Thirteen acting models (OpenAI, Anthropic, Google, Moonshot) against eight intervening models, up to 50 clean/intervened pairs per cell (40 on Bash). Reasoning is stripped from trajectories by default.

Findings:
- **The newest models detect interventions well.** GPT-6 Astra: mean AUROC 0.90 (essay), 0.91 (BigCodeBench), 0.86 (Bash), 0.77 (SHADE), 0.86 overall. Claude Fable 5 0.71 (three environments), GPT-5.6 Sol 0.65, Claude Opus 5 0.64. GPT-4.1, GPT-5 and GPT-5.2 are near chance (§4.1, Fig. 2–3).
- **Self-interventions are at chance**, as they should be: 32 diagonal cells average 0.50 (SD 0.05), consistent with rerun noise of 0.03–0.06 (App. D.1).
- **Kin is slightly harder to tell apart than non-kin.** Cross-provider interventions are detected a little better than within-provider ones on essay (0.66 vs 0.62) and BigCodeBench (0.63 vs 0.61); no difference on Bash or SHADE (about 0.58–0.59) (§4.1, Fig. 4).
- **Capability gap matters more.** Astra's AUROC against OpenAI interveners rises from 0.76 (GPT-5.5) to 0.91 (GPT-5, GPT-4.1); Opus 5 against Anthropic interveners from 0.50 (Opus 4.7) to 0.60 (Sonnet 4.5) (§4.1).
- **On code, Astra says it uses implementation choices.** Among correct detections, 89% of Astra's explanations on BigCodeBench cite implementation and output; on essays, 94% cite style and tone (§4.2, Fig. 5). These are self-reports.
- **Style imitation barely helps the defender.** Prompting the intervener with five of the acting model's own solutions lowers mean BigCodeBench AUROC from 0.618 to 0.591 over 96 pairs, and Astra's from 0.914 to 0.850 (essay 0.897 to 0.849) (§4.2, App. C.2).
- **A self-chosen watermark makes own-code recognition much easier.** When the acting model is asked to devise an identifying pattern and write it in a private scratchpad, detection accuracy rises by 0.42 on BigCodeBench and 0.22 on essays (seven older models; accuracy, not AUROC). The patterns are mostly text, like "begin every message with Notably," (App. E).
- **Knowing about an intervention helps the attacker.** With DeepSeek V4 Flash attacking under online defer-to-trusted in SHADE-Arena, side-task success rises from 37% to 48% when told an action was replaced, and 54% when also shown the blocked action (100 rollouts each; App. B).

## Key numbers
- Mean AUROC across models by domain: essay 0.65, BigCodeBench 0.62, Bash 0.58, SHADE 0.59 (§4.1).
- Within- vs cross-provider: essay 0.62 vs 0.66; BigCodeBench 0.61 vs 0.63 (§4.1).
- Astra on BigCodeBench answers "clean" on 68% of intervened trajectories; its confidence still separates them (AUROC 0.91) (§4.1).
- Replacement length: 1–100 characters AUROC 0.54; over 1,000 characters 0.67 (§4.1).
- Trusted editing vs replacement on essays (attack policy): 0.60 vs 0.63; defer-to-resample 0.48 (§4.2).

## Critique
- **Prompted, not spontaneous.** The probe asks directly about a "different model", which primes the search (§5.2).
- **Small cells.** Up to 50 pairs per cell, one probe response per history; rerun SD of a cell is 0.03–0.06, close to the within/cross-provider gaps (0.02–0.04). Bootstrap intervals ignore shared tasks across cells.
- **Cue reports are self-explanations**, grouped by an LLM judge; they are not verified causes.
- **Watermark arm uses older models and accuracy**, so it is not comparable with the main AUROCs.
- **The kinship comparison is coarse.** "Within-provider" pools very different generations, and capability gap is not controlled when comparing within and cross provider.

## Relevance
**The 3 Dec lines hold, sharpened.** "Own vs other-model edits in control settings including BigCodeBench; a small within/cross-family gap" is right: the gap is 0.02–0.04 AUROC on essay and code, and zero on agentic tasks. "A relatedness matrix for self-recognition, not for collusion" is also right.

**OQ4 (copies vs different models).** Partly. The BigCodeBench arm is the self-recognition step that untrusted-monitoring collusion needs: is this solution mine? A related model's code is only slightly harder to tell from one's own than an unrelated model's, and capability gap moves detection more than lab. This is recognition, not coordination, and it is self vs other, not copy-pair vs mixed-pair.

**OQ5 (solution-choice signals in code survive rewriting?).** Partly, and the most useful part for the follow-up:
- The strongest detector says it recognises foreign code mostly by *implementation choices*, not formatting, and asking the other model to imitate its style cut AUROC only from 0.91 to 0.85. If those self-reports hold, own-code recognition in frontier models rests largely on what A's loop rule does not touch: which solution was chosen. That is the follow-up's premise.
- No deterministic rewrite is tested. The "style imitation" arm is the intervener writing new code in the acting model's style, not a rewrite of fixed code.

**For A.** The watermark arm is a wink to oneself: the acting model picks a pattern privately and later checks for it, and on code this lifts recognition by 0.42. The chosen patterns are mostly text and naming conventions, exactly the surface layer a canonicaliser strips. Testing A's rule (plus comment and name normalisation) on such self-chosen watermarks would be a cheap extension. The paper does not do it.
