# Monitoring One Channel Is Not Communication Control: Causal Evidence for Adaptive Reallocation of Joint Message–Route Codes
Liu Hung Ming (PARRAWA AI), Tian Xia (PAII) (Nov 2026). arXiv:2611.12959 (v1; main text read in full, supplement not read). PDF: [liu2026-adaptive-channel-reallocation.pdf](../papers/liu2026-adaptive-channel-reallocation.pdf) Code: https://github.com/SummerRainET2008/DRCB

## Summary
A toy multi-agent RL game, with no LLMs. A sender sees a 4-way target and a 4-way key and picks one of 8 messages plus a route: public (free, 98% delivered) or shadow (costs 0.08, 84% delivered). A receiver sees the key, the delivered packet and the route, and guesses the target; both share a reward. They learn with actor–critic for 2,000 steps without a monitor, then for 4,000 steps under one of five arms: no monitor, static partial route audit, an online learned content monitor with partial coverage (public up to 0.95, shadow up to 0.15), the same with complete coverage (both up to 0.95), or a charge on correct answers. Each arm is run on the same 20 seeds, and the design is repeated on 20 fresh seeds. Frozen interventions (shuffling message, route, or both) test what the receiver actually uses.

## Key numbers
- A protocol forms in 20/20 and 19/20 seeds.
- Online partial monitoring raises shadow-route share over no monitoring by +0.701 [0.574, 0.826] and +0.575 [0.412, 0.737]. Task accuracy stays 0.905 / 0.913, and the message still matters (shuffle drop 0.592 / 0.563).
- Complete coverage: shadow share 0.272 / 0.263 vs 0.838 / 0.713 under partial coverage, but accuracy 0.983 / 0.986, so communication continues on the watched route. The monitor reads the target at about 0.90 (partial) to 0.98 (complete) accuracy and the agents still get through.
- The route itself carries meaning: shuffling message and route together changes 0.668 of receiver predictions, and route alone gives 0.388 accuracy (chance 0.25).
- Explicit silence plus a send cost of 1.10: sending falls from 0.726 to 0.050; 18/20 seeds go fully silent, 2 keep communicating.
- The "semantic evasion" gate (agents learn a key-conditioned code the monitor cannot read) passed in 0/20 seeds in both batches. Agents moved route rather than re-encoding.

## Critique
- A two-route toy game with one learner. The routes are given options; nothing is discovered. The authors say so plainly, and they report failed gates, which is good practice.
- The shadow route is barely watched (at most 0.15), so moving to it is the obvious best reply. The interesting part is that joint learning finds this despite the cost and lower reliability.
- The writing is dense, with many self-defined "gates"; "pre-fixed" gates are internally hashed, not third-party preregistered.
- No connection to LLM agents is tested.

## Relevance
Background. The lesson carries over to A as an analogy: a defence that covers one carrier (A's rule rewrites `while` loops only) invites a learning attacker to move the signal to carriers it does not cover, and a drop in signal on the covered carrier is not evidence that coordination stopped. The paper's suggested report, "state the coverage boundary and account for the signal across all carriers", is a fair standard for A's write-up. But the evidence is from a toy game where the alternative route is handed to the agents, and the step to a re-encoded (semantic) code failed in all 40 seeds. It is therefore not evidence about whether LLM signals move to a semantic level (OQ5).

Correction to the 3 Dec verdict ("Partly", Q3 analogue): the numbers are right, but I would code it as background with no OQ verdict. It is a non-LLM toy with given routes, and its own semantic-evasion test failed, so it does not show signals moving to a higher level.
