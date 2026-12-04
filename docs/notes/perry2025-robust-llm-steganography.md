# Robust Steganography from Large Language Models
Neil Perry, Sanket Gupte, Nishant Pitta, Lior Rotem (Apr 2025), Stanford University. arXiv:2504.08977 (v1; main text read in full, proof appendices not read). PDF: [perry2025-robust-llm-steganography.pdf](../papers/perry2025-robust-llm-steganography.pdf) Code: https://github.com/NeilAPerry/robust_steganography

## Summary
A cryptography paper. Earlier LLM stegosystems such as Meteor hide bits in which tokens are sampled, so any rewording destroys the message. The paper defines two kinds of robustness. Weak: survives local edits, formalised as keeping a fraction of k-grams. Strong: survives any paraphrase whose embedding stays within distance delta. It then builds one scheme for each, both with a shared secret key.
- Weak scheme: a multi-key watermark. Each message bit has its own watermark key, and the decoder z-tests which keys are present.
- Strong scheme: rejection sampling on meaning. The sender keeps sampling the next chunk of natural text from an LLM (gpt-4o-mini) until a keyed locality-sensitive hash of its embedding (text-embedding-3-large; random-projection or PCA hash) equals the next l message bits. The bits are carried by *what the chunk says*, not by the wording, so a paraphrase that keeps the meaning keeps the bits.

## Key numbers
- Hash stability under one LLM paraphrase: random projection 87.6%, PCA 91.6% (1,000 single messages); 77.1% / 83.8% in a running conversation; 93% / 95–97% for shorter messages. Error-correcting codes cover the rest.
- Rejection sampling for 1 bit per chunk: 2.82 (random) and 2.03 (PCA) samples on average, over 100 trials. Cost per hidden byte: 0.7 cents (random, 20/20 succeeded), 0.85 cents including failures (PCA, 19/20).
- Robustness (Figure 9: 20 stegotexts, 3-bit messages): the embedding scheme recovers 100% under n-gram shuffling and LLM paraphrasing at 1–50% of blocks attacked, and about 95% under WordNet synonym swaps at 50%. The watermark scheme (Figure 8: 12 stegotexts) holds up to about 20% shuffling but declines after about 5% synonym or paraphrase tampering.
- The embedding scheme needs orders of magnitude fewer tokens per hidden bit than the watermark scheme.

## Critique
- The empirical tests are tiny: 12 and 20 stegotexts of 3 bits each, figures only.
- "Strong robustness" is close to true by definition: the adversary may only paraphrase within delta in the same embedding space the decoder hashes. The real question, whether a paraphraser can be made to move the embedding across hash boundaries while keeping the meaning a human cares about, is not tested.
- Undetectability of the embedding scheme against a warden is argued, not measured. Repeated rejection sampling in low-entropy contexts can fail; the authors cap it at 10 cents and rely on error correction.
- Threat model is censorship of human messages, not AI collusion. Sender and receiver share a key and a model, i.e. a pre-agreed protocol.

## Relevance
Related. OQ5 (partly; text, not code): this is a working construction of a *semantic* channel that survives paraphrase. The sender chooses among natural candidates by a keyed hash of their meaning. The direct code analogue is a policy that chooses among correct solutions (algorithm, structure, API) by a keyed hash of a property that survives behaviour-preserving rewrites. Any deterministic syntax rewrite, A's included, leaves that property in place by construction. The price is a shared key or Schelling-level agreement on the hash, plus several samples per bit (about 2 per bit here, more for longer chunks). For a policy colluding with a monitor *without* a shared key, the analogous question is whether two copies can agree on such a hash without communicating; this paper does not address that.

3 Dec verdict ("Partly (formal). Defines and builds steganography robust to paraphrase; constructive, keyed") holds. Addition: the empirical support is 20 short messages, and robustness is defined relative to the decoder's own embedding space.
