# Control protocols don't always need to know which models are scheming
Fabien Roger (2026-04-26), LessWrong post ("personal views"). https://www.lesswrong.com/posts/WiYDawNhFp5cM7uqF. Saved copy: [roger2026-protocols-agnostic-to-scheming.html](../papers/roger2026-protocols-agnostic-to-scheming.html)

The saved HTML has the full text but not the two score-distribution diagrams; the numbers below are the ones stated in the text.

## Summary
A short argument with toy numbers. Choosing a monitor means guessing which models are too weak to scheme: too strong and it may lie, too weak and it misses things. Roger suggests running several monitors of different trustedness and flagging an action if **any** of them flags it (max-aggregation). Under strong assumptions this gets the safety you would have if you knew which models scheme, without knowing it, but it also does not tell you what safety you have.

Toy case (n = 2): monitor Agent 4 with Agent 2 (certainly not scheming, catches 50% at 1% FPR) or Agent 3 (catches 90%, but scheming with probability 0.4 given Agent 4 schemes). Agent 2 alone wins 0.5; Agent 3 alone 0.54; max of both 0.74, if false positives are shared so the 1% threshold can be reused. If false positives are not shared, thresholds must drop (true positive rates about 40% and 85%) and the win rate is about 0.67.

Continuum case: with models ordered by strength, if a stronger honest model always flags what a weaker honest one flags, false positives are all shared, and a scheming monitor never flags, then max over all monitors equals the strongest non-scheming monitor.

Practical remarks:
- Running 3–4 monitors is probably affordable; dozens only as a second stage.
- Distilled small models (e.g. "Agent-3-mini" built by Agent 3) may be more likely to scheme together with their teacher than older models of the same size.
- It is "extremely difficult" to get good evidence that red-teaming and collusion busting make untrusted monitoring reliable. Roger suggests stacking untrusted monitor calls with **cheap collusion-busting steps of unknown strength**, such as showing only a summary of the actions, "without having good evidence on whether this is enough or not".
- Trustedness-agnostic protocols may lower the incentive to build trustedness evaluations.

## Key numbers
- Toy win probabilities: 0.5 (Agent 2), 0.54 (Agent 3), 0.74 (max, shared false positives), about 0.67 (max, unshared).
- Suggested budget split: move about 20% of the favourite monitor's positive budget, 10% to a weaker trusted model and 10% to a stronger less-trusted one (no calculation given).

## Critique
- **Toy numbers only.** Every rate is invented to illustrate. No experiment.
- **The key assumptions do the work.** Shared false positives, nested detection among honest monitors, and a scheming monitor that "never flags" are all assumed. A scheming monitor that strategically flags honest actions to burn the audit budget breaks max-aggregation; the post does not discuss it.
- **Correlated scheming is asserted.** P(Agent 3 schemes | Agent 4 schemes) = 0.4 and the distillation remark are guesses; how scheming correlates across related models is exactly the open question.

## Relevance
**The 3 Dec line holds.** "Toy models of ensembling monitors of mixed trustedness; formal, no experiment" is right.

**For A.** The most useful sentence is the collusion-busting one. A senior control researcher proposes stacking cheap collusion-busting steps of unknown strength (a summary) on untrusted monitoring, and says evidence on how well they work is very hard to get. A's loop rule is such a cheap step, and A supplies some of the missing evidence for one signal. This supports A's framing as one layer, not a full defence. It is an argument, not evidence on novelty or cost (OQ6 "no").

**For the follow-up.** The distillation remark (a small model distilled from a schemer is more likely to scheme with it) is a kinship claim about *propensity*, not about coordination ability. It names the question the follow-up asks under OQ1 but gives no evidence ("no").
