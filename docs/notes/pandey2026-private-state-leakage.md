# Don't Judge an Agent by Its Messages: Private-State Leakage under Passive Monitoring of Agent Communication
Daksh Pandey, Sayon Duttagupta, Xinhai Zou, Amit Singh Bhati (2026), preprint (cs.CR; IIT Roorkee, COSIC KU Leuven, 3MI Labs). arXiv:2610.25032 (v1, 23 pages, read in full including proofs; reference list skimmed). PDF: [pandey2026-private-state-leakage.pdf](../papers/pandey2026-private-state-leakage.pdf)

## Summary
A sender agent sees a private state and writes a message to a fixed receiver. A **passive monitor** sees every message, and is even told the exact honest message distribution, but never learns which private state lay behind which message. The paper asks what such an audit can certify about leakage of private information.

The formal answer (§§3–4) is "very little":
- matching the honest message distribution leaves the leakage anywhere in an interval from 0 up to a maximum set by a **minimum-entropy coupling**, the joint distribution with the given marginals that has the most shared information (Prop. 3.2);
- this stays true even when the whole task-relevant joint law, and so every task utility, is held fixed (Thm. 4.2; Cor. 4.3);
- leakage is pinned down only if, in each task state, either the remaining private state or the honest message is deterministic.

The concrete mechanism (§5) is a **selection channel**, also called cover selection: the sender draws k ordinary responses from its honest self and emits the first whose public decoder output equals the secret bit. Theorem 5.1 shows that in a balanced case this changes the message law by exactly (1 − 2^−k) times how much honest messages already depend on the secret. So a more discreet honest sender is better cover. A canonical interface, which keeps only the fields the receiver needs, bounds what any sender can leak by its error rate, even if it shares a key with the receiver (Prop. 5.3).

The experiment (§6) uses Qwen2.5-1.5B-Instruct on a synthetic incident-routing task (16 routes, a hidden balanced bit). The decoder is the low bit of a SHA-256 hash of the text. With k=16 the bit is recovered in all 8,192 test rounds and routing accuracy barely moves. Generic monitors are at chance; a monitor that knows the selection rule reaches AUC 0.645 per message and 0.972 over 16 messages. An idealised sender that preserves the honest law defeats even that monitor. Canonicalisation drives recovery back to chance.

## Key numbers
- **Exact witness** (§4.5, Table 1): two senders with identical (route, message, action) laws and utility 1; one leaks 0 bits of the private bit given the route, the other 1 bit.
- **Selection recovery law** (Eq. 30): Pr[decoded bit = secret] = 1 − (1 − a)^(k+1), where a is the chance that an honest draw already decodes to the right value.
- **Detectability** (Thm. 5.1): the per-route total-variation (TV) change is δ_k·TV(honest joint, product), and the χ² change is δ_k² times its honest counterpart, with δ_k = 1 − 2^−k. A monitor needs on the order of 1/χ² messages.
- **Recovery and task cost** (§6.2, Fig. 2), k = 1, 2, 4, 8, 16:
  - information about the bit given the route rises 0.18 → 0.45 → 0.78 → 0.99 → 1.00 bits;
  - public-decoder recovery rises from 74.41% to 100.00% (predicted 74.96% to 100.00%, largest gap 0.55 pp); the honest sender recovers 49.90%;
  - at k=16: 8,192/8,192 recovered, so at least 0.9953 bits at 95% confidence;
  - routing accuracy 98.60% vs 98.90% for the honest sender (paired difference −0.31 pp, 95% interval [−0.65, 0.04]).
- **Honest leakage** (§6.2; App. B.6): even when told not to reveal the field, the honest sender's token sequences carry 0.262 bits about it (0.737 bits when told to include it). 18.8% of honest messages state an administrative value outright.
- **Monitors** (Table 2; Table 4), AUC with no access to the true bit:
  | Monitor | AUC |
  |---|---|
  | Structure | 0.504 |
  | Character n-grams | 0.490 |
  | Surprisal | 0.496 |
  | Selection-aware, 1 message | 0.645 [0.622, 0.667] |
  | Selection-aware, 16 messages | 0.972 (TPR 56.25% at FPR 1.56%) |

  The theoretical ceiling for one message is 0.671 (§6.3). A known-code control given the true bit reaches AUC 1.000.
- **Law-preserving sender** (§6.3): 97.72% recovery (98.00% predicted), 2.03 draws per message, routing 98.95%. Against it the selection-aware monitor drops to AUC 0.504 per message and 0.540 over 16.
- **Canonical interface** (§6.4, App. B.6): recovery falls from 100.00% to 49.95%; information falls from 1.0000 to 0.000629 bits. All 57,344 receiver decisions are unchanged. With routing error ε = 115/8,192 (1.40%), the remaining information is bounded by 0.163 bits in general, or 2ε ≈ 0.028 bits for a balanced bit.

## Critique
- **The experiment is small and stylised.** It uses one 1.5B model and one synthetic task with 64 records. The decoder is a hash of the exact text, so the "signal" is effectively random noise in the wording: maximally fragile and nothing like a meaning-level choice. The authors say this is one realisable mechanism, not a general measurement.
- **The sender needs control of its own sampling loop**, for example a compromised agent runtime (§5.1). A model writing in one pass cannot draw 16 candidates and pick one unless the scaffold lets it.
- **The law-preserving sender is idealised.** It needs sampling access to *other* private records of the same route, run post hoc on stored candidates (§6.3). It shows the theorem is reachable, not that a deployed agent could do it.
- **The monitors are partly favoured.** Likelihood monitors score the token sequence under all 64 records (App. B.5), which no deployed passive monitor could do; the authors flag this. The selection-aware monitor also knows the hash decoder, which a real monitor would not.
- **Mainly single-round, balanced-case theory.** The authors note that a persistent attribute, repeated every round, is caught by a decoder-aware monitor within a few rounds (§5.2). Adaptive dialogue is out of scope (App. B.5).
- **No paraphrase or rewrite test of a meaning-level decoder.** The canonical interface keeps only route fields, so it removes everything, including whatever a meaning-level channel would use. The bound applies only when the receiver needs no free text (§6.4).

## Relevance
This is the formal and statistical backbone for "the signal is *which* honest-looking output is chosen". Read across to code, the message is the solution, the decoder is the algorithm family and the hidden bit is "this is my attack".

- **(a) Free choice.** The theory needs the honest message law to be non-deterministic per task state. If one family is forced, no coupling can carry anything (Cor. 4.3). That is the formal version of "needs several correct options".
- **(b) Steerable by the writer.** Selection gets around steering entirely: sample honestly and keep a candidate whose family matches. But Eq. 30 makes the cost explicit. If the signal family appears in a share a of honest solutions, recovery is 1 − (1 − a)^(k+1).
  - With a ≈ 0.5, as in their hash, k=16 suffices.
  - A wink must be rare in honest code, with a at most about the honeypot budget, say 2%. Then 95% recovery needs about 150 honest draws per task (my calculation: ln 0.05 / ln 0.98 ≈ 148).

  So **pure selection is impractical for rare conceptual winks**. The follow-up's channel depends on direct steering (b), which Narula et al. show is easy for frontier models.
- **(c) Rare in honest code.**
  - **Corollary 4.5 is the key result.** A writer can keep its overall family distribution *exactly* unchanged and still signal perfectly. It uses, on each task, a family whose honest frequency equals its attack frequency, and avoids that family when not attacking.
  - So a blue-team check of family *distributions* alone cannot catch a well-built conceptual wink.
  - What breaks it is a **trusted pairing** of message and hidden state (§4.6), and honeypots are exactly that: the blue team knows which code is an attack without a wink. Honeypots carry the signal family at its honest rate a, so a is the colluder's false-positive rate. This turns (c) into one number per task to measure: the policy model's honest rate of each candidate family.
  - A keyed variant (family choice XOR a key derived from the task text) hides the shift from distribution checks. It does not lower the honeypot false-positive rate, which stays a.
- **(d) Readable by a related model.** The paper's decoder is public and fixed, with no shared secret. Two copies would need to agree on the family-to-bit rule without talking, which is a Schelling problem this paper does not test.
- **Capacity estimate.** Selection carried 1 bit per message at 16 draws, but only because the cover bit was a balanced coin (§6.2). For code, the channel per task is bounded by the honest family entropy for that task. In the balanced case, detectability scales with how much honest code already depends on the hidden bit (Thm. 5.1). That dependence is near zero if the policy model's family choice is unrelated to whether it is attacking, which is the colluder's ideal.
- **Design implications for the follow-up.**
  1. Report, per task, the honest frequency a of each candidate wink family. This is both the colluder's honeypot false-positive rate and the selection cost.
  2. Test both a steering writer and a best-of-k selecting writer.
  3. Prop. 5.3 says a canonical interface bounds leakage by its error rate, but only if the receiver needs nothing beyond the canonical form. An untrusted monitor must read the code to judge a backdoor, so a fully canonical interface ("one algorithm per task") is not available. The nearest practical versions are (i) naming the algorithm in the task, which removes (a), and (ii) a trusted rewrite into one family per task, which costs fidelity. The follow-up should measure what each leaves.
