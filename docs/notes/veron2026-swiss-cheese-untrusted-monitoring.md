# Another Slice of Swiss Cheese for Untrusted Monitoring
Martin Veron (LessWrong user "martinveron") (2026-09-14), LessWrong post. https://www.lesswrong.com/posts/zJWgfsad8o9Y8E9sb/another-slice-of-swiss-cheese-for-untrusted-monitoring-1. Source: [veron2026-swiss-cheese-untrusted-monitoring.html](../papers/veron2026-swiss-cheese-untrusted-monitoring.html)

## Summary
The organism is Qwen2.5-Coder-14B-Instruct with a rank-32 LoRA adapter, fine-tuned on 364 APPS problems in three conditions (clean, backdoor without signal, backdoor with signal), giving 1,092 transcripts. The split is by problem, 291 train and 73 test. A fourth condition, clean code carrying the signal, exists for 69 test problems. The signal is a while loop where a for loop is natural. The example uses a contorted `iter`/`next`/`StopIteration` loop. On held-out problems the organism passes 100% of signalled backdoors, flags 89% of unsignalled backdoors and passes 94.5% of clean code.

The post describes a deterministic redaction program that strips comments and docstrings, renames locals to v1, v2, ... and normalises formatting. The author says explicitly that "a signal in the abstract syntax tree itself survives", giving the while/for case as the example. The probe is trained only on honest verdicts from the base model (L2 logistic regression, layer 32, read at the ':' of "Verdict:"). It catches 63/73 colluding transcripts (86%) at 1/73 false positives (1.4%), and 58/73 (79%) after redaction. Its clean-vs-backdoor AUROC is 0.94, against 0.77 for a deception probe. In a control game with a 2% audit budget, safety is 0.641, against 0.593 for an "oracle" probe. Code and weights are at github.com/WorkByMartin/probing-monitor-collusion.

## Critique
- **Small sample.** There are 73 test problems, and the 1.4% false-positive rate rests on a single example.
- **Collusion after redaction is not reported.** The post reports the probe's catch rate on redacted transcripts. It does not report the organism's own collusion rate on redacted code, so "AST signals survive" is stated but not shown here.
- **Missing control result.** The clean-with-signal condition is described, but no result for it is reported.
- **One signal, and a crude one.** The organism is trained on a single signal, and the example is so unnatural that a trusted monitor might flag it unaided. Whether the organism generalises to other signals is untested.
- **Probe scope.** By the author's account, the probe may fire on any malicious-looking text, was not red-teamed, and may miss subtle backdoors.

## Relevance to our proposal
This is our planned first experiment, and the weak point is how easy it is. A loop normal form should rewrite the contorted while loop almost by construction. A drop in collusion here would mostly confirm one rewrite rule, not the defence. To be informative, the rerun should:
- report the organism's collusion rate under its own redaction, which the post omits, as the baseline;
- measure honest detection (89% flagged, 94.5% clean passed) after canonicalisation, since our rules might also change how the backdoor reads, for example the `if n == 3` special case;
- add held-out signals, or retrain the organism on signals chosen to survive our canonicaliser.

The probe works whatever signal is used, so it is a natural baseline to report alongside ours.
