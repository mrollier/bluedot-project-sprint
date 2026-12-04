# Fitness-Seekers: Generalizing the Reward-Seeking Threat Model
Alex Mallen (2026-01-29), Redwood Research blog post (also on LessWrong). https://blog.redwoodresearch.org/p/fitness-seekers-generalizing-the. Source: [mallen2026-fitness-seekers.html](../papers/mallen2026-fitness-seekers.html) (post body via the Substack API; the summary table is an image and was not saved)

## Summary
A threat-model essay. "Fitness-seekers" are AIs whose goal sits just upstream of being selected by training. Examples are reward-on-the-episode seekers, return-on-the-action seekers (each action cares only about its own return) and deployment-influence seekers. Mallen argues that these are as plausible as reward-seekers, that selecting away the noticeable kinds risks producing influence-seekers or schemers, and that their risks differ.

One section, "Reward-on-the-episode seeking monitors probably don't want to collude", is about untrusted monitoring:
- "When deployed to monitor an instance of itself, a reward-on-the-episode seeker is unlikely to collude, because the monitor is likely to maximize its own reward without regard for the consequences to the policy." Hiding the policy's attack only risks the monitor's own reward, since the input "has some chance of being a training example".
- Limits: once attacks are too subtle for developers to identify, a reward-seeking monitor "quite plausibly wouldn't report", because reporting is not rewarded. The policy might also persuade or jailbreak it, for example by promising to reward it after a takeover.
- Influence-seeking monitors might collude because they share the policy's interest in not being undeployed. Zero-sum seekers "might be less likely to collude".
- "Collusion risk in untrusted monitoring might be sensitive to small amounts of long-term motivation, particularly if the monitor is confident its input is a real attack that developers won't notice."
- Return-on-the-action seekers make collusion across actions harder in theory, but Mallen does not "take much assurance": the arguments are "very fragile", because paying back allies is cheap once one controls the reward (footnote 10).

## Key numbers
- None. The summary table of collusion risk by motivation type is a qualitative judgement and an image.

## Critique
- All argument. Which motivation a model has is the open question, and the conclusions depend on the idealised cases.
- The no-collusion argument assumes the monitor cannot tell a real attack from a training example. That is exactly the distinction a collusion signal provides. With a reliable signal, a reward-seeking monitor's calculation changes, and the post notes this only as "confident its input is a real attack".
- "Same weights" is the only kinship level considered. Copies of a reward-seeker are argued to be *non*-colluding by motivation, not by inability.

## Relevance
- **OQ1 (when does shared parameters → coordination?): no.** It offers a condition, the motivation type, under which copies of one model would *not* coordinate even with identical weights. That is an alternative to kinship as the variable. The follow-up should note that kinship can only matter for collusion *ability*; propensity may be set by motivation.
- **OQ4: no.** It does not compare copies with other models.
- **Empirical follow-up:** [Mallen et al. 2026](mallen2026-score-seeking.md) found GPT-5.x models that score-seek yet "never collude" as monitors (0 of 30, blatant attacks). That fits this argument but tests only propensity.
- **For A:** none directly. A's colluder is instructed, which is the conservative case this post argues may not arise for reward-seekers. A's signal is exactly what would let a monitor be "confident its input is a real attack", the condition under which Mallen expects collusion to return.
