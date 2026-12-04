# Reward-seekers will probably behave according to causal decision theory
Alex Mallen (2026-03-28), Redwood Research blog post (also on LessWrong). https://blog.redwoodresearch.org/p/reward-seekers-will-probably-behave. Source: [mallen2026-reward-seekers-cdt.html](../papers/mallen2026-reward-seekers-cdt.html) (post body via the Substack API; about 540 words)

## Summary
A short argument. Standard RL reinforces whatever action *causes* higher reward. In a twin prisoner's dilemma, sampling "defect" gives player 1 more reward whatever the fixed policy makes player 2 do, so defection is reinforced, and RL behaves like causal decision theory (CDT). Mallen grants that this does not force a trained policy to generalise as CDT. But *if* a model is a reward-on-the-episode seeker, it probably does: any evidential cooperation with other episodes would cost current reward and be trained away, and a reward-seeker has no reason to fake CDT, because it cares only about the current episode. The same holds for return-on-the-action seekers, and less clearly for influence-seekers. The selection pressure "may be very weak, particularly in the absence of multi-agent training." The stated stake: if reward-seekers are CDT, "they are less likely to collude with each other across episodes or when monitoring each other (though ... CDT reward-seekers can still collude for a variety of reasons)."

## Key numbers
- None. Footnote 1 has a worked example: with a policy that cooperates 90% of the time, sampling defect still gets higher expected reward, because player 2's action does not depend on player 1's sample.

## Critique
- Conditional on the motivation type (reward-seeking), which is not established.
- The author concedes the pressure towards CDT may be "very weak". Pretraining on human text could give models evidential or functional decision-theory leanings that weak RL pressure does not remove. A later Redwood post (5 Oct 2026, screened, not noted) finds frontier models *state* FDT/UDT preferences unless the asker seems to be an academic philosopher.
- It addresses acausal (evidential) cooperation only. A pre-agreed signal, as in the base paper, needs no decision theory: the monitor just follows instructions.

## Relevance
- **OQ1 (shared parameters → correlated behaviour / implicit coordination): no.** This is a mechanistic argument for why shared parameters might *not* lead to implicit cooperation. Copies trained by standard RL should treat each other causally, not as mirror images. It is untested.
- **For the follow-up:** it suggests a cheap check before a Schelling experiment. If models cooperate with copies in a twin prisoner's dilemma more than with other models, there is evidential cooperation to exploit. If not, any convergence on a wink between copies would come from shared priors (focal points), not from decision theory. That separates two mechanisms behind OQ4.
- **For A:** none. A's colluder is pre-agreed.
