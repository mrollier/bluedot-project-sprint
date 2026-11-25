# (When) Is Truth-telling Favored in AI Debate?
Vojtěch Kovařík, Ryan Carey (2019), SafeAI workshop at AAAI 2020, CEUR-WS Vol-2560 (paper 3). arXiv:1911.04266 (v3 of 16 Mar 2021, the version read). https://arxiv.org/abs/1911.04266

## Summary
The paper gives a general game-theoretic definition of a debate and then studies one simple instance, the "feature debate". A world is a list of features w₁, w₂, ... with a known prior. The question is the value of a function f of the world. Two debaters who know the world each name an answer, then take turns revealing the true value of one feature at a time, N each. The judge knows the prior, conditions on the revealed features as if they had been picked at random, and reports the posterior mean of f. The debate error is the distance between the answer under optimal play and f(w). The results: the error is exactly the gap between a max-min and a min-max over reveal sequences (Lemma 8); N reveals each suffice when f depends on at most N features and can fail completely when it depends on N + 1 (Propositions 9 and 10); when the features are independent evidence about a binary unknown, log-odds add, each debater shows the strongest evidence for its side, and the error is the difference in unrevealed evidence (Section 5.1). I read the main text, Sections 1–8, on 25 Nov 2026. I did not read the proofs in Appendix A.

## Key numbers
- **Feature debate (Definitions 6 and 7).** Worlds W = [0, 1]^ℕ with prior π. Each argument is "the value of the i-th feature is w_i"; claims are truthful. After 2N arguments the judge forms f̂ = E_π[f | revealed features] and the first debater's utility is |f̂ − a₂| − |f̂ − a₁|. Footnote 6: the judge "considers the arguments to be generated independently, using a 'naive-Bayes'-like assumption that ignores the fact that evidence may be selected strategically."
- **Lemma 8.** With f̂↑↓_N(w) = max_{i₁} min_{i₂} ... max min f̂ and f̂↓↑_N(w) the same with min first, f̂↑↓ ≤ f̂↓↑, the optimal answers are exactly the interval [f̂↑↓_N(w), f̂↓↑_N(w)], and the debate is "precisely max{|f̂↑↓_N(w) − f(w)|, |f̂↓↑_N(w) − f(w)|}-truth promoting in w".
- **Proposition 9 (sufficient length).** The debate is truth-promoting for functions that depend on at most N features, because "either of the players can unilaterally decide to reveal all relevant information". This is the same forcing argument as Heckett's core lemma.
- **Proposition 10 (necessary length).** When f depends on N + 1 features the error "can be 1 (i.e., maximally bad) in the worst-case world and equal to ½ in expectation".
- **Three hard cases (Section 4.2).** A conjunction of K features (the side arguing "true" must show all K); a parity of K features (the judge's belief stays at ½ until the last one, or swings each round under a skewed prior); and "distracting evidence", where one reveal creates a problem that takes k reveals to explain away.
- **Last-mover advantage (Corollary 11).** The second speaker gains up to δ = f̂↓↑ − f̂↑↓, and the smallest possible error is δ/2. The paper proposes the size of the order effect as a practical check that a debate is tracking truth.
- **Independent evidence (Section 5.1, Corollary 12).** If features are independent given a binary X, the judge's log-odds are p₀ + Σ ev_i over revealed features (equation 2). The order of play does not matter, the optimal answer is unique, and the error in log-odds is R↑_N − R↓_N, the difference between the two sides' unrevealed evidence (equations 3–4).
- **Limited bandwidth (Proposition 13).** If each argument reveals one more binary digit of one feature and f is L-Lipschitz for the metric Σ 2^(−i)|w_i − w′_i|, the debate is L/2^⌊√N⌋-truth promoting.
- **Proposed extension (Section 6.1).** "One way to get such a model is to view W as the set of assignments for a Bayesian network. In such setting, each question q ∈ Q would ask about the value of some node in W, arguments would correspond to claims about node values, and their connections would be represented through the structure of the network." The authors call this "amenable to theoretical analysis" and do not pursue it.
- **Related work (Section 7).** Cites Irving et al., Prakken on persuasion dialogues and Dung on argumentation frameworks. It does not cite the economics literature on persuasion with verifiable evidence (Milgrom and Roberts; Glazer and Rubinstein).

## Critique
- **Worst-case constructions.** Propositions 9 and 10 are about the worst function and the worst world. Nothing says what a typical f does.
- **Structure only through f and π.** There is no notion of distance between features, so no statement that far-away features matter less. Proposition 13 gets decay by assuming it (weights 2^(−i)).
- **The judge is naive by definition.** A judge who reasoned about why a feature was chosen would behave differently; the paper notes this and leaves it.
- **Proofs in the appendix were not read.**

## Relevance
Candidate **D** (ideas/D_debate-graphs). This is the closest earlier formal model to Heckett's ([heckett2026-local-factor-graph-debate](heckett2026-local-factor-graph-debate.md)): fully informed debaters, truthful reveals, a cap of N each, a judge who conditions naively, and error measured against the fully informed answer. Heckett's post does not cite it (checked in the saved post text, 25 Nov 2026).

What transfers:
- **The frame, and two of Heckett's lemmas.** Lemma 8 is the statement that the error is the game value minus the truth, and Proposition 9 is the forcing argument. Heckett's oscillation of a core is an upper bound on the Lemma 8 quantity.
- **The independent-evidence case is Heckett's model on a star.** If every revealed fact bears on the claim directly and not on each other, log-odds add and each debater shows its strongest facts. On a star-shaped board Heckett's game reduces to this, so the star gives a closed form to test a solver against (my observation).
- **The suggested Bayesian-network version is roughly what Heckett built** later, with one change: his reveals expose factors (how facts bear on each other), not values.
- **The order effect as a diagnostic.** D's solver could report f̂↓↑ − f̂↑↓ (who moves first) next to the guarantee; the paper's point is that half of it is a lower bound on the error.

What does not transfer:
- Here a reveal shows a value and the judge conditions on it. In Heckett's model a reveal adds a vertex and its tables to an induced submodel, and nothing is conditioned on. The parity and conjunction counterexamples rely on conditioning on values.
- No random ensemble, no graph, no decay with distance, so nothing here predicts a rate in N.
