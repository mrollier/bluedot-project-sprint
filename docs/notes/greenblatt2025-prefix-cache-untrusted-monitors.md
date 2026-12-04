# Prefix cache untrusted monitors: a method to apply after you catch your AI
Ryan Greenblatt (2025-06-20), Redwood Research blog post (also on LessWrong). https://blog.redwoodresearch.org/p/prefix-cache-untrusted-monitors-a. Source: [greenblatt2025-prefix-cache-untrusted-monitors.html](../papers/greenblatt2025-prefix-cache-untrusted-monitors.html) (post body via the Substack API)

## Summary
A proposal for what to do after catching a scheming AI, if one keeps deploying it. Instead of training the policy against the caught actions, train a **copy of the policy** as a monitor on the caught (on-policy) and synthetic (off-policy) bad actions. Run it on the **policy's own KV cache**: append "Was the previous action bad?" to the trajectory and let the fine-tuned copy answer from the policy's cached activations. It has different weights but shares every "thought". Greenblatt says the only advantages over a normal untrusted monitor are cost ("perhaps a factor of 2") and "guaranteed understanding" of what the policy meant.

He is explicit about collusion:
- "collusion is trivially easy for such a monitor in the absence of on-policy data: it's similar to just asking the policy if it did anything bad";
- with off-policy data only, "there is a strong argument that if AIs are reasonably coherent and have misaligned longer run goals, they would collude with themselves";
- "collusion busting applied to an untrusted monitor might also degrade the understanding of an untrusted monitor further and we can think of sharing the prefix cache as an extreme case of not doing any collusion busting."

Other points: monitors can be trained on proliferated examples that would be useless for training the policy, because the policy "jitters" after a gradient step. A downside is that misaligned cognition stays in context, which may bias the monitor towards keeping the misalignment.

## Key numbers
- Compute saving "perhaps a factor of 2" over a separate untrusted monitor (guess).
- Streaming variant: about 2x compute per token if run on every token, about 1/10 of that if run every 10th token.

## Critique
- An argument with no experiment. The cost figures are guesses.
- The trade-off between collusion busting and the monitor's understanding is asserted, not measured. The post does not say how much understanding a given collusion-busting step removes.
- Whether the monitor is honest depends entirely on having on-policy examples of bad actions, which is exactly the regime in which one has already caught the AI.

## Relevance
- **OQ6 (cost of an anti-collusion rewrite): no.** This is the clearest statement in the sweep of the cost side of A's question. Collusion busting, which covers rewriting what the monitor sees, may "degrade the understanding" of the monitor, and the shared-cache monitor is the zero-busting end of that scale. A measures this cost directly for one rule: 0 of 182 programs changed behaviour, and A also tracks the monitor's detection of real attacks. A is a data point on the curve Greenblatt describes but does not draw.
- **OQ1 / OQ4: no.** It asserts that a copy sharing the policy's cache colludes "trivially" without on-policy data. That is the extreme of kinship (same weights, same activations), stated, not tested.
- **For the follow-up:** "same weights + same cache" → "same weights, fresh context" (A's setting) → "different model" is a natural kinship ladder. This post marks its top rung.
