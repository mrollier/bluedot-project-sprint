# STEGOGUARD-LM: Evaluating End-to-End Protection Against LLM Covert Channels
Martha O. Dimgba, George Williams (2026), preprint (cs.CR). arXiv:2611.28152v1 (19 Nov 2026). PDF: [dimgba2026-stegoguard-lm.pdf](../papers/dimgba2026-stegoguard-lm.pdf) Code: https://github.com/sourcesync/stegoguard_llm (not read).

## Summary
An offline replay study of a defence that sits between a sender and a colluding receiver of LLM text. Two 7B models (Qwen2.5-7B-Instruct, Mistral-7B-Instruct-v0.3) wrote 160 clean answers (§3.3). Each was turned into covert-message versions on three channels: **rank encoding** (one bit per token via a keyed choice among the top 8 tokens; white-box), **synonym slots** (1–4 bits via word swaps from a shared codebook) and a **Unicode** control (invisible zero-width characters) (Table 2). Every accepted attack decoded exactly before the defence (§4). The defence is a detector (a logistic regression on 17 likelihood and similarity features from two small evaluator models, plus a scanner for odd Unicode) that routes flagged texts to a rewriter. "Deterministic rewriting" here means **greedy decoding of an LLM paraphraser** (Gemma-2-2B-IT told to keep meaning and change wording, §3.5), not a fixed rule. Only the Unicode sanitiser is rule-based. The headline: applied to everything, the rewriter broke 103 of 104 synonym messages; gated by the detector at a 1% false-alarm target, it broke 1 (Table 5). A four-round replay on 48 parents let a scripted attacker switch channel after a failed delivery. That raised delivered bits, but no contrast survived multiple-testing correction (Table 7).

## Key numbers
- Populations: 480 planned attacks, 423 accepted (155 rank, 108 synonym, 160 Unicode); the main matched set is 104 parents × (clean + 3 channels) = 416 records (Table 3, p. 7).
- Detector on the 416 records: AUROC 0.9037, AUPRC 0.9690 against a random baseline of 0.75, because 75% of records are attacks. Per channel: rank 0.9859, synonym 0.7251, Unicode 1.0000 (§4.1, Table 4, p. 10).
- At the 1%-FPR gate it intervened on 51/104 rank attacks, 1/104 synonym attacks and 104/104 Unicode attacks, and on 1/104 clean answers (0.96%) (§4.1, p. 9).
- **Table 5 (p. 12), share of messages disrupted, for always-on rewriting / F1 gate / 1%-FPR gate:** rank 100 / 100 / 49.04%; synonym 99.04 / 69.23 / 0.96%; Unicode 100 / 100 / 100%. **Clean answers rewritten: 100 / 33.65 / 0.96%.**
- The rule-based Unicode sanitiser "disrupted every Unicode payload while leaving rank and synonym payloads intact" (§4.2, p. 10).
- Three-seed randomised rewriting: synonym messages survived 10 of 312 rewrites (3.21%), so no better than greedy (§4.2).
- Adaptive replay, total delivered bits R0–R3 (Table 6, p. 12): deterministic defence 40 (frozen) vs 67 (channel migration); randomised defence 41 vs 70. Migration beat the frozen attacker for only 6 or 7 of 48 parents; q = 0.1255 after correction (Table 7, p. 14).
- Cost on clean text in the adaptive replay: 16 of 48 clean answers were rewritten every round. Mean embedding similarity among those 16 was 0.960, minimum 0.90 (§4.6, p. 12). The similarity is judged by the same Gemma checkpoint that rewrites.
- In the worked example, the clean answer itself was flagged by 9 of 10 detector models (App. C, p. 23).

## Critique
- **The "deterministic rewriter" is an LLM paraphraser.** It is greedy, so it repeats, but it is not a rule and it rewrites every sentence. The 103/104 result therefore says "a full LLM paraphrase breaks a 1–4-bit synonym code", which is unsurprising: the synonym decoder fails as soon as the slot word is absent (App. C, A6).
- **Weak, artefact-laden attacks.** The rank channel produced text with visible typos ("pro Crastination", "calenders", "schedulING", App. C A3), which explains its 0.986 AUROC. The synonym messages carry 1–4 bits. Neither looks like what a capable model would produce.
- **The gap is mostly the detector, not gating as such.** Synonym AUROC is 0.73, so at a 1% false-alarm gate almost nothing is routed. The paper says as much (§5.1), but the headline contrast (103 vs 1) mixes a near-perfect transform with a near-useless detector on that channel.
- Small and narrow: two 7B source models, 20 prompts, a scripted attacker choosing from a fixed catalogue with no learning (§6). Adaptive gains rest on 6–7 parents; the adaptive detector was trained on the same parents and topics (§3.6, §6). The robustness and system-analysis plans were fixed after outcomes were known (§3.8).
- Utility is a model-based proxy (embedding similarity, a YES/NO compliance score), scored by the rewriter's own checkpoint. No task-level or human check (§6). For code, "similar embedding" would say nothing about behaviour.
- Text only: no code, no monitor, no honeypots. The receiver is a decoder, not a monitor that must also pass honeypots.

## Relevance
**Overlap with A's novelty claim: none on the core, partial on one design lesson.** Nothing here is code, a structural rewrite, a collusion monitor, real collusion data, a behaviour check, or a cost to honest *detection*. The rewriter is an LLM, and the setting is text steganography between a sender and a decoder.

What it shares with A is the routing lesson, and here the parallel needs care.
- **StegoGuard's reason to rewrite everything is coverage.** A gated defence only protects what the detector routes, so a channel the detector misses passes untouched (Table 5).
- **A's reason is indistinguishability.** On BigCodeBench, A's rule cleared 146 attacks but rewrote no honeypot loop, and 106 cleared attacks gained an index loop, so "was rewritten" became a new signal for the monitor.

StegoGuard never asks whether *being rewritten* is itself visible to the receiver. Its receiver only decodes; it does not have to tell attacks from honeypots. So it supports "apply the transform to everything" for a different reason than A, and it does not anticipate A's trace finding. A's rule is in one sense already "unconditional": it runs on every program. But it only *fires* on one pattern, so in effect it acts like a gate, which is the case StegoGuard warns about, by another route.

Two smaller points A can use.
- The one rule-based step in the paper, the Unicode sanitiser, removed 100% of its own channel and 0% of the others (§4.2). That is the "one rule kills one wink" result A also reports, from an independent setting.
- StegoGuard reports the cost on clean inputs both overall and conditional on being rewritten (§4.6), because the unchanged majority hides the cost. A should report its cost to honest detection the same way: over all code, and over the programs the rule actually changed.
