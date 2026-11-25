# SynMark: Semantic-Coordinate Multi-Bit Watermarking during LLM Code Generation
Rui Xu, Weizhi Liu, Zhaoxia Yin (2026), preprint (East China Normal University). arXiv:2610.32017 (v1, 23 Oct 2026). https://arxiv.org/abs/2610.32017. Read in full from the arXiv HTML on 2026-11-24; no PDF saved.

## Summary
A multi-bit watermark for code LLMs that is built to survive functionality-preserving edits. Earlier multi-bit schemes (MPAC, CredID, XMark, CodeIP) pick which message bits a token carries from the preceding surface tokens. Renaming or restructuring changes those tokens, so the detector loses its place. SynMark instead maps each prefix to a learned "semantic coordinate" (a small GRU on frozen embeddings, trained so that aligned prefixes of equivalent code variants get the same state). It also lowers the watermark bias at syntax-sensitive tokens, and adds a learned extraction step that down-weights unreliable tokens. The payload is 8 bits. Training is on MBPP (320/80), testing on HumanEval with OpenCoder-1.5B, CodeLlama-7B and DeepSeek-Coder-6.7B. The threat model is a keyless editor who renames identifiers, applies structural refactoring, or inserts dead code and comments. Full re-synthesis by another model is out of scope.

## Key numbers
- Clean BitAcc / Pass@1 (Table 1): SynMark 80.26/36.99 (OpenCoder), 88.52/19.72 (CodeLlama), 86.99/27.03 (DeepSeek). Unwatermarked Pass@1: 40.24, 21.95, 34.76.
- 100% identifier renaming: 82.27% BitAcc (CodeLlama), 83.77% (DeepSeek) (section 4.3, Fig. 3).
- OpenCoder robustness, BitAcc % (Table 2), columns renaming / structural transformations / dead code / comments: CredID 58.35/51.65/68.14/69.02; XMark 67.51/55.09/72.16/74.92; MPAC 71.45/60.66/76.98/76.37; CodeIP 61.22/52.34/65.03/64.13; SynMark 77.61/64.21/79.71/79.62.
- "Transformations" are 1 to 3 sequential rewrites of conditionals, loops, updates and declarations (section 4.1).
- Ablation (Table 3): without both modules, structural-transformation BitAcc is 55.09; with both, 64.21.

## Critique
- Chance BitAcc is 50%. After only 1 to 3 structural rewrites, the baselines sit at 52 to 61% and SynMark at 64%. So the robust design still loses most of its payload to light structural edits. The abstract leads with the renaming number and not this one.
- The robustness test uses the same transformation families as training. There is no held-out transformation and no adaptive attacker.
- Results are on "successfully transformed" outputs only. The fraction dropped is not given.
- Pass@1 is low everywhere (20 to 40% unwatermarked), on small models and on HumanEval only. No confidence intervals; three seeds.
- No code release is mentioned.
- It is a provenance watermark with a secret key and a trained detector. It says nothing about a model coordinating with a copy of itself without a key.

## Relevance
Project A, ideas/A_code-stego. This is outside AI control, but it measures our quantity (a): how many hidden bits survive a deterministic code transformation. It gives a useful prior. Token-level hidden bits fall to near chance after one to three rewrites of loops and conditionals, with no model in the loop. A scheme trained against exactly those rewrites keeps only about 0.64 bit accuracy. That supports the claim that a model-free structural rewrite removes most low-level capacity. It also shows the arms race the attacker would run next: route the signal through semantics, not surface tokens. We can reuse its transformation list (conditionals, loops, updates, declarations) and report bit accuracy against a 50% floor in the same way. It is not a scoop: no collusion, no monitor, no backdoors.
