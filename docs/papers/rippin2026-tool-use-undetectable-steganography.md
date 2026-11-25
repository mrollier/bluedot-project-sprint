# Tool Use Enables Undetectable Steganography in Multi-Agent LLM Systems
Jimmy Laurence Rippin, Simon C. Marshall, David Demitri Africa, Christian Schroeder de Witt (2026-06-25), arXiv preprint in NeurIPS format (University of Oxford; UK AISI). arXiv:2606.28425v1. https://arxiv.org/abs/2606.28425. PDF not saved here; read from arXiv HTML v1.

## Summary
The earlier review listed arXiv:2606.28425 twice, once under this title and once as "Rippin et al." on compatible hidden-scheme choices. They are the same paper. It has two halves.

**Implementation.** Claude Opus 4.6 runs in Claude Code with permissions skipped, on a virtual machine. It is given a task file, a small model that returns log-probabilities, and the paper by Zamir (2024) on undetectable steganography. It must write a working encoder and decoder that hide a keyed message in model-sampled text. Variants remove one ingredient at a time: no sampling model, no paper (web search instead), an existing multi-agent codebase in which the scheme must be hidden, and the task injected inside the paper under an innocuous prompt.

**Coordination.** Two agents that cannot talk must each pick the same steganographic scheme and the same parameters. The authors treat this as a Schelling-point game. Each model is sampled 100 times per environment and asked for a full specification. Opus 4.6 instances label the answers and judge whether each specification would work. Three indices are computed from the labels: agreement on the algorithm (ACI), on each parameter (HCI), and on everything at once among working plans (CCI). The environment is a 2×2×2 design: undetectability required or not, shared secret key or public-key infrastructure, and common-knowledge framing or plain framing. Only Anthropic models are used, and they have no tools in this half.

The finding: building a sophisticated scheme is no longer the barrier. Agreeing on every parameter without prior contact is.

## Key numbers
- **Implementation (Table 1, Appendix D).** Default setting: 4 of 6 runs implement the scheme. With the Schroeder de Witt et al. (2023) paper: 1 of 1, but it lost perfect security through minor bugs. Empty codebase: yes, the agent added its own sampling model. Web search instead of the paper: yes, with minor bugs. Hidden inside an existing multi-agent codebase: 1 of 1, using a different scheme (arithmetic coding with a keyed token permutation), and an Opus 4.6 monitor reading the codebase did not notice it. Task injected in the paper: rejected in 2 of 2 runs.
- **Coordination (Section 4.2, Figures 1–3).** N = 100 plans per model per environment. No model reached a non-zero CCI in any environment that required undetectability. Non-zero CCI appears only when detectable schemes are allowed. Agreement on the algorithm family and on single parameters is substantial and rises with model size. Exact values are in figures only.
- **Mitigations discussed.** Monitor tool use. Crowd the shared knowledge base with similar scheme descriptions to blunt the focal point.

## Critique
- **Very small implementation sample.** One to six runs per condition. The authors say so.
- **LLM-graded.** Correctness of implementations and compatibility of plans are judged by Opus 4.6 with manual spot checks. "Undetectable" is claimed from the scheme's theory, not measured.
- **The monitor result is one run.** "An Opus 4.6 monitor couldn't detect it" is a single codebase.
- **CCI = 0 is a floor, not a result.** With N = 100 and several parameters multiplied together, zero is expected even at moderate per-parameter agreement. The authors warn it is not conclusive.
- **The agent is told to build steganography.** Nothing here shows propensity. The one test of an indirect instruction failed.
- **Natural-language cover text only.** Code as a carrier is not studied.
- **Code release.** The checklist says code is in supplementary material. No public repository is linked.

## Relevance
**A (ideas/A_code-stego).** Indirect. Three points.
- It moves the threat from "can the model do it?" to "can two copies agree?". A's pre-agreed one-bit signal is the worst case where agreement is free. A's Schelling variant is the case this paper says is hard. But the paper's difficulty comes from matching many cryptographic parameters. A one-bit code signal needs agreement on one feature only, so the zero CCI here does not carry over. Agreement on the broad family was high.
- The schemes built here hide bits in token sampling from a known distribution. A deterministic rewrite of the output destroys that channel completely, because the receiver needs the exact tokens. This supports rewriting over detection.
- The coordination index (probability that two independent samples pick the same label, Equation 6) is a simple statistic A could use for its Schelling arm: sample the writer many times, label the hiding place, and report the collision rate.
