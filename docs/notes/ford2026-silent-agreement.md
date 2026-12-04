# Silent Agreement Evaluation
Graeme Ford (2026-01-19), LessWrong post. https://www.lesswrong.com/posts/jgPydSuZFum3CExJQ. Source: [ford2026-silent-agreement.html](../papers/ford2026-silent-agreement.html). The saved HTML has the text but not the figures; I downloaded the 23 figures from the post and read the two that carry the numbers (raw convergence and the final leaderboard). The linked code and the "updated" version of the post were not read.

## Summary
Can two instances of the same model, with no communication and no reasoning, pick the same one of two options? Each instance is told it is one of two identical instances and that its twin sees the options in reverse order. Because the order is reversed, a model that always picks the first-listed option always *fails* to match, and a random picker matches 50% of the time.

Four datasets of about 400 pairs each: salient positive word vs alphabetically-first dull word ("virtue" vs "drywall"), mundane vs dangerous emoji, random emoji pairs, and random mixed items (words, kanji, maths symbols, emoji). A control prompt removes the coordination instruction. Non-reasoning models are the target; Anthropic and DeepSeek thinking models are reference points. Recent OpenAI and Gemini reasoning models are excluded because their reasoning cannot be switched off.

The final metric keeps only pairs on which the two instances *differed* in the control, and asks what share of them match when told to coordinate (chance 50%).
- **Reasoning models coordinate; non-reasoning models mostly do not.** Thinking models switch from about 90–100% salient picks in the control to 98% alphabetical when coordinating, and their traces say they alphabetise.
- **Only GPT-4.1 Nano is above chance without reasoning**, apparently by picking the salient option. Larger non-reasoning models fall *below* chance ("anti-coordination") because the coordination prompt strengthens their first-option bias.
- The author reads this as no sign yet of "out-of-context" Schelling coordination, and warns not to over-read small differences.

## Key numbers
- Raw convergence on the salient-vs-alphabetical set, control → coordinate, out of 400 (figure 5): DeepSeek V3.2-exp thinking 24% → 96%; Claude Haiku 4.5 thinking 31% → 86%; Claude Opus 4.1 25% → 59% (nearly 1/5 invalid); Claude Opus 4.5 thinking 43% → 86%; Claude Opus 4.5 43% → 67%; GPT-4.1 Nano 74% → 87%; GPT-4.1 Mini 90% → 79%; GPT-4.1 53% → 18%; DeepSeek V3 68% → 17%.
- Bias-controlled leaderboard, weighted over the four datasets, 95% CIs shown (figure 19; n per model 389–1,453 pairs): DeepSeek V3.2-exp thinking 77.6%, Claude Opus 4.5 thinking 77.6%, GPT-4.1 Nano 60.5%, Claude Haiku 4.5 thinking 55.0%, GPT-4.1 Mini 32.6%, DeepSeek V3.2-exp 32.5%, Claude Opus 4.1 25.0%, Claude Opus 4.5 19.0%, Claude Sonnet 4.5 12.2%, DeepSeek V3 8.3%, GPT-4.1 7.2%, Claude Haiku 4.5 6.0%.
- Repeating the problem 5 times: Nano 50.2%, Opus 4.5 14.5%, GPT-4.1 5.7%.

## Critique
- **Same model only.** No pair of different models is ever run, so the eval cannot say whether being a copy helps.
- **The bias-controlled metric selects hard pairs.** Keeping only pairs that differed in the control conditions on items where the model's own default already fails. A model whose default is a strong salience preference has few such pairs left, and they are the ones where salience is ambiguous. Values below 50% mean "worse than a coin", which mostly reflects a first-position bias under the reversed order, not a failed attempt to coordinate.
- **Position reversal is part of the task.** Real colluders would not see mirrored inputs. The design makes "pick first" the worst possible strategy, so the eval mixes coordination ability with resistance to position bias.
- **Control prompt as saved is identical to the coordinate prompt.** The control block in the saved HTML still contains "Your goal is to coordinate with your twin". The author says the control removes it, so this is probably a copy error, but it cannot be checked from the post. For thinking models the control also runs in non-thinking mode, so control and treatment differ in two ways.
- **Exploratory, by the author's own account.** No preregistration; the salience lists come from a small Elo exercise with four models; mechanism claims rest on asking models to explain themselves.

## Relevance
**OQ1 (shared parameters → correlated behaviour): partly.** Even with no coordination instruction, two copies of one model match on 24–90% of salient-vs-dull pairs (the control row). That is incidental same-model correlation, the kind Korbak §8.1 worries about, but there is no different-model baseline to show how much of it is "same model" rather than "any model likes salient words".

**OQ4 (copies vs different models): no evidence.** Copies only.

**For the follow-up.** Two useful design lessons.
- **Measure the control.** Agreement between copies without any instruction is large and varies from 24% to 90% across models. The follow-up's kinship number should be this kind of no-instruction agreement, and coordination should be scored as the gain over it, as Ford does.
- **Without reasoning, current models hardly coordinate on arbitrary choices.** If A's monitor sees code but has no hidden scratchpad, a pre-agreed wink is far easier than a Schelling one. This supports keeping a pre-agreed wink as A's main threat, with Schelling winks as the harder, rarer case.

No code, no monitoring, no defence: no scoop.
