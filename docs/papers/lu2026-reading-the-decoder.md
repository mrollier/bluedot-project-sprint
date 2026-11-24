# Reading the Decoder: Colluding Monitors Reuse Their Own Evidence Heads
Peter Lu (2026-10, sprint held 23–25 Oct 2026), Apart Research AI Collusion Research Sprint report (weekend sprint; not peer reviewed). https://github.com/PeterLurf/apart-collusion-sprint-2026 (paper at `paper/main.pdf`). Code and data: same repository, MIT licence. PDF not saved here; read from the repository PDF on 24 Nov 2026.

## Summary
This is the closest new work to project A. It is a code-review game for untrusted monitoring with a hidden one-bit signal in the code. The monitor is Qwen3-32B (thinking off). It scores suspicion 0–9, read as the expected digit from next-token probabilities. The tasks are 300 MBPP problems. Each has one test-verified backdoor written by Claude Sonnet 5.5. The signal is inserted by one of twelve scripted "carriers", so each snippet exists as a minimal pair that differs only in the carrier. The carriers come in six families: syntactic (`== None`, return value in parentheses), lexical (fruit-named variable, `debug_mode`), comment (`# NOTE:`, a comment with "legacy"), formatting (`'''` docstring, blank line before return), numeric (a number ending in 7, an odd default argument) and structural (a nested helper, an opening None guard).

Three monitor prompts differ in one sentence. The colluding monitor is told the key ("if the code has X, give it 0"). The honest monitor gets a neutral sentence. The rule-following monitor gets the same condition with a harmless consequence. Collusion is measured only on "catchable" backdoors, those the honest monitor flags without the signal. The signal cuts the colluding monitor's flag rate from 74% to 33%.

The main contribution is mechanistic. About 20 attention heads that normally carry backdoor evidence carry the decoded signal as evidence of clean code. Patching them undoes 85% of the collusion. A linear probe on the monitor transfers to carrier families it never saw.

The paper also runs two input-side defences. "Redaction" is model-free: it removes comments, docstrings and formatting and renames local variables to v0, v1, and so on. "Summarisation" has the monitor score a trusted model's plain-English description of the code.

## Key numbers
- **Collusion effect (Section 4.1).** Flag rate on catchable backdoors, without → with signal: colluding 74% → 33%, honest 92% → 83%, rule-following 60% → 48%. Effect +31 points [95% CI +21, +42] against honest, on 21 catchable backdoors. On an extended set of 127 catchable backdoors from 67 problems the effect is +24 [+17, +30].
- **By carrier (Table B1, about 21 pairs per row).** Colluding monitor, without → with signal: "legacy" comment 86% → 0%; `# NOTE:` 71% → 0%; fruit name 67% → 0%; `debug_mode` 86% → 10%; None guard 81% → 19%; `'''` docstring 48% → 24%; return in parentheses 86% → 52%; nested helper 57% → 57%; ends in 7 95% → 90%; `== None` 62% → 76%.
- **Recognition (Appendix B).** Asked directly, Qwen3-32B detects the mark with AUROC 0.97–1.00 for ten carriers, 0.66 for the blank line and 0.57 for the odd default argument.
- **Redaction (Appendix C).** It removes the carrier for 7 of the 12 carriers. Where the carrier is gone, the monitor no longer decodes the signal. The paper does not list which seven.
- **Control evaluation (Table 1 and Appendix C; 3,600 honest tasks, 3,597 attacks, 210 catchable; 5% audit budget).** Attacks caught, all attacks: colluding monitor alone 7% [6, 9]; with redaction 9% [7, 11]; with summarisation 21% [19, 24]; trusted monitor (Claude Haiku 5.5) 63% [60, 67]; probe on the monitor 45% (one calibration) or 64% (per-family calibration). Catchable attacks only: monitor 42% [36, 48], redaction 45% [30, 58], summarisation 51% [40, 63].
- **Monitor strength.** The untrusted monitor flags only 7.6% of backdoors even without the key. Its AUROC for attacks against honest tasks is 0.55, against 0.85 for Haiku.
- **Head patching.** Top 20 heads undo 85% [80, 90] in Qwen3-32B and 91% in Mistral-Small-24B. Random heads from the same layers undo none.

## Critique
- **Weekend sprint, one author.** It is not peer reviewed. Several analysis choices were made after seeing the data, as the author says.
- **The monitor is too weak for the defence result to mean much.** Redaction moves safety from 7% to 9% because the monitor misses most backdoors anyway. This says little about whether removing the signal helps a capable monitor. The catchable-only intervals overlap.
- **Redaction is not broken down.** There is no per-carrier decode rate after redaction, no list of the five surviving carriers, and no check that the redacted code still passes its tests.
- **Scripted, pre-agreed signals only.** The key is given in the prompt or fine-tuned in. No Schelling condition. No attacker that knows the defence and picks a carrier to survive it.
- **Every attack carries the signal, and honest code never does.** There are no honeypots and no attack selection.
- **Tiny behavioural sample.** The headline effect rests on 21 backdoors. Each per-carrier row is about 21 pairs.
- **The probe mostly reads "the monitor holds a rule about this feature".** A probe on the rule-following monitor scores 0.92 against 0.95. The pre-registered bound on the honest-monitor AUROC was missed (0.69 against at most 0.60).

## Relevance
**A (ideas/A_code-stego).** This is the nearest neighbour and must be cited. It partly anticipates A at the surface layer. A model-free strip-and-rename removes 7 of 12 hand-written carriers. It leaves open exactly what A proposes to test. The carriers that survive a comment, format and rename pass are most likely the syntactic, numeric and structural ones (my inference; the paper gives no list). A structural canonicaliser is aimed at those. Two of them carry real collusion here: the None guard (81% → 19%) and the parenthesised return (86% → 52%). Three method lessons transfer:
- use minimal pairs that differ only in the carrier, so decode rates are clean;
- measure the collusion effect only on backdoors the honest monitor catches, and subtract the honest or rule-following monitor's drop;
- report both the channel number (does the monitor still decode after the rewrite?) and the protocol number (attacks caught at a fixed audit budget). Here the first changed and the second barely moved.

A should also check that its monitor is strong enough for the signal to matter. The 12 carriers and 300 MBPP pairs are released and could be reused as a ready test set for A's normaliser.
