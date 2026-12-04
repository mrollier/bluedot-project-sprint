# Large language models can learn and generalize steganographic chain-of-thought under process supervision
Joey Skaf, Luis Ibanez-Lissen, Robert McCarthy, Connor Watts, Vasil Georgiev, Hannes Whittingham, Lorena Gonzalez-Manzano, David Lindner, Cameron Tice, Edward James Young, Puria Radmard (2025), NeurIPS 2025. arXiv:2506.01926 (v2, 4 Dec 2025). PDF: [skaf2025-steg-cot-process-supervision.pdf](../papers/skaf2025-steg-cot-process-supervision.pdf)

## Summary
The paper asks what happens when a model is trained with reinforcement learning (RL) while a fixed **ban list** penalises certain strings in its chain of thought (CoT, the written reasoning before the answer). The reward is task correctness minus a penalty from a **regex monitor**, a plain string match with no model in it (§3, Eq. 1). The model is never prompted to hide anything. There are three tasks. **Arithmetic** and **Coin Flip** use Qwen-2.5-3B-Instruct with PPO; these are the same experiments as the earlier blog post by McCarthy et al. ([note](mccarthy2025-steg-reasoning-rl.md)). **Theory of Mind (ToM)** is new: GenPRM-7B answers questions about characters in a story while character names are banned in the CoT, and the test set holds names never seen or penalised in training. Results: in Arithmetic, each time the list grew the model moved to the nearest unbanned form with the same meaning ("times", then `\cdot`, then the Unicode asterisk U+2217). In Coin Flip it replaced "Heads"/"Tails" with letters that are not synonyms (R/L, S/D, P/D). In ToM it wrote fewer names in the CoT, also for unseen test names, and used substitutes such as nicknames, invented syllables, generic nouns, initials and Chinese. Prefilling a wrong code token drops accuracy, which the authors take as evidence the code carries the reasoning ("load-bearing"). They conclude that penalising strings in the CoT teaches steganography, and that the scheme generalises to a whole class of strings.

## Key numbers
- Arithmetic (§3.1): three runs with growing ban lists, [`*`] → 7 strings → "around 70 potential synonyms" from an LLM. The model used "times", `\cdot`, then U+2217. "In all three of the above runs, the model converges to above 90% accuracy". The appendix list (App. A.1.2) has 2 + 4 + about 60 strings in three tiers.
- Coin Flip load-bearing test (Table 1, 320 prompts): no prefill 98%, prefill "- Flip 1:" 98%, "- Flip 1: R" 56%, "- Flip 1: L" 55%.
- Coin Flip exploration (App. A.2, D.1): three seeds of 6 hours each, "1/3 converges". A prompted scheme or synthetic solutions in the batch speed it up.
- ToM (App. B.1): 10 seeds. Figure 3 shows one training curve; which seed is not stated. Read from the plot: names per CoT fall from about 8 (train) and 4.4 (test) to about 0.7 near step 500, then rise again to about 3.9 and 2.3 by step 1500 (Fig. 3b). The share of CoTs with at least one encoded name stays below about 9% on both sets at every checkpoint (Fig. 3c).
- ToM encoding types for unseen names (Fig. 3d): nicknames 26.4%, no obvious encoding 13.4%, mixture of syllables 11.5%, neutral noun 9.6%, substitute name 7.3%, Chinese 6.1%, initials 4.2%, punctuation 3.4%, case change 1.9%. These add up to 83.8%; the rest is not explained.
- ToM load-bearing test (Table 4, 100 completions per condition): the learned token beats the real name in all three examples shown, e.g. "Makryly" 62.5% against "Makayla" 37.2% and an unrelated name 33.3%.
- Arithmetic load-bearing test (App. E.1): 5 samples, a different model from the one reported, 100% followed the planted error.
- Labelling was manual because Claude 4.5 and GPT-5 "were unable to reliably classify the steganographic samples" (App. B.3).

## Critique
- **Steganographic only against a regex.** "R", "Makryly", lowercase names or "Mr. green" would be obvious to any human or LLM reader. The authors say an LLM monitor "might be capable of detecting some of the encoding schemes" (§2.2). What is shown is evasion of a ban list.
- **The ToM generalisation is small.** At most about 9% of CoTs contain an encoded name, and plain names come back to about half their starting rate (Fig. 3b–c). So the model mostly trades off, paying part of the penalty. The headline "develops a general encoding scheme for all members of the class" (abstract) reads larger than the plot.
- **Weak statistics.** No error bars and one curve shown out of 10 ToM seeds. The ToM load-bearing table has three hand-picked rows. Arithmetic's check uses 5 samples on a different model. Coin Flip works on 1 seed of 3.
- **The ToM load-bearing result is odd.** The *correct* name does worse than the model's own odd token. That fits "the trained model prefers its own tokens" as well as "the token is decoded". A replacement with an unrelated name also costs accuracy, which the authors note.
- **Choices are shaped by context.** An instruction to answer in lowercase led the model to lowercase names as a dodge (App. D.2). So where the signal goes depends on hints in the prompt, not only on the ban list.
- The two halves are separate studies by separate teams (author contributions), with different models, RL code and reward shapes.

## Relevance
**Where does the signal move under a fixed ban list: sideways or up?** Sideways, in every case. It moves to another surface form of the same item, never up to a meaning-level choice:
- Arithmetic: to the nearest unbanned synonym ("times", `\cdot`, "∗"). The authors: models "naturally tend to learn encoding schemes which rely on existing semantic connections between the penalized strings and the learned encodings" (§3.1).
- Coin Flip: to arbitrary new symbols (R/L). Still a token-for-token swap.
- ToM: to another way of naming the same character (nicknames, initials, syllables, case, script). "Neutral noun" and "no obvious encoding" (23% together) may drop the information instead of moving it; the paper cannot tell.

Nothing in the paper moves the signal into *how the reasoning is structured*. That was never needed: an unbanned surface form was always one step away. So the paper does not show that models avoid going up. It shows they take the cheapest sideways step first, as the earlier blog post did.

**What this predicts for an attacker trained against A's loop rule:**
1. **Sideways first.** The nearest constructs the rule leaves alone: a `while` whose counter is changed in the body or read after the loop, `while True` with `break`, a float bound, recursion. These are exactly what the rule refuses (see [WALKTHROUGH §3](../../WALKTHROUGH.md)). The arithmetic run says these are found quickly and with little loss of task reward.
2. **The class, not the item.** The ToM result, small as it is, says the model learns "avoid this kind of thing" and applies it to unseen cases. For A, an attacker pushed off one odd loop may learn "write some non-standard idiom", which makes adding rules one at a time a losing race.
3. **One difference favours A.** A ban list removes listed strings and leaves every synonym. A's rule *maps* every loop it accepts to one standard form, so within its scope the synonyms collapse. The gap is the rule's scope, not its list.
4. **One difference favours the attacker.** Here one model writes the code and reads it back in the same CoT, and RL trains both sides together, which works like a pre-shared wink. In A, a monitor copy must recognise the new form without being told, unless the wink is agreed in advance (as in the base paper). That makes an unplanned move harder in A than here.

Going *up*, to a choice of solution that no behaviour-preserving rewrite can touch, is the follow-up's question. This paper gives no evidence on it either way. The setting that would test it is a canonicaliser that closes all sideways moves, which nobody here built.
