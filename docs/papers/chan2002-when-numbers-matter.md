# When do Numbers Really Matter?
Hei Chan, Adnan Darwiche (2002), Journal of Artificial Intelligence Research 17, 265–287. arXiv:1106.1814. https://arxiv.org/abs/1106.1814

## Summary
The paper bounds how much a query Pr(y | e) in a Bayesian network can change when one parameter is changed. The parameter is one entry of a conditional probability table for a binary variable X given a parent configuration u, with the complementary entry moved so the two still sum to one (a "meta parameter" τ). The bounds use only the current value of the parameter and of the query. They do not depend on the network at all.

Three results: a bound on the derivative (Theorem 3.1), a bound for infinitesimal relative changes (Theorem 3.2), and a bound for changes of any size in log-odds (Theorem 3.3). The paper then uses them to explain earlier, conflicting observations that belief networks are sometimes robust and sometimes fragile to parameter error.

I read the abstract, the introduction, Section 3 (the three theorems with Examples 3.1 and 3.2 and the list of implications) and the start of Section 4, from the arXiv PDF converted to text, on 25 Nov 2026. I did not read Section 2 (the SamIam tool and the derivative of Pr(e)) beyond Theorem 2.1's statement, the rest of Section 4, or the proofs in the appendix.

## Key numbers
- **Derivative bound (Theorem 3.1).** |∂Pr(y | e)/∂τ| ≤ Pr(y | e)(1 − Pr(y | e)) / (Pr(x | u)(1 − Pr(x | u))). "The bound in Theorem 3.1 is tight", and "it is independent of any given belief network."
- **Where it bites.** "For extreme values of Pr(x | u), the bound approaches infinity, and thus a small absolute change in the meta parameter … can have a big impact on the query". "The bound approaches 0 for extreme values of the query".
- **Relative change (Theorem 3.2).** For an infinitesimal change and τ ≤ 0.5: |ΔPr(y | e) / Pr(y | e)| ≤ 2 |Δτ / τ|.
- **Log-odds (Theorem 3.3).** For any change: |ln O′(y | e) − ln O(y | e)| ≤ |ln O′(x | u) − ln O(x | u)|. "the relative change in the odds of y given e is bounded by the relative change in the odds of x given u". "the result makes no assumptions whatsoever about the structure of the given belief network."
- **Why absolute change misleads.** A change from 0.1 to 0.15 and one from 0.4 to 0.45 are both 0.05 in absolute terms, but 0.462 and 0.205 in log-odds.
- **Worked check (after Example 3.2).** A parameter change of 0.616 in log-odds bounds Pr′(fire | e) to between 0.016 and 0.053 from 0.029; exact inference gives 0.021.
- **Form of the exact dependence (Section 4.1, citing van der Gaag and Renooij 2001).** The query as a function of one parameter is f(x) = (a·x + b)/(c·x + d), with constants that depend on the network.

## Critique
- The bounds are worst-case over all networks. They say nothing about how sensitivity depends on where the parameter sits relative to the query, which is the question E1 asks. For that, see [leonelli2024-diameter-stochastic-matrix](leonelli2024-diameter-stochastic-matrix.md).
- One parameter at a time, and X must be binary. The authors' 2004 follow-up (arXiv:1207.4124, not read) treats several parameters.
- The bound of Theorem 3.3 can be loose: in the worked check the allowed range is 0.016 to 0.053 and the true move is from 0.029 to 0.021.
- A parameter here is a conditional probability inside the model. In E1 the perturbed number is a stated credence handed to a judge, which plays the role of soft evidence on a node. The log-odds bound carries over to a root node's prior (the paper's special case X = Y, a root) but the mapping for other nodes is my assumption, not the paper's.

## Relevance
Candidate **D**, extension E1 ([ideas/D_debate-graphs/extensions.md](../../ideas/D_debate-graphs/extensions.md)). Two things to take. First, the unit: measure both the perturbation and the response in log-odds. On that scale a Bayesian reasoner's response to a change in one binary parameter is never larger than the change, in any network, so a model judge whose top-claim log-odds move by *more* than the log-odds shift applied to one sub-claim is amplifying in a way no Bayesian network can. That is a model-free test of "non-stable point" behaviour, close in spirit to the stability condition of [li2026-sensitive-debate](li2026-sensitive-debate.md), though that paper's quantity is defined for Boolean aggregators and worst-case blocks. Second, the shape: for a Bayesian judge the top credence is a ratio of two linear functions of the perturbed number, so a handful of perturbation sizes per node is enough to fit it.
