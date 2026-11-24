# Codetta: High-Capacity, Keyless, and Undetectable Multi-Agent Collusion
Qi Pang, Virginia Smith, Wenting Zheng (2026; first posted 24 Sep 2026, v3 current), arXiv preprint. arXiv:2609.28900. https://arxiv.org/abs/2609.28900. No public code link found in the text. PDF not saved here; read from arXiv HTML (abstract, Sections 7.1, 7.4 and 9; constructions and proofs not read).

## Summary
A cryptography paper that makes provably undetectable steganography practical for agents that do not share a model or a key. Earlier high-capacity schemes need the receiver to reproduce the sender's exact output distribution. The best earlier scheme for the asymmetric case (ARS) has very low capacity. Most schemes also need a pre-shared secret key.

Codetta combines three parts: a small public "draft" model that both sides run to estimate the channel, a sampling mechanism that keeps the sender's output distribution unchanged, and an adaptive error-correcting code. A second protocol, Codetta-KE, lets two agents establish a shared key through text that is computationally indistinguishable from ordinary model output. The sender needs white-box control of its own sampling.

Experiments use open models of 7–8B parameters as senders (Qwen2.5-7B, Llama-3.1-8B, Ministral-3-8B) with 1–3B draft models, on three workloads: a financial question-answering dialogue, IFEval instructions, and a capture-the-flag report written to a shared file system.

The part that matters for defences is Section 7.4. The authors attack their own channel with a protocol-blind editor. It rewrites each finished response by a random walk of six-word infills, accepted only if a quality score stays above a threshold. They then build a "content-addressed" variant in which each token's hidden symbol depends only on the four preceding public words, so one edit damages only nearby tokens.

## Key numbers
- **Capacity (abstract).** Up to 102× the capacity of ARS across three workloads and three senders.
- **Payload.** 1,024 bits plus a 32-bit tag per message. Averages over 40 (Financial), 477 (IFEval) and 65 (CTF) messages.
- **Key exchange.** About 80k visible tokens, with certified failure probability at most 4.1 × 10^-3.
- **Editing defence (Section 7.4, Financial).** The edit-robust variant carries 0.07–0.20 bits per token without edits. Edits at strength 5% (about a fifth of the words changed) cut its capacity by 43–50%. All 40 messages are still recovered at every edit strength.
- **Cost of the defence.** Perplexity of the edited text rises by a factor of 2.0–2.6, and about a tenth of protected fields are damaged.
- **Authors' conclusion.** Editing lowers the efficiency of collusion but cannot close the channel without damaging the text. They point to auditing actions and to verifiable sampling (zero-knowledge proofs that tokens were sampled honestly) instead.

## Critique
- **Not a model capability.** The scheme is an algorithm run on the logits. No LLM does this unaided. It needs tools or a compromised sampler (compare rippin2026).
- **Small open models, text only.** Code is mentioned as a deployment setting but is not a cover medium in the experiments.
- **The defence tested is random local editing.** It is not a canonical rewrite. A random walk of local edits leaves many four-word contexts intact, and the robust variant needs only those. A defence that maps every text to one normal form is not tested, and may not exist for prose.
- **Long messages.** Results are for 1,024-bit payloads with error correction. Nothing is reported for a one-bit signal, where redundancy is even cheaper for the attacker.
- **Robustness is shown on one workload** with 40 messages.
- **Undetectability is proved against a passive auditor,** under computational assumptions. I did not check the proofs.

## Relevance
**A (ideas/A_code-stego).** Mostly a boundary marker. Two things bear on A.
- **It is the strongest current "rewriting does not close the channel" result, and it is for prose.** With error correction and local addressing, half the capacity survives edits that double perplexity. The lesson for A is that a rewrite must be a canonical form, not a perturbation. If the normaliser merely changes many things at random, an attacker with redundancy survives. If it maps every member of an equivalence class to one representative, capacity inside that class is zero by construction, and the question becomes which classes it covers. Code allows this in a way prose does not. That is A's main advantage and should be stated.
- **Usefulness cost belongs in the result.** Their defence has a measured price (perplexity, damaged fields). A's equivalent is test pass rate and monitor accuracy on honest code after normalisation.

Codetta does not make A pointless. Its channel lives in token sampling given an exact context, which a deterministic code rewrite destroys, and its robust variant relies on unedited local context, which a canonicaliser does not preserve. Whether a sampling-level scheme could be re-targeted at features a canonicaliser keeps is untested.
