# Perfectly Secure Steganography Using Minimum Entropy Coupling
Christian Schroeder de Witt, Samuel Sokota, J. Zico Kolter, Jakob Foerster, Martin Strohmeier (2022; v1 24 Oct 2022, v4 30 Oct 2023), arXiv preprint (Oxford; CMU; armasuisse). The arXiv pages I opened state no venue. arXiv:2210.14889. https://arxiv.org/abs/2210.14889. Code: github.com/schroederdewitt/perfectly-secure-steganography. PDF not saved here; read from arXiv HTML.

## Summary
This is a theory paper with an empirical check. It works in Cachin's (1998) model. A sender wants to hide a message in content drawn from a known "covertext" distribution, for example the next-token distribution of a language model. A scheme is perfectly secure if the distribution of its outputs equals the covertext distribution exactly (KL divergence zero). Then no statistical test and no human reader can tell that anything is hidden.

Two theorems. First, a scheme is perfectly secure if and only if it is induced by a coupling, that is, a joint distribution whose two marginals are the (uniform) ciphertext and the covertext. Second, among perfectly secure schemes, the one that carries the most information is induced by a minimum entropy coupling. Finding an exact minimum entropy coupling is NP-hard, but known approximations are within one bit and keep the marginals exact. The authors apply an iterative version (iMEC) token by token.

They compare iMEC with arithmetic coding, Meteor and adaptive dynamic grouping, using GPT-2, a WaveRNN speech model and an Image Transformer as cover distributions.

## Key numbers
- **Security (Figure 2).** iMEC's measured KL divergence is at the level of float64 precision in every setting. Arithmetic coding and ADG are many orders of magnitude above that.
- **Efficiency (Figure 3).** iMEC with 20-bit blocks has the best encoding efficiency on all three realistic covers. 16-bit blocks are competitive.
- **Setup.** Messages are 80 random bits. 1,000 runs per setting. The stopping rule gives an error rate below 1 in 10^6 bits.
- **Speed (Figure 4).** 10-bit blocks cost an order of magnitude less than model inference. 20-bit blocks cost an order of magnitude more.
- **Baseline defect.** Arithmetic coding and Meteor fail to terminate about 3% of the time. Those runs were discarded.

## Critique
- **Passive adversary only.** The model assumes the output reaches the receiver unchanged. The authors name this as their main limitation and leave noisy channels to future work. Any rewrite of the output is outside the guarantee.
- **Shared white-box model.** Sender and receiver must know the exact covertext distribution, so they need the same model, prompt and sampling settings, and a shared key.
- **Small old models.** GPT-2 with top-k or nucleus sampling. No modern LLM, and no model doing the encoding "in its head".
- **Security is measured as KL against the model's own distribution.** That is not the same as looking natural for the task.
- **No code as cover.** Text, audio and images only.

## Relevance
**A (ideas/A_code-stego).** Background that sharpens A's motivation. It bears on A in two ways.
- **Detection has a ceiling.** If the writer can sample from a known distribution, a hidden message can be statistically invisible. A monitor that only looks for odd-looking code cannot be the whole defence. That argues for defences that change the output, which is what A tests.
- **A rewrite is outside the proof.** Perfect security says nothing about survival. A token-level coupling needs the receiver to see the exact tokens. A deterministic normaliser that changes tokens breaks decoding unless the scheme adds error correction and lives in features the normaliser keeps. So the open question for A is not "can the signal be detected?" but "which features does the rewrite leave free?".

Two caveats for A. First, this scheme needs tools or white-box access (see rippin2026). A model writing code in one pass cannot run it. Second, a one-bit collusion signal does not need high capacity, so the efficiency result matters little for A. The concept A should borrow is the split between passive detection and active rewriting.
