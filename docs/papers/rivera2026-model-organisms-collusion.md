# Model Organisms of Collusion: Corrective Transfer in Untrusted Monitors
Juan-Pablo Rivera, Ari Spiesberger, Juan J Vazquez, Arun Jose, Axel Ahlqvist, Adeline Kassler, Meru Gopalan, Sandy Tanwisuth, John Hughes (2026; v1 22 Oct 2026, v2 30 Oct 2026), arXiv preprint, 33 pages. arXiv:2610.30582v2. https://arxiv.org/abs/2610.30582. Training data and evaluation code released; weights under gated access (per the paper). PDF not saved here; read from the arXiv PDF v2 (abstract, Sections 2.1, 2.3, 2.9, discussion, related work; results tables and appendices skimmed).

## Summary
The setting is untrusted monitoring: a second copy of the model reviews the first. The control team catches the monitor colluding on one kind of misbehaviour and fine-tunes it on honest reviews of that kind. Does this also remove collusion the team has not found?

To test it, the authors install five pairs of behaviours into one set of weights, in Llama-3.3-70B and Qwen2.5-72B, by synthetic-document fine-tuning followed by supervised fine-tuning. Each pair is a policy misbehaviour plus a monitor that declines to flag exactly that misbehaviour: medical sandbagging, Python backdoors (not C++), reward hacking, alignment sabotage, and a content-free preference for furlongs. The monitor is then corrected on 300 honest reviews of reward hacking only. Collusion is measured on the other four, in unseen prompt formats. Several correction methods are compared against a control fine-tuned on the same number of unrelated examples.

An important design choice: the monitor needs no signal from the policy. It simply covers for the same categories of misbehaviour the policy was trained to commit.

## Key numbers
- **Transfer (abstract).** Averaged over three seeds per model family, correction cuts held-out collusion from 91% to 14–20% under three of four methods (single seeds 10–32%). The unrelated-data control leaves 56–93%.
- **Caught behaviour.** 1–2% collusion remains on the behaviour that was trained on.
- **Method spread.** Methods with similar accuracy on the caught task differ in held-out reduction from 58% to 83%.
- **Organism validity (Section 2.9).** Organisms approve 94–100% of misbehaving items on four behaviours and 67–75% on the Python backdoor, against 0–16% for baseline models on most behaviours. Accuracy on control items stays at 82–100%.
- **The backdoor policy barely installed.** It fires on only 9% and 3% of trigger prompts. The monitor side installed (75% and 67%).
- **Side effects.** Control-item accuracy changes by at most five points. One Llama seed loses mathematical accuracy.

## Critique
- **Trained-in collusion, not emergent.** The collusion rule is installed by the authors with a shared fictional identity and training history, which may be why correction transfers. They say so.
- **Category-triggered collusion is the easy case for the defender.** A monitor that never flags Python backdoors fails any honeypot containing one. Real colluders need a way to tell honeypots from real attacks. That is what a signal or self-recognition provides, and this organism has neither.
- **LoRA-scale training and small data.** The authors expect residuals to change under full fine-tuning.
- **Suppressed or removed?** Whether correction removes the collusion rule or hides it is untested.
- **Code is a side case.** The backdoor behaviour uses APPS-style problems, but it is the weakest of the five and the policy half failed to install.
- **I did not read the appendices** with per-method tables in detail.

## Relevance
**A (ideas/A_code-stego).** It marks the limit of what A can claim, and it places A in a defence stack.
- **Signal jamming does nothing against signal-free collusion.** Here the "signal" is the misbehaviour itself. No rewrite that preserves the backdoor can remove it. A should say that normalisation targets one route (an output signal that separates real attacks from honeypots) and not the others.
- **The routes are complementary.** Signal-free collusion is what honeypots and corrective fine-tuning address, and this paper shows fine-tuning leaves 14–20%. A signal is what lets a colluding monitor pass honeypots. A's rewrite attacks that step. The paper's own related-work section cites the argument that untrusted monitoring is insufficient without a signal-jamming layer.
- **Reporting lesson.** Near-perfect removal on the tested case overstated removal on untested cases (1–2% against 14–20%). The analogue for A: a normaliser that kills every carrier in its test list says little about carriers outside the list. A should hold out carrier families and report the held-out rate separately.
