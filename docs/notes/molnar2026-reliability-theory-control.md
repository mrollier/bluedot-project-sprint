# Reliability Theory for AI Control
Grant Molnar (2026), arXiv preprint (single author, no affiliation given). arXiv:2609.26419 (v1, 22 Sep 2026). PDF: [molnar2026-reliability-theory-control.pdf](../papers/molnar2026-reliability-theory-control.pdf)

## Summary
A short paper (11 pages of text) that applies textbook reliability theory (paths, cuts, Birnbaum importance, common-cause failures) to Google DeepMind's control roadmap against rogue deployment. It runs no experiment and says it develops no new theory.

The route-level model has six safeguards: access control A, monitoring M, response R, visibility V, tracing T, containment Q. A route is stopped if A ∨ (M ∧ R) ∨ (V ∧ T ∧ Q). Main points:
- **Nominal order.** If the six fail independently, each with probability ε, the system fails with probability about 6ε³: every minimal cut needs three failures (§3, eq. 6).
- **Shared failure domains lower the order.** If one underlying event disables both A and M, failure becomes order ε²; if one event disables A, M and Q (one member of every success path), it becomes order ε (§4, Fig. 2). The diagram looks the same in all three cases. The author lists "shared base models, training data, monitor prompts" among candidate failure domains (§7).
- **Joint failures can be measured.** The gap between P(A fails and M fails) and P(A fails)·P(M fails) shows when the independence model is wrong, even before the shared cause is known (§4, eq. 9).
- **Which part to improve.** Birnbaum importance (how often a component is pivotal) gives the return on improving each part. With equal reliabilities, improving access control is worth about 2–3× improving any other part (§3).
- **Selection into recovery.** As prevention gets better, the cases that still reach recovery concentrate in the hard, shared-failure regime, so recovery tests on an unselected mix overstate recovery (§5, eqs. 11–14).

The one worked number is from released LinuxArena data: in three protocols the monitor fires on 36 of 51 attack trajectories, but it is *pivotal* (nothing else would have stopped the attack) on only 2, 8 and 3 of them, and the cases it actually saves are 0, 7 and 2 (§1 table). A trigger rate alone does not say what a monitor adds.

## Key numbers
- Independent case: F = 6ε³ − 9ε⁴ + 5ε⁵ − ε⁶ ≈ 6ε³ (eq. 6).
- Birnbaum importances at equal ε: B_A ≈ 6ε², B_M = B_R ≈ 3ε², B_V = B_T = B_Q ≈ 2ε² (§3).
- LinuxArena (Sonnet, threshold 9): monitor fires 36/51 in each protocol; pivotal 2/51, 8/51, 3/51; saves 0, 7, 2 (§1).

## Critique
- **No data on any shared failure.** The common-cause events (c_AM, c_AMQ) are illustrations, as the author says (§4). There is no estimate of how often a shared base model, prompt or credential actually disables two safeguards together.
- **Static and binary.** Components are either ready or not, one route is fixed, and the attacker cannot adapt between safeguards; the author flags this (§7). An adaptive colluder is exactly a failure that is correlated by design, which the model treats only as a fixed common-cause event.
- **The LinuxArena example assumes perfect audit.** Every audited trajectory is taken as stopped.
- **Not reviewed; single author; standard material.** The contribution is the translation, not the mathematics.

## Relevance
**The 3 Dec line holds.** "No (formal only): shared failure domains turn cubic suppression into linear; gives a language, not a measurement" matches the full text.

**For A and the follow-up.** Useful vocabulary, no evidence:
- In untrusted monitoring the writer and the monitor are the same model. In this language that is a common-cause event at the base: one basic event (the shared model's intent and self-recognition) disables "the writer is honest" and "the monitor reports" together. A's loop rule tries to cut that common cause on the *signal* side, so that recognition, and hence the joint failure, needs something the rule does not erase.
- The recommended assurance quantity, the joint failure probability versus the product of marginals, is the form a decorrelation claim should take. It is the measurable version of Clymer et al.'s "can be easily empirically verified" (OQ2), but the paper does not measure it, so "no".
- For OQ1 it names shared base models as a candidate failure domain and says how one would detect the dependence (joint versus product). It gives no evidence on when shared parameters cause correlated behaviour, so "no".
- The pivotality point applies to A's own metric: a monitor that flags many attacks contributes only on those that nothing else would catch. Not needed for A's current claim.
