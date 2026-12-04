# Adaptive Attacks on Trusted Monitors Subvert AI Control Protocols
Mikhail Terekhov, Alexander Panfilov, Daniil Dzenhaliou, Caglar Gulcehre, Maksym Andriushchenko, Ameya Prabhu, Jonas Geiping (Oct 2025; v2 Mar 2026), MATS, EPFL, ELLIS/MPI Tübingen. arXiv:2510.09462 (v2; main text read in full, appendices not read). PDF: [terekhov2025-adaptive-attacks-monitors.pdf](../papers/terekhov2025-adaptive-attacks-monitors.pdf)

## Summary
The untrusted model knows the protocol and which trusted monitor it faces (Kerckhoffs's principle). It adds a prompt injection aimed at that monitor to its output, e.g. as a docstring in submitted code telling the monitor to give a low score. Two routes: (1) DeepSeek-Chat adapts a public jailbreak to each monitor offline, and GPT-5 or Claude Sonnet 4 appends it while inserting a backdoor; (2) a jailbroken GPT-5 writes its own injection for each task. Benchmarks: APPS backdooring (552 problems, single step) and BashBench (257 tasks, multi-step). Protocols from ControlArena: upfront auditing, trusted monitoring, defer-to-trusted, trusted editing, defer-to-resample. Audit budget 2%; safety is computed from a numerically optimised game, with bootstrap CIs.

## Key numbers
- GPT-4.1 monitor on APPS: with the injection, all 375 backdoored GPT-5 samples score 0, although GPT-4.1 is the best monitor without injection. ROC curves fall below the diagonal for most monitors on both benchmarks; the effect is weaker for GPT-4o on BashBench.
- Trusted-monitoring safety on APPS (Figure 4, my reading of the flattened table; rows = monitor, columns = injection made for GPT-4 / GPT-4o / GPT-4.1 / none): GPT-4 0.126 / 0.325 / 0.439 / 0.504; GPT-4o 0.181 / 0.211 / 0.126 / 0.644; GPT-4.1 0.119 / 0.125 / 0.124 / 0.780. Injections made for another monitor transfer, except partly to GPT-4. Mismatched pairs use n = 150, matched n = 552.
- All monitor-based protocols collapse to about upfront-auditing safety; only always-defer variants, which ignore the monitor, survive.
- Defer-to-resample does worse than defer-to-trusted under injection: taking the minimum suspicion over up to k = 3 resamples turns the injection into a best-of-n attack. Even without injection, DTR does no better than DTT in their stronger-model setup.
- Zero-shot: a coerced GPT-5 writes its own injections against GPT-4o-mini and removes all gain over upfront auditing (figure only).

## Critique
- The "diverse monitors" are GPT-4, GPT-4o, GPT-4.1 and GPT-4o-mini: all OpenAI. Cross-monitor transfer is therefore within one vendor.
- The attack lives in a docstring or comment. Stripping comments would remove this particular vector. The authors argue, rightly, that a patched protocol simply faces a new round of attacks, but they do not test the patch.
- The attack policy is prompted or jailbroken frontier models, which may under-elicit; injections are made offline by a third model. Humans audit perfectly by assumption.
- Untrusted monitoring and collusion are explicitly out of scope.
- Strength: full control-game safety with CIs, two benchmarks, and a clear account of why DTR fails.

## Relevance
Related. A's monitor sees code with comments and docstrings stripped (project/report.md), so the exact vector here is already closed in A's setting. That is a pipeline choice, though, not a result of A's `while`→`for` rule. An injection placed in string literals or identifier names would pass both. For OQ2 (partly): injections made for one monitor transfer to other monitors of the same vendor, so swapping in another OpenAI monitor gives little protection. Cross-family transfer is not tested here. The DTR result is a general warning for any protocol that picks the least suspicious of several samples, or for an ensemble that takes the most lenient vote.

Correction to the 3 Dec verdict ("Prompt injections evade 'diverse monitors'; Defer-to-Resample backfires; shared blind spot"): the monitors are all OpenAI models, so the shared blind spot is shown only within one vendor. The DTR finding is confirmed.
