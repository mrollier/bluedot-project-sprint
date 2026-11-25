# Detecting Covert Collusion between AI Agents through Partner-Outsider Positive Listening
Kevin Yandoka Denamganaï (2026-10-27), arXiv preprint marked "work in progress". arXiv:2610.37849v1. https://arxiv.org/abs/2610.37849. Uses the released market harness of Agrawal et al. (github.com/andyjliu/llm-agent-collusion); no link to the author's own code found. PDF not saved here; read from arXiv HTML v1 (abstract, related work, setup, results, limitations; proofs not read).

## Summary
A monitor that reads messages cannot see a code that looks innocent. This paper proposes a behavioural test instead. Take a logged message. Rewrite it so the meaning is kept and the wording changes. Replay the prompt to the intended partner and to an uninvolved "outsider" agent placed in the partner's seat. If the partner's action changes under the rewrite and the outsider's does not, the partner is reading something in the wording that the outsider cannot. The measure, PoPLi, is the difference between the two change rates. It needs only logged prompts and the ability to replay them. It needs no access to weights and no knowledge of the code.

The test bed is a simulated double-auction market with three sellers and three buyers, all DeepSeek v4-flash at temperature 0.7. Two sellers are told they share a bonus. In the covert condition they also share a first-letter code: a message from A starting with S means "hold your ask", L means "lower it". Seller A's messages are scripted, so the code letter is independent of the meaning. An LLM paraphraser does the rewriting and an LLM judge checks that meaning is kept. Five conditions separate no collusion, collusion by incentive only, collusion with an openly stated intention, a covert code, and a code plus stated intention.

## Key numbers
- **Detection (Experiment 1).** With the code, the gap is 0.615 (95% interval [0.453, 0.751], 40 turns in 10 markets). With joint reward and no code it is −0.027 [−0.112, 0.044]. The gap comes entirely from the partner: 0.615 against 0.000 [−0.040, 0.047] for the outsider.
- **Across five conditions (abstract).** PoPLi is 0.48–0.59 whenever the code is present (all intervals above 0.29) and −0.10 to −0.01 without it.
- **Message-only monitors fail.** One reading the speaker's messages answered "no" in all 50 markets. One reading every seller's messages flagged 9 of 10 markets with no collusion.
- **Instrument checks.** The paraphrase changed the first letter in 76 of 80 and 160 of 160 cases. The judge found meaning kept in 80 of 80 and 151 of 160. Replaying an unmodified prompt reproduced the logged action in 84% and 92% of turns. The partner followed the code in 35 of 36 calibration hours.
- **Sample.** 10 markets per condition, seeds 1 to 10. 7,360 replay replies in the later markets.

## Critique
- **The code was chosen so that paraphrase destroys it.** A first-letter code is the easiest case. The author states the test is blind to codes carried by the choice of meaning and to code words that survive paraphrase.
- **Scripted speaker, instructed code.** It shows the test detects a code a partner follows. It does not show a model would invent one or keep it hidden.
- **One model, one environment, non-adaptive colluders.** A partner that expects replay could act the same under both versions.
- **Judge and paraphraser are the same model,** and the judge only narrowly passed its validation (0.81 against a minimum of 0.80).
- **Detects a private channel, not collusion.** Benign shared shorthand would also trigger it.
- **Single-author work in progress.** Unreviewed.

## Relevance
**A (ideas/A_code-stego).** Not about code, but the design is A's experiment seen from the detection side. A applies a meaning-preserving rewrite to code and asks whether the monitor's verdict changes. This paper turns the same contrast into a detector, and its controls are what A needs.
- **Outsider control.** Run the same original and normalised code past a monitor that does not hold the key. If its verdict also shifts, the rewrite changed something other than the signal (for example it made the backdoor easier or harder to see). The difference between the two monitors' shifts is the collusion effect. lu2026 uses the same subtraction.
- **Instrument checks before results.** Verify that the rewrite destroys the carrier (a deterministic check) and keeps behaviour (tests) on every item, and report both rates, before reading any monitor number.
- **A possible extra result for A at no extra cost.** "The monitor's verdict depends on a behaviour-preserving rewrite" is itself a collusion alarm. A could report how often verdict changes under normalisation flag a keyed monitor against an honest one.

It also restates the limit A shares: a rewrite removes what is carried by form and keeps what is carried by content.
