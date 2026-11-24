# RoCoMark: Robust Code Watermarking Against LLM-Based Functionality-Preserving Rewriting Attacks
Hongjie Zhang, Xingcheng Li, Hanzhou Wu, Zhihua Xia, Xinpeng Zhang (2026), preprint. arXiv:2611.11399 (v2, 10 Nov 2026). https://arxiv.org/abs/2611.11399. Main text read in full from the arXiv HTML on 2026-11-24; no PDF saved.

## Summary
A post-processing code watermark trained to survive rewriting by an LLM. The embedder (CodeT5 encoder plus selection heads) hides a 4-bit message by choosing AST-level syntax transformations and variable names. A deterministic executor applies them, so the code stays valid. The new part is the training loop. An LLM attacker rewrites watermarked code under prompts that evolve by Reflexion with memory pools. The defender is retrained on the rewrites with contrastive learning and distillation, in several rounds. Training uses 25,000 CodeSearchNet Python functions. Tests use HumanEval, MBPP, EvalPlus and 5,000 APPS problems. Attacks are variable renaming (0 to 50% of variables) and rewriting by GPT-5.5, DeepSeek-V4-Flash, MiMo-V2.5-Pro, GLM-5 and Claude Sonnet 4.5 under four prompts of rising strength. Only rewrites that pass syntax, interface and functional checks are scored. Baselines: SWEET, SrcMarker, RoSeMary.

## Key numbers
- After LLM rewriting, averaged over five rewriters: detection AUROC 74.2%, BitACC 75.3%; functional pass rate above 99.7% (abstract, section V-C).
- MiMo-V2.5-Pro rewrites: RoCoMark AUROC 0.7408, TPR 0.4638, FPR 0.0463; RoSeMary 0.7182, 0.4062; SrcMarker 0.6948, 0.3617 (section V-C).
- Clean AUROC about 0.97; rewrite AUROC 0.7320 to 0.7408 over rounds 0 to 2, then flat (Table I).
- Stronger prompts, warm-up model only: BitACC 0.7935, 0.7611, 0.7337, 0.6356; whole-message accuracy 0.5669 down to 0.3090. The strongest prompt changes names, control flow, loop structure, intermediates and return paths, and gives AUROC 0.6143 (Table II).
- Capacity on clean code, BitACC at 2/4/6/8 bits: RoCoMark 0.9877/0.9742/0.9868/0.9122; SrcMarker 0.9784/0.9203/0.8403/0.7844 (Table III).
- At 50% renaming RoCoMark AUROC stays "around 0.90" (Fig. 5, read from text).
- Case study (section V-E, Table IV): after a DeepSeek rewrite, SrcMarker recovers 3/4 bits, RoSeMary 2/4, RoCoMark 4/4. RoCoMark's carrier there was a `while` loop that the rewriter left in place.

## Critique
- The headline gain is small. Adversarial training moves rewrite AUROC from 0.7061 (warm-up) to about 0.74. A true-positive rate of 0.46 at 4 bits is weak for provenance.
- BitACC 75% on 4 bits means about one bit wrong per message; chance is 50%. Whole-message accuracy after rewriting is not reported for the final model.
- No deterministic structural attack is tested. The only non-LLM attack is renaming. So the paper cannot say what a loop normaliser or canonical form would do.
- Scoring only valid rewrites hides how often strong prompts break the code.
- Attack prompts are evolved against the same model family used in training (MiMo). Transfer to the other four rewriters is shown, but with no intervals.
- Hyperparameter values are missing from the HTML text. The code link (github.com/qqlzyhello/RoCoMark) is promised, not checked by us.
- The case study is one example chosen by the authors.

## Relevance
Project A, ideas/A_code-stego. Not AI control, but it measures hidden-bit survival under code-to-code rewriting, our quantity (a), with a model-based rewriter. Two points matter for us. First, a free-form LLM rewrite is a leaky jammer: about three of four bits survive, and in the case study the surviving carrier is exactly a `while` loop, the Gardner-Challis signal. That is the argument for a deterministic loop normaliser instead of, or before, a model rewrite. Second, signals placed in control-flow structure are what survive both renaming and LLM rewriting, so structure is the right layer to canonicalise. We can cite its rising-strength prompt table as the model-based baseline our deterministic transform should beat. It is not a scoop: no colluding monitor, no backdoor detection, no deterministic defence.
