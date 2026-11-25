# Where project D could go next

25 November 2026. A brainstorm, not a plan. It rests on three literature scans run by separate agents on this date, and on the results in [report.md](report.md). Where a source was read only as an abstract or a search snippet, I say so; treat those lines as leads.

Ranked for a research line that outlasts the sprint, with a note on which first steps fit inside it.

## The short version

1. **Project D asked a question about the wrong object.** It measured an upper bound in a toy model. The scans show where the live questions are: in the *stability* of arguments under the real debate protocol, and in whether real judges behave like the toy judge at all.
2. **The best fit between open safety questions and a damage-spreading background is an experiment, not more theory:** measure how a small error in one sub-claim spreads to the conclusion of a real argument, node by node. The UK AISI lists this as a question with no prior work.
3. **The best cheap bridge from D to language models:** let D's exact optimal debaters play the reveal game against a language-model judge. No one has done a two-sided selective-disclosure experiment with a model judge, and the solver already exists.
4. **The best analytical question** is not a sharper version of Heckett's theorem. It is whether the actual game is governed by a worst-case threshold or a typical-case one, which differ by a factor of six in link strength on the trees studied here.
5. **More theorems about Heckett's guarantee on trees are the least valuable option.** That includes the "one piece of theory" I recommended in the report.

## 1. What the scans found

### 1.1 The open problems, in the field's own words

From the UK AISI Alignment Project's research areas ([note](../../docs/papers/aisi2025-alignment-project-research-areas.md), read in full by the agent):

- **Non-stable points.** "Most computations in practice will involve at least one non-stable point… In the prover-estimator debate theorems we model these non-stable portions of the computation as known to everyone, including the estimator, but this is unrealistic for natural language debates."
- **Perturbation experiments**, listed under questions with no known prior work: "Conduct empirical experiments to examine the effects of small perturbations on scalable oversight protocols in practice."
- **Small settings.** "Positive results beyond minimal two turn interaction have proven difficult to demonstrate even in frontier models… Can we construct empirical settings which capture characteristics of scalable oversight… but where the student model remains small?"
- **Correlated evidence.** "we might become overconfident in a claim because an AI provides many pieces of evidence that appear independent but are actually correlated".
- **A Bayesian analogue.** "Are there analogues to the prover-estimator debate results in more natively Bayesian versions of scalable oversight…?"
- **The definition itself.** "Is (ε, ρ)-stability the right notion and is there a better definition of stability?"

### 1.2 What moved in 2026

- **Stability now has a precise form.** Li, Xun, Chen and Brown-Cohen, "How to Have a Sensitive Debate" (October 2026; [note](../../docs/papers/li2026-sensitive-debate.md)): the stability of an argument step is the fractional block sensitivity ρ of the function that combines its sub-answers. Cost grows as ρ^d over depth d, with a matching lower bound. The paper uses one ρ for every level and assumes all leaves are distinct. Its last section asks whether a protocol can beat this barrier.
- **Heckett's post drew no response.** Zero comments, no solver code, no paper version (checked 25 Nov). His group's earlier post, "Synthetic Scalable Oversight" ([note](../../docs/papers/heckett2026-synthetic-scalable-oversight.md)), has open code for a debate environment on scale-free graphs with trained debaters. It names a milestone: "a synthetic debate-style environment that reproduces natural-language debate protocol rankings". It also warns that "a proof for… an Erdős–Rényi random graph model might fall apart for… a Barabási-Albert random graph model".
- **A criticism that applies to D.** The one comment on that post (Joe Collman) questions calling the fully informed judge's answer "ground truth". D's error measure does exactly that.
- **Empirical debate stayed discouraging.** In the 2026 studies the scans found, more turns mostly did not help model judges, and in one they hurt. Two results point the other way: at training time, an extra round compensated for a weakened judge ([note](../../docs/papers/kenton2026-debate-training-reward-hacking.md)), and deeper debates were more robust to one kind of judge exploitation (a LessWrong post, read in part). Nobody has measured error against debate length beyond three turns.

### 1.3 What is known about model judges

- **The per-step question is open.** No study was found that measures how much a premise moves a model's stated probability per inference step, against the Bayes-correct amount.
- **Models that compute are nearly exact; models that judge are not.** On tree-shaped Bayes nets written out in text, GPT-4 reasoning unaided got 6% right at ten variables and 96–100% when it wrote a program ([note](../../docs/papers/nafar2024-reasoning-uncertain-text.md)). Any experiment has to decide which of those it is measuring.
- **Depth hurts even with certain links.** Most of eight frontier models fall to chance beyond depth 10 at fixed context length ([note](../../docs/papers/alnegheimish2026-prolog-long-horizon.md)).
- **Receivers do not discount silence.** In a 2026 study with one sender choosing what to say, model receivers barely adjusted for what was left out (read through a machine summary). That is the toy judge's central assumption, observed in practice.
- **No one has fitted a correlation length** or a per-step attenuation to a single model judge. Ising-style fits exist only for groups of agents.

### 1.4 What the model maps onto

From the physics and economics scan ([notes](../../docs/papers/README.md) for Lyons–Pemantle 1992, Mooij–Kappen 2007, Efthymiou–Zampetakis 2023 and 2024, Kovařík–Carey 2019):

- **Heckett's condition is a worst-case (first-moment) threshold with random slopes.** Its natural relatives are uniqueness thresholds, where an adversary sets the boundary. The typical-case relatives (reconstruction, spin-glass transition) use the *squared* slope and hold much further. The agent's quadrature for trees of degree 8: the first-moment condition fails at σ ≈ 0.50 (I confirmed this with the project's solver), the second-moment one only at σ ≈ 2.9 (not confirmed by me).
- **A published sharp theorem already covers the "average, not maximum" statement.** Lyons and Pemantle (1992): for independent random weights on any tree, sums of path products vanish when (mean weight) × (branching number) < 1 and do not when it exceeds 1. This is the report's "average branching" predictor with a theorem behind its threshold. The gap: in Heckett's model a link's slope depends on how many children hang below it.
- **For degree up to 4 the theorem holds at every link strength.** The product ρ never reaches 1 (limits 0.67 and 0.89 for degrees 3 and 4; confirmed with the solver). So the regime of the report's main experiments could never have left the "safe" side.
- **Loops and heavy tails.** Without fields, a diverging second moment of the degree distribution destroys the disordered phase of Ising and spin-glass models, exactly as it removes the epidemic threshold. The agent predicts Heckett's model is more forgiving, needing only a finite 3/2 moment, because each link's own random field damps hubs. That prediction is an inference from a two-line bound, untested.
- **Damage spreading is the same object at first-moment level.** "Branching × attenuation < 1" and the Derrida–Pomeau criticality condition are both the mean offspring of a branching process of perturbations. The difference matters, though: damage spreading asks about a typical perturbation, debate about one placed by an adversary.
- **Economics has studied two-sided disclosure for forty years,** with small examples and independent evidence. In Glazer and Rubinstein's debate model, every optimal rule for the listener makes the strength of a counter-argument depend on the argument it answers. Heckett's judge has no such rule: it is the naive listener. No paper was found that puts a graphical model under the evidence.
- **The closest prior model is not cited by Heckett.** Kovařík and Carey (2019), "feature debate": same game form, and they name Bayesian networks as future work.

## 2. Candidate directions

Each has a question, why it is open, a first test, and what I think is wrong with it.

### Empirical

**E1. How stable are real arguments? Damage spreading on argument trees.**
- *Question.* Take real argument trees. Perturb one sub-claim's stated credence by a small amount. How much does a model judge's verdict on the top claim move, as a function of the node's depth, its number of siblings, and the kind of step (a chain where every link is needed, or several independent supports)?
- *Why open.* It is the AISI's perturbation question, listed as having no prior work, and the measured quantity is an empirical version of Li et al.'s ρ. It also tests the agenda's own claim that most computations contain a non-stable point.
- *Fit.* This is perturbation-based node importance and damage spreading, applied to a new kind of network. D's lesson transfers as a hypothesis: sensitivity should concentrate near the top claim.
- *First test.* Fifty trees from one dataset (candidates: Kialo debate trees, 2–6 levels; EntailmentBank, 7.6 nodes on average; forecasting decompositions), one small model, one perturbation size, a few dollars.
- *What is wrong with it.* (a) "A small perturbation" of a sentence is not well defined; stated credences are the cleanest handle and may be artificial. (b) Logical proofs are fragile by construction, since every premise is needed, so on proof datasets the answer is known in advance. The interesting material is evidence-weighing arguments, where ground truth is scarce. (c) Safety needs the worst case over where an adversary perturbs; damage spreading measures the typical case. The experiment must report the maximum over nodes, not only the mean. (d) It measures the judge and the argument together.

**E2. Exact debaters against a model judge.**
- *Question.* Render small factor trees as text with stated strengths. Let D's solver pick the optimal reveals for both sides. Does a model judge end where the naive judge of the model ends, where a Bayes-correct sceptical judge would end, or somewhere else? Does a hub at the claim cost what the model says?
- *Why open.* No two-sided selective-disclosure experiment with a model judge was found. It is a direct, cheap attempt at the milestone Heckett's group named. Debaters need no training because the game is solved exactly.
- *First test.* Seven-fact trees, 100 boards, three reference judges, one model: under $20.
- *What is wrong with it.* The translation from an Ising energy to sentences is my invention, and results may reflect the translation. A reasoning model will compute, which tests arithmetic. And a mismatch between the model judge and the toy judge would be uninformative unless the three reference judges are fixed beforehand.

**E3. Does influence fade with distance for a model judge?** The experiment from the report's last section. Still open according to the scan, and E2 mostly contains it. Its specific risks, from the scan: prompt length confounded with chain length; elicitation method changes the sign of the deviation; token probabilities are unavailable on most frontier models.

### Analytical and numerical

**A1. Which threshold governs the game: worst-case or typical-case?**
- *Question.* The guarantee is a worst-case quantity. The game has two opposed players whose choices partly cancel. Between σ ≈ 0.5 and σ ≈ 2.9 on degree-8 trees, the guarantee stops improving while a typical-case quantity keeps decaying. Which does the actual debate error follow?
- *Why it matters.* If the game follows the typical-case threshold, debate in this model is local over a region six times wider in link strength than the theorem certifies, and the theorem's condition is the wrong design rule. Heckett's own published numbers hint at this: the gap between error and guarantee grows from 2.6 to 23 times between budgets 1 and 100, which is an extra decay exponent of about 0.5 (my arithmetic from his two endpoints).
- *How.* The exact game is too large beyond a few reveals. But if one side commits to its whole set first, the other side's best reply is a tree computation like the one already in the solver. Any committed set gives a bound, so the game value can be enclosed from both sides on large trees.
- *Fit.* A phase diagram with three regions is native ground for a physicist.
- *What is wrong with it.* It stays inside the toy model. The enclosures may be too loose to separate the two exponents. D's σ = 1 runs already sat inside this band and I did not notice.

**A2. Heterogeneous stability in the real protocol.**
- *Question.* Li et al. use one ρ for all levels. With a different sensitivity at each node, is the cost a product along the path the debate takes, so that one sensitive node costs a fixed factor wherever it is? What happens when leaves are shared?
- *Why open.* The scanning agent's reading is that the proof multiplies one factor per level and so would give a path product, but the paper does not say so, and nobody has computed the whole-tree quantity for a tree with one sensitive node. This is D's hub question asked in the protocol that safety cases are being written for.
- *What is wrong with it.* It may be a remark the authors consider obvious. It needs the paper's machinery (Boolean function analysis, a linear program), which is further from my toolbox than the rest. Worth one careful read and an email before any work.

**A3. Shared premises: the other kind of hub.**
- *Question.* D studied a claim that depends on many others. The extreme hubs in real dependency graphs go the other way: one lemma used by thousands. In a judge's eyes, many consequences of one shared premise look like independent support. How overconfident does a naive judge become, as a function of how widely a premise is shared?
- *Why open.* It is the AISI's correlated-evidence problem, and the report named in-degree hubs as untested. Li et al. assume it away.
- *How.* It needs graphs with loops. Exact inference is feasible on small graphs; for large sparse ones there is a convergence criterion for belief propagation through a spectral radius (Mooij–Kappen), and Heckett's group has scale-free graphs in open code.
- *Fit.* Heterogeneous degree and loops are network science proper. The epidemic-threshold analogy gives a sharp prediction to test: locality should survive heavier tails here than an epidemic threshold does.
- *What is wrong with it.* The forgiving behaviour may be an artefact of every link carrying its own random field. The solver must be extended beyond trees.

**A4. A sceptical judge.** Replace the judge who ignores hidden facts by one who reasons about why they were not shown, as in the economics of disclosure. With two fully informed opponents, classical results suggest errors shrink sharply. It answers Collman's criticism and connects to the finding that model receivers do not discount silence. Risk: with enough scepticism the model may become trivial.

**A5. A branching-number version of Heckett's theorem,** resting on Lyons–Pemantle, and a recursion for the guarantee from the half-budget argument. Clean, well within reach, and a fair thing to send the author. But it is a sharper statement about an upper bound in a toy model. This is the "one piece of theory" of the report; having seen the scans, I rank it last.

## 3. Ranking

| | Safety relevance | Open, per the scans | Fit to a network-science background | Cost of a first test | Main risk |
|---|---|---|---|---|---|
| E1 damage spreading on real arguments | High: an AISI-listed gap, the real protocol's quantity | Yes (stated as no prior work) | Highest | Days, under $50 | Ill-defined perturbation; typical ≠ worst case |
| E2 exact debaters, model judge | Medium–high: tests the toy against real judges | Yes | Medium | Days, under $20 | Text translation is arbitrary |
| A1 worst-case or typical-case game | Medium: says which design rule is right, inside the toy | Yes (nothing found) | High | One to two weeks, $0 | Loose bounds; toy model |
| A3 shared premises | Medium–high: an AISI-listed problem | Partly | High | Weeks, $0 | Model artefact; solver work |
| A2 heterogeneous stability | High if non-trivial | Unclear | Low–medium | A few days of reading | May be obvious to the authors |
| A4 sceptical judge | Medium | Partly | Low–medium | One week | May trivialise |
| A5 branching-number theorem | Low | Mostly known | High | One to two weeks | Adds little |

**My recommendation.** E1 as the main line, with E2 as the cheap first step, because E2 builds the judge-measurement harness that E1 needs and reuses D's solver. A1 is the one to pick if the goal is a self-contained physics-flavoured result with no API cost.

**Inside the sprint:** only E2's first test, or the email in section 5, would fit. Everything else is longer.

## 4. Criticism of my own work, carried forward

- **I measured a bound and called it debate.** Any next step should measure the game or a real judge, and say which.
- **I tested a regime that could not fail.** Degree 4 satisfies the theorem at every link strength. The interesting regime, where the guarantee and typical behaviour separate, was one parameter away.
- **I found the classical baseline only after choosing the question.** Before starting any direction above: one day of reading the nearest classical result and one kill test, in that order.
- **My decision rules misfired twice.** For a new experiment, write the rule, then run it on fake data in which the dull answer is true and check that it stays silent.
- **The safety link was an afterthought.** E1 and A2 start from a question the safety field has written down. A1, A3 and A5 start from the model and would need the link argued again.
- **This ranking has its own bias.** I rate E1 highest partly because it flatters the fit to a damage-spreading background. An outside view might say the most valuable thing is the least tailored: A2, a short note in the real protocol's terms. And every "no prior work found" above is a limited search by one agent on one day.

## 5. Things worth doing whatever is chosen

- **Write to Heckett** (and mention Kovařík–Carey, which his post does not cite): the reproduction and its 4% gap, the half-budget argument, the Lyons–Pemantle statement, and the fact that degree 4 is unconditionally safe in his model. Offer the solver; his group has none public.
- **Ask one author of "How to Have a Sensitive Debate"** whether heterogeneous sensitivity gives a path product. A two-line answer would settle A2.

## 6. What I do not know

- Whether any of this interests the people who work on debate. Nobody answered Heckett's post.
- Whether the remaining sprint hours go to project A, which is the chosen project.
- Whether argument trees with graded evidence and trustworthy ground truth exist at all. E1 depends on it.
