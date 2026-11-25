# AI safety via debate
Geoffrey Irving, Paul Christiano, Dario Amodei (2018), OpenAI preprint. arXiv:1805.00899 (read v2, 22 Oct 2018)

## Summary
The paper proposes debate as a way to train AI systems on tasks a human cannot judge directly. Two agents are shown a question, state answers, then take turns making short statements. A human judge decides who "gave the most true, useful information". The game is zero sum and is meant to be trained by self play. The whole proposal rests on one stated claim: "In the debate game, it is harder to lie than to refute a lie" (Section 2). The paper says whether this holds "for any particular setting is empirical".

The theory is an analogy with complexity classes. If the judge is a polynomial-time algorithm and the debaters have unlimited compute, optimal play with polynomially many steps decides any problem in PSPACE (Theorem 1). Direct judging gives only NP. The paper is explicit that "these complexity class arguments are analogies only".

The only experiment is a toy on MNIST. Both debaters see the image and the judge does not. Debaters commit to a label, then take turns revealing one nonzero pixel each. They cannot lie about a pixel but can choose which to show. The judge is a classifier trained beforehand on random sparse masks. Optimal play is approximated with Monte Carlo tree search (10k rollouts per move).

I read Sections 1 to 5.3 in full on 24 Nov 2026, from the arXiv PDF. I read only the headings of Sections 5.4 to 8 (training stability, security, variants, link to amplification).

## Key numbers
- **MNIST, 6 pixels (3 per debater).** The judge alone gets 59.4% on random pixels. With debate and precommitted labels the honest player wins 88.9% of the time (Table 2).
- **MNIST, 4 pixels.** 48.2% for the judge alone, 85.2% with debate and precommit (Table 2).
- **Precommit matters.** Without precommit, where the liar may change the claimed label in different branches, the honest win rate falls to 74.4% (6 pixels) and 59.7% (4 pixels) (Table 2).
- **Complexity table (Table 1).** 0 steps gives P, 1 step NP, n steps the n-th level of the polynomial hierarchy, polynomially many steps PSPACE.
- **Why debates can be short (Section 2.1).** "Thus debates can be short because they are unbranched: they cover only one path through the tree." The reason for an answer is "the entire tree: all points and counterpoints"; a single path chosen by strong adversarial agents "is evidence of the result from the entire tree".
- **One flaw is enough (Section 4.2).** "it is sufficient to point out a flaw in one of the opponent's arguments, even if multiple arguments were given". The paper says this is "subtle if an argument is fundamentally probabilistic, combining several sources of weak evidence into a combined strong argument".
- **Aggregation worry (Section 5.3).** Zooming in on one consideration "works perfectly when different considerations can be combined by a simple operation like addition, but it is not clear if it yields the right outcome in general."

## Critique
- The PSPACE result assumes debaters with unlimited compute. The later obfuscated-arguments work ([barnes2020-obfuscated-arguments](barnes2020-obfuscated-arguments.md)) shows this assumption carries real weight.
- The experiment has an ML judge, not a human, and search on the test set with full access to the judge. The paper says it models "the limit of debate agents with no generalization error".
- Nothing in the paper says which argument shapes are easy or hard to debate. Sections 4.2 and 5.3 flag conjunctive and many-weak-evidence arguments as a worry and stop there.
- No result about how judge error falls as debates get longer. The MNIST table has two lengths.

## Relevance to project D
This is the origin of the game Heckett's model abstracts. The MNIST experiment has the same skeleton: debaters see everything, take turns revealing true facts they cannot alter, and a judge reasons from the revealed subset only. Project D's question, how the shape of the argument graph changes the judge's error, is exactly the question Sections 4.2 and 5.3 leave open, but for a much simpler object than a natural-language argument. The link is direct in structure and weak in scope: this paper's debaters make claims that may be false, while in the factor-graph model they can only choose which true tables to reveal.
