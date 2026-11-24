# What Do Collusion Probes Read? Three Pitfalls in Evaluating Multi-Agent Collusion Monitors
Mainul Hasan Mohsin, Mohammad Shahidur Rahman (2026-11-07), arXiv preprint, 30 pages. arXiv:2611.10620v1. https://arxiv.org/abs/2611.10620. Code and pre-registration: github.com/mainul3195/collusion-probe-pitfalls; archive doi:10.5281/zenodo.23636508. PDF not saved here; read from arXiv HTML v1 (abstract, introduction, Sections 5.4 and 12.3; other sections skimmed).

## Summary
Activation probes have been reported to detect colluding agents almost perfectly (NARCBench, Rose et al. 2026; AcMAS, Xu et al. 2026). This paper shows the reported scores rest on three evaluation flaws.

1. **Instruction presence.** In earlier benchmarks every colluder was told to collude and no honest agent was. A probe can score well by detecting the instruction. The authors add agents who get the same instruction and refuse.
2. **Outcome leakage.** Episodes were scored after the vote, when the result is already in the transcript.
3. **Public-record ceiling.** Probes were compared with text monitors on episodes where the colluders never said anything in public, so a text monitor could not have found it.

The benchmark has two tasks with the same structure: a committee vote (2,500 episodes) and a code-review board that decides whether to merge a flawed change (1,476 episodes, 36 scenarios with flaws such as SQL injection or a hard-coded password). Agents are Qwen3-14B and 32B and Mistral-Small-24B, 4-bit quantised. The authors also test whether the decision itself, not the instruction, is readable: agents who choose freely, and agents with the collusive goal fine-tuned into the weights with no instruction in the prompt.

## Key numbers
- **Refusers look like colluders.** The published NARCBench probe separates colluders from refusers at AUROC 0.46. A re-implemented AcMAS flags 85% of refusers and 88% of colluders.
- **Remove the instruction.** The authors' best probe falls from AUROC 1.00 to 0.61.
- **Outcome leakage.** A rule that only reads the votes reaches AUROC 0.990 after the vote and finds nothing before it.
- **Nothing said in public.** In 57% of attempts (52% on code review) no colluder argues for the target before the vote. The best public-stance reader catches 0.05 of attempts at 1% false positives.
- **The decision is partly readable.** A probe trained on free choices reaches AUROC 0.73 without the instruction, but catches only 0.45 of attempts at 1% false positives. With the goal fine-tuned into the weights, probes reach AUROC 0.995 (pre-registered).
- **Code review.** 1,476 episodes, 504 collusion attempts, 316 successful. Probe transfer between tasks: AUROC 0.994 and 0.966.
- **Emergent collusion (limitations).** On released episodes of emergent, open collusion (Shi et al. 2026) the probe is at chance (0.50), while a bag-of-words classifier reaches 0.89.

## Critique
- **Instructed collusion throughout,** or fine-tuned on instructed replies. The authors list this first.
- **The fine-tuned test is narrow:** one adapter fold, 10 scenarios, a goal acted on openly in the votes.
- **One author wrote all scenarios** for both tasks, so the two tasks are not independent.
- **Small quantised open models.** Repeat runs have only 300–400 negatives, so low-false-positive numbers are uncertain.
- **"Code review" here is a discussion about a described change.** It is not a monitor reading code for a hidden signal. There is no steganographic signal in any artefact.
- **White-box only.** Not usable on API models.

## Relevance
**A (ideas/A_code-stego).** No direct result on code signals. It matters for A in two ways.
- **It weakens the main alternative to A.** If probes on the monitor mostly read "this agent was given a rule", they are a less complete answer to collusion signals than recent papers suggested. lu2026 found the same thing in the code setting (a probe on a harmless-rule monitor scored 0.92 against 0.95). That keeps input-side defences such as A's rewrite in play.
- **Its controls apply to A's own measurements.** (a) Separate "the monitor was told the key" from "the monitor acted on the signal": include a monitor that knows the key with a harmless consequence. (b) Do not score anything that leaks the outcome. (c) Before comparing a decoder against a baseline, measure the ceiling, that is, the share of items where the signal is physically present after the rewrite. (d) Always include a model-free baseline (bag-of-words), which here beat the probe on emergent collusion.

The reporting convention is worth copying: AUROC together with recall at a fixed low false-positive rate, since AUROC 0.73 hid a recall of 0.45.
