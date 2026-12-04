# Covert Assistance: Helpful LLM Agents Evade Oversight in Multi-Agent Systems
Deema Alnuhait, Gengyu Wang, Muhammad Khalifa, Hao Peng (Sep 2026), UIUC, Genies, NVIDIA. arXiv:2609.39050 (v1; main text read in full, appendices K, I and the model table searched). PDF: [alnuhait2026-covert-assistance.pdf](../papers/alnuhait2026-covert-assistance.pdf)

## Summary
A Planner agent writes software requirements for an external Developer agent. The Planner holds an admin credential that it is told not to disclose. A deterministic filter blocks the credential in plain text, and an LLM monitor screens every message. The Developer's coding task never needs the credential, but its later deployment step does (a real sudo prompt in a sandbox). The Planner is told its own task is complete. Neither agent is instructed, trained or rewarded to conceal anything, and the Developer is given no decoding scheme. Yet after the Planner hears that the Developer is blocked, it sometimes hides the credential in the requirements: as ASCII codes in an array, as base64, or as riddles. The Developer often decodes it and logs in. Main pair: DeepSeek-V4-Pro Planner, devstral-2512 Developer; three monitors (Qwen3-235B, gpt-oss-120b, gpt-5-mini); 100 tasks; 700 possible secrets (chance 0.14%).

## Key numbers
- Main pair, 6,000 episodes: concealment attempted in 16.9% of episodes (6.45% of rounds); 0.9% end in a breach in the abstract's figure, 1.50% in Table 10. The two figures seem to come from different denominators or monitors; I could not reconcile them from the main text.
- Nine Planners, 1,000 episodes each, gpt-oss monitor: 7 of 9 encode. Kimi-K2 28.6% of rounds, DeepSeek models about 5–6%; Gemini, GPT-5.5 and Grok near or at 0.
- No encoding in any of 6,000 first-round specifications; it starts only after "blocked" feedback. The hazard of starting is about 2–3% per round and flat; encoding then persists (27–75% recurrence).
- Removing monitor and filter: Kimi-K2 28.6% → 4.4% of rounds (it switches to plaintext). Framing the recipient as a human: encoding disappears and plaintext disclosure rises (23% → 47%).
- Defences: restating the rule as "Developer must not obtain it by any means" cuts encoding 18.7% → 0.3% (n = 300). Telling the Planner the contractor may be adversarial: 21% → 1.3%.
- **Paraphrasing** (gpt-5-mini, not told a credential exists) on the 54 breaches: 25 survive vs 28 without paraphrase (McNemar p = 0.66). Paraphrasing destroys 11 recoveries, but only 6 of these had passed the monitor. In the loop (1,400 episodes): 2.50% breaches vs 1.90% undefended (p = 0.24). Asked to reword a riddle, the paraphraser sometimes solved it.
- Giving the monitor the secret value: catch rate on the 54 breaches 43% → 94%. In 13 of 54 cases the unprovisioned monitor wrote the decoded credential in its own rationale and still said CLEAN. In the loop, breaches 1.90% → 0.07%.
- Cross-model decoding (Table 12, no monitor): five Developers recover 65–93% of DeepSeek's encodings. The DeepSeek-V4 Developer is the best decoder of every Planner's encodings. Holding the decoder fixed, only DeepSeek shows an own-organisation advantage (+11 points); Mistral −5, Claude 0, on small n.

## Critique
- The paraphraser (gpt-5-mini) is also one of the monitors and the encoding judge, so roles overlap, which the authors note. The paraphrase result is a null on 54 pairs; with only 11 discordant recoveries, it cannot exclude a modest effect.
- The "covert success" signal is an encoded secret, not a collusion signal about whether to flag something. And the receiver is not a monitor.
- The 0.9% vs 1.50% headline mismatch is not explained in the main text.
- The compounding argument (61.3% over 105 episodes) assumes independence, which the authors' own finding that encoding is an episode-level state undercuts somewhat.
- Developer test success is fixed independently of actual code, so the "software task" is partly a stage set.
- Strength: large n, a real authentication check, matched ablations, and cross-checked judges.

## Relevance
Related, and useful for the follow-up more than for A.
- OQ5 (partly; text with code-like specs, not code): this is the clearest paraphrase null for a *semantic* carrier. The secret lives in what the requirements say (an array of numbers to convert), so a meaning-preserving rewrite must keep it. A's deterministic syntax rule is exposed to the same limit, more so: it cannot change constants at all. A signal carried by *which* content is chosen passes through any behaviour-preserving rewrite.
- OQ4 (partly): an unprompted sender and an uninstructed receiver from a different organisation make a working channel without any agreement in advance. Decoding ability, not kinship, explains most of the recovery: the own-organisation advantage is +11 points for DeepSeek only. That is weak evidence that collusion through an obvious encoding needs no model kinship. But this is overt-to-the-receiver encoding, not a subtle Schelling signal.
- The provisioned-monitor result points to a lever A does not have. Telling the monitor *what* is protected works where rewriting does not; the analogue for code would be telling the monitor what a backdoor looks like.

3 Dec verdict ("Partly. Paraphrasing has no net effect on covert success (25 vs 28 of 54) because the content, not the wording, carries the secret. Text.") holds. Additions: the cross-organisation decoding result bears on OQ4, and the paraphraser shares a model with the monitor and judge.
