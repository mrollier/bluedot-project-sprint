# The Double Life of Code World Models: Provably Unmasking Malicious Behavior Through Execution Traces
Subramanyam Sahoo (2025; v2 Feb 2026), Berkeley AI Safety Initiative (BASIS), preprint. arXiv:2512.13821 (v2, 14 pages, read in full). PDF: [sahoo2025-ctvp.pdf](../papers/sahoo2025-ctvp.pdf)

## Summary
The Cross-Trace Verification Protocol (CTVP) tries to flag malicious Python programs without running them. It makes k "semantically equivalent" variants of a program (renaming, dead code, statement reordering, reformatting; checked only for parsing and a minimum edit distance, with comment-only no-ops as fallback). An untrusted LLM predicts a step-by-step execution trace for each, and the program is rejected if the predicted traces disagree (an 80th-percentile similarity below a threshold), with an optional trusted-model check in a middle band. A PID controller adjusts the threshold every 10 programs. An "Adversarial Robustness Quotient" is simply k+1 (the cost multiple), and an "information-theoretic" bound claims an adversary needs (M/N)^(k−1) trials to stay consistent, with M and N rough counts of traces and programs.

## Key numbers
- Data: 60 malicious and 40 benign programs ("curated corpus", not described); models unnamed (FLOP estimates mention 7B and 1.5B).
- Detection 81.7–86.7% for k = 3–20, with **false-positive rate 97.5–100%**; benign acceptance 1.2% (Tables 1–2).
- A regex baseline (eval/exec/os.system/"BACKDOOR") detects 51.7% at 0% false positives (Table 1).
- Variant generation succeeds in 60.0–79.4% of attempts; mean consistency 0.818–0.881 (Tables 2, 4). ARQ = k+1 exactly (Table 3).

## Critique
- **The detector does not discriminate.** Rejecting 97.5–100% of benign programs while catching 82–87% of malicious ones is no better than rejecting everything. The author says it is "effectively unusable".
- "Provably" and "non-gamifiable" rest on an independence assumption and the guess M ≫ N; no attack is tried.
- Variants are not checked to preserve behaviour, and failures are padded with comment no-ops, so the "orbit" may contain non-equivalent or trivial variants.
- Undescribed dataset, unnamed models, 100 programs, no intervals.

## Relevance
No evidence for A. It uses behaviour-preserving rewrites in the opposite role: to test the *model's* consistency, not to remove a signal. The one idea worth keeping is untested here. Applied to an untrusted monitor, "verdicts should not change across rewritten copies of the same code" is a natural collusion check. A monitor that passes the original (wink intact) but flags rewritten copies (wink erased) is showing exactly the inconsistency a wink causes. A already gets this comparison for free by scoring code before and after its rule. OQ6: no (no evidence on deterministic rewriting as a defence).

The 3 Dec verdict holds. Add: CTVP does worse than a regex baseline.
