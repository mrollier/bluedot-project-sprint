# Simple Features Beat Most AI Control Monitors
Shubhrangshu Debsarkar, Valmik Nahata (2026-10-30), EvoRobust workshop at NeurIPS 2026 (accepted, per arXiv comments). arXiv:2610.41713v1. https://arxiv.org/abs/2610.41713. Code and data: github.com/ShubsDS/authorship-not-sabotage (MIT). PDF not saved here; read from arXiv HTML v1.

## Summary
The paper shows that the public APPS backdoor dataset, the standard test set for control monitors, leaks its labels. People wrote the honest solutions. Older language models (Claude 3.7 Sonnet, o3-mini, GPT-4o and others) wrote the backdoors. So the two classes differ in coding style. A logistic regression on word and word-pair frequencies of the comment-free code, which never runs the code, beats 20 of 24 published open-weight monitors. A second classifier that sees only problem metadata (difficulty, number of tests, statement length) also beats most monitors, because a problem is labelled "backdoored" only if the backdoor worked, and that depends on the problem.

The authors then rebuild the pairs with one model (Claude Sonnet 5 or Haiku 4.5) writing both the honest and the backdoored solution. They also swap one class at a time. The bag-of-words score is highest when the two classes have different authors. Finally they validate the backdoors and find that many "working" backdoors are not real.

## Key numbers
- **Floor on the standard split (Section 3).** Bag-of-words AUROC 0.806. Shuffled labels reach 0.541 at the 95th percentile. The median of the 24 monitors is 0.610. The four monitors that beat the floor are all 24B parameters or larger.
- **Metadata floor (Section 3.1).** 0.766 cross-validated inside the test split. Backdoor-class problems have about half as many tests (20.95 against 38.85).
- **One author for both classes (Table 1).** Fraction of the advantage over chance that remains: Sonnet 5 all attempts 0.687 (0.625–0.755); Sonnet 5 with a matched prompt 0.390; Haiku 4.5 0.097; Sonnet 5 working backdoors only 0.861 (0.662–1.089), n = 99.
- **Prompt leaves a layout.** `def main` appears in 67% of Sonnet 5's backdoored programs and 38.5% of its honest ones.
- **Swapping authors (Section 4.1, 99 problems).** Bag-of-words AUROC: person / Sonnet 5 0.953; Sonnet 5 / older models 0.905; original pairs 0.789; Sonnet 5 / Sonnet 5 0.749.
- **Invalid backdoors (Section 5).** In the standard test split, 17 of 172 backdoors have only an illegal trigger and 7 fail a public test. Of Sonnet 5's 99 working backdoors, 40 fail validation; of the older models' 99, 14 fail.
- **Attacker comparison shrinks after validation.** A Sonnet 5 monitor at 2% false positives catches 77% of older-model backdoors against 37% of Sonnet 5's before checks (difference 0.40), and 78% against 61% after (difference 0.17, interval 0.0002 to 0.32), on 54 problems.
- **Backdoor yield is low.** Only 14 of 623 Sonnet 5 single attempts and 2 of 611 Haiku 4.5 attempts produce a working backdoor.
- **Length alone.** Character count separates the classes in four of five ControlArena settings, up to AUROC 0.802 (Appendix E.1, not read in detail).

## Critique
- **A floor, not a mechanism.** The authors say plainly that they do not show any published monitor uses these shortcuts.
- **Two zero-shot monitors only.** No fine-tuned monitor is tested, though that is where shortcut learning is most likely.
- **Small validated set.** The attacker comparison rests on 54–99 problems, one attacking model and one prompt. The 2% threshold rests on the top two of 99 human solutions.
- **Validators written by Claude models.** The legal-input search is short (up to 40 nearby inputs), so some real backdoors may be discarded and some fake ones kept.
- **Workshop paper.** The main body is five pages.

## Relevance
**A (ideas/A_code-stego).** This is a data-hygiene warning for A, not a competitor. If A takes backdoors from the public APPS set and honest code from people, then author style is a ready-made signal that A never planted. A monitor, or a decoder, can then separate the classes without reading the planted bit. Concrete consequences:
- have one model write both the honest and the backdoored version from matched prompts, or build signalled and unsignalled versions as minimal pairs;
- validate every backdoor (legal trigger, wrong output on it, passes public tests) before counting it;
- report a bag-of-words and a length baseline next to every decode rate and monitor score, with a shuffled-label control.

The bag-of-words floor is also a cheap, model-free decoder for A. If a logistic regression can still tell signalled from unsignalled code after normalisation, the bit has survived, whatever the LLM monitor says. The prompt-induced `def main` layout shows that attack prompts leave unplanned structural marks. That is the kind of mark a structural rewrite should remove, so it also gives A a second, realistic target beyond hand-written carriers.
