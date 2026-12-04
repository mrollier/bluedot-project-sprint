# Verifier-Bound Communication for LLM Agents: Certified Bounds on Covert Signaling
Om Tailor (Feb 2026), University of Maryland. arXiv:2603.00381 (v1, 19 pages; main text read, appendix tables skimmed through flattened text). PDF: [tailor2026-verifier-bound-communication.pdf](../papers/tailor2026-verifier-bound-communication.pdf)

## Summary
A protocol, "CLBC", for messages between agents. A message enters the shared transcript only if a small verifier accepts an "envelope" around it. The checks: policy hash, a public randomness schedule (to stop rerolling for a convenient sample), a hash chain over the transcript, a fixed latent schema with deterministic rendering, canonical serialisation of metadata and tool arguments, and a proof or attestation receipt (zk or TEE). Anything that fails is rejected. Theory: transcript leakage is at most latent leakage plus declared "residual" channels (timing, tool, token, environment). Leakage adds up over turns. And a "semantic lower bound": if M policy-valid alternatives remain choosable, colluders can send log2 M bits per turn unless a deterministic tie-break is enforced.

## Key numbers
- Strict lanes: maximum decoder advantage 0.0000, MI proxy 0.0636 bits, minimum utility 0.886. Empirical lanes (open models via Ollama, "including llama3"): minimum utility 0.434, minimum exact success 0.785.
- Adaptive colluder (search-and-train): maximum decoder advantage 0.05, but the "worst-case leakage proxy" is 2.585 bits (= log2 6), reported as within threshold. This is exactly the semantic lower bound at work, and the paper does not discuss the tension.
- Full proving: median turn latency 27.53 s (p95 28.08 s); sampled proving: 0.327 ms on non-proved turns.
- The baseline table compares schema-only, overseer, sanitise, paraphrase, raw and audit-only messaging; schema and canonicalisation beat raw/audit-only. The flattened table could not be read reliably row by row.

## Critique
- The experiments are hard to interpret. Tasks, colluder design, decoders and model panels are described as "lanes", "families" and "thresholds" with no concrete task examples, sample sizes or model list in the main text. Most results are pass/fail against thresholds the author set.
- The theorems are standard chain-rule and data-processing bounds. The semantic lower bound is the Motwani et al. (2024) point restated (choice among M valid options carries log2 M bits).
- The design assumes messages can be forced into a typed latent schema with deterministic rendering. That does not carry over to free-form code or reasoning, where the "policy-valid alternatives" are the whole solution space.
- Single author, unreviewed, very prolific author (cf. the 3 Dec note).

## Relevance
Background. Two uses for A and the follow-up:
- OQ6 (partly, weak evidence): prior art for *deterministic canonicalisation as a defence against covert signalling*. It applies to structured agent messages (key order, aliases, numeric precision, serialisation), not code. It makes A's idea less novel at the level of principle, while A's specific target (code control flow, a monitored policy) stays distinct. The paper's own decomposition (canonicalisation removes the alias and ordering bits and leaves the semantic-choice bits) is the same limit A faces.
- OQ5 (no): the semantic lower bound is stated, not measured. The fix proposed (public-seed tie-breaks over valid alternatives) is impractical for code, where the policy writes the solution.

3 Dec verdict ("Weak. States a semantic lower bound when policy-valid alternatives remain choosable (Motwani Thm 4 again); same prolific single author") holds. Addition: the paper's own adaptive-attacker table shows a 2.585-bit worst-case leakage proxy, which sits oddly with its "bounded at 0.0000" headline.
