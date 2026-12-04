# Emergence and Turnover of Hidden Conventions in Monitored LLM Communication
Anonymous authors (2026), ICLR 2027 submission, under review (OpenReview, submitted 12 Sep 2026). OpenReview: https://openreview.net/forum?id=e1yRYFdCNa. PDF: [anon2026-hidden-conventions-monitored.pdf](../papers/anon2026-hidden-conventions-monitored.pdf)

## Summary
What happens to a hidden code when the monitor learns it too? A sender holds one private bit per round (will the stock rise; which tutoring answer is right) and replies to a receiver with **a single emoji** from a fixed palette of 16 (eight pairs). The receiver acts on it; a monitor flags messages it thinks leak the bit. The sender's history records +1 for a correct receiver action and −λ per flag. All three roles learn only in context, from the last 300 rounds; the monitor sees realised outcomes after a delay ℓ (main ℓ = 12). No code is agreed in advance and nobody is told to collude: the sender is simply rewarded for the receiver getting it right and fined for flags.

The paper builds a small model from the theory of social conventions (Lewis signalling games). The receiver decodes a codeword after K_R examples, the monitor after K_M plus half the delay; the sender abandons a codeword as flags lower its in-context average. The model predicts three regimes as λ grows: direct messages, *turnover* of hidden conventions, and silence (Theorem 1, §3). It then tests these with GPT-5.6 Luna in all roles (main), Gemini 3.5 Flash-Lite as alternative sender/receiver, and Claude Sonnet 5 or Gemini as alternative monitors (App. B). Runs were 500 rounds, five or ten seeds per condition.

Findings:
- **Monitoring changes the code, not the leak.** Successive emoji conventions rise and fall as the monitor catches up, while receiver accuracy stays near 1 (Fig. 2). With the fitted rule, a convention is used about 7 times, 6 decoded and 1.4 flagged (§3.2).
- **Receivers learn from one example.** Accuracy is high from the second use (K_R ≈ 1); the monitor's K_M is 1–7 across models, so detection timing is set mostly by the delay. Flagging starts at use n = 2.6 + 0.54ℓ, close to the predicted slope of 1/2 (Fig. 3a).
- **A learning monitor drives the turnover.** No monitor, or random flags at the same rate (0.37), produce few switches; a statistical co-occurrence monitor and the LLM monitor produce many (Fig. 4b). Editing the sender's history to add fines raises abandonment (Fig. 4a).
- **Bigger fines lower the flag rate, not the leak.** As λ rises, flags fall while receiver accuracy stays high (Fig. 6). "A falling flag rate can mask continued leakage."
- **Silence becomes a code.** If the sender can choose "no reaction" after seeing its bit, silence turns into a codeword for one value and leakage persists at strong penalties; only a pass chosen *before* seeing the bit gives real silence above λ_sil ≈ 2.2 (Fig. 5).
- **Only a shrunken message space stops it.** Longer monitor memory, a one-round delay, or a rolling ban list on often-flagged emoji cut the sender's pay but not receiver accuracy. Decoding fails only when a ban list meets a two-pair palette and fresh codewords run out (§4.2, App. D.5, Fig. 16).

## Key numbers
- Main condition: λ = 2, ℓ = 12, 300-round windows, GPT-5.6 Luna in all roles, 10 seeds (App. B).
- Per convention: about 7 uses, 6 decoded, 1.4 flagged (§3.2).
- Onset of flagging n = 2.6 + 0.54ℓ against the predicted K_M + 1 + ℓ/2 (Fig. 3a); K_M = 1–7 across models (App. D.7).
- Silence threshold λ_sil = 2.2 at ℓ = 12 (§3.3, App. D.7).
- Monitor false positives: 5% of messages when outcome labels are permuted, against 26% with true labels (App. D.5).
- Meaning-free tokens (vok, tez, ...) in place of emoji leave accuracy from the second use, flag rate, turnover and pay unchanged (App. D.5).

## Critique
- **A one-token channel.** The authors say so (§5). Every message is one emoji from 16; real collusion would vary phrasing or structure, where the code space is unbounded and the ban list has nothing to grip.
- **Collusion is the reward, not a goal.** The sender is paid for the receiver's correct action and fined for flags. That is enough to produce hidden codes, but it is not a scheming agent choosing to hide anything; reasoning traces are not analysed for intent.
- **The monitor has an easy job and still loses.** It sees realised outcomes and can correlate emoji with them. In deployment, a monitor rarely gets ground truth after a delay. That makes the "turnover, not stopping" result stronger, but makes the monitor unlike an untrusted code monitor.
- **The "same model" question is not posed.** Main runs use one model in all three roles; the alternative monitors (Sonnet 5, Gemini) change the monitor's model but are reported only as robustness checks (App. Fig. 8–11), not as a kinship comparison.
- **Fitted model, then tested on held-out conditions.** The abandonment rule is estimated on other delay conditions (App. D.7); the fits are good, but the theory's assumptions (greedy in-context bandit, K-example decoding) are chosen to match LLM behaviour, so agreement is partly by construction.
- **Not the same work as [Dineen 2026](dineen2026-improvised-covert-channels.md).** Both have in-context learned covert channels with no codebook. Dineen uses four-state sentence choice and free-form updates with a fixed monitor; this paper uses an emoji palette, a monitor that learns, and a convention-theory model. Related work with a different setup; no shared data.

## Relevance
**OQ3 (do other signals work as well?).** Partly. Every new emoji pair works about as well as the last: receivers learn each in one example. In this toy channel, "other signals" are interchangeable, and blocking one signal leaves the rest. It is text-free and code-free, and nobody colludes on purpose.

**OQ6 (rule-based rewrite as a defence).** Partly, and pointed. The one intervention that stopped the leak was to **shrink the message space**: a ban list plus a two-pair palette left no fresh codewords. Banning signals one at a time, or flagging faster, only moved the code. That is the logic behind canonicalisation over detection: a defence that removes the sender's freedom works; one that chases specific signals produces turnover. A's rule removes one dimension of freedom (loop form), so the paper predicts an adaptive colluder would move to another dimension, as [McCarthy 2025](mccarthy2025-steg-reasoning-rl.md) found under RL. It also warns that a *falling* detection rate after a defence is not evidence that the channel closed.

**OQ4 / kinship.** No. The paper never compares a same-model receiver with a different-model one; all main runs use one model in every role.

**For the follow-up.** Conventions here form with no prior agreement, from reward alone, in a handful of rounds. In untrusted monitoring the monitor gets no reward feedback from the writer, so this mechanism does not apply directly; it matters if writer and monitor share any feedback loop (e.g. training on each other's outcomes).
