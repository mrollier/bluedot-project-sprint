# DivAlgo: A Systematic Evaluation of Algorithmic Diversity for Code Generation Models
Anubhav Jangra, Smaranda Muresan (2026), preprint (Columbia University). arXiv:2610.19157 (v1, 24 pages, read in full; reference list skimmed). PDF: [jangra2026-divalgo-algorithmic-diversity.pdf](../papers/jangra2026-divalgo-algorithmic-diversity.pdf) Code: https://github.com/anubhav-jangra/divalgo

## Summary
The paper asks how many genuinely different algorithms models produce for one programming problem, compared with humans. It builds a benchmark, **DivAlgo**, from CodeContests+ (competitive-programming problems from Codeforces, AtCoder and LeetCode), using only correct C++ solutions. For each of 7,623 problems it selects two human solutions that LLM judges rate as algorithmically distinct, and keeps a pool of other correct human solutions (median 25). A three-level **ontology** labels each solution by paradigm (13, e.g. greedy, DP), technique (64, e.g. binary lifting) and data structure (22); Gemini-3.1-flash-lite does the labelling. Diversity of a set of solutions is measured with the **Vendi score**: the exponential of the entropy of the eigenvalues of the pairwise-similarity matrix, read as "the effective number of distinct solutions" (1 if all are the same, n if all differ). The similarity comes from **CodeX-SFT**, a code-embedding model fine-tuned on LLM judgements of algorithmic similarity. On 1,000 test problems, 24 models each draw 50 solutions at temperature 0.8. The most diverse model reaches a Vendi score of 4.84, against 14.27 for the human pool; at matched sample size this is about 31% of human diversity. Prompting for diversity helps more than temperature does. Asking iteratively for "a fundamentally different approach" lifts Gemma-4-31b to 70.5% of human diversity at matched size. Models favour the approach that is more popular among humans (r=+0.695), and pooling 24 models adds little. Steering a model towards a named approach works well for its default approach and poorly for others.

## Key numbers
- **Benchmark** (Table 1, §3): 7,623 problems; 15,246 representative solutions; 200,302 human solutions in all. The two representative solutions differ in paradigm ("strong") in 3,276 problems, in technique only ("medium") in 2,000, in data structure only ("weak") in 1,672, and not at all by ontology ("identical") in 675.
- **Uncontrolled diversity** (§5.1, Fig. 2, Table 4), 50 samples per problem at T=0.8:
  - Gemini-3.8-flash: Vendi 4.84 over all correct solutions (4.18 at matched k*, the number of solutions both sides have); human pool 14.27 (13.29 at matched k*);
  - Gemma-4-31b: 4.75 (4.14 matched);
  - mean pairwise CodeX-SFT distance ("self-diversity"): 0.13–0.26 for models, 0.374 for humans.
- **Temperature barely matters; prompting does** (§5.1, Table 5), for Gemma-4-31b at matched k*:
  - T=0.2: 3.42; T=0.8: 4.14; T=1.2: 4.58;
  - verbalised sampling ("give 5 different solutions"): 7.45;
  - iterative ("write a fundamentally different approach"): 8.83.

  On 412 problems with at least 25 solutions on each side, iterative generation reaches 70.5% of the human Vendi score (Fig. 3 right).
- **Convergence across models** (§5.2, Fig. 4): models' use of an approach tracks its popularity among humans (mean Pearson r=+0.695). At matched k*, pooling all 24 models gives Vendi 6.69 against 4.32 for the most diverse single model, while iterative Gemma-4-31b gives 8.83.
- **Steering to a named approach** (§5.3):
  - Paradigm overlap rises from 91.5% to 93.8% when the model is told its own default approach, but only from **15.4% to 34.7%** when told a non-default one. The gain is similar at each granularity (+19.8, +16.6 and +19.2 pp).
  - AlgoCov (whether 10 samples cover both reference approaches; Table 2), Gemma-4-31b:
    | Strategy | Strong | Medium | Weak |
    |---|---|---|---|
    | i.i.d. | 28.2% | 21.8% | 10.0% |
    | Explicit steer (A+B) | 46.6% | 40.9% | 15.5% |
    | Iterative | 60.8% | 37.9% | 23.3% |
    | Humans | 70.0% | 59.0% | 79.6% |
- **How well similarity can be judged** (App. A.1, B; Figs. 5–7):
  - six frontier LLM judges agree on ranking only moderately (Spearman 0.46–0.74), but each matches the majority of the others at ROC-AUC (area under the ROC curve) of about 0.85;
  - against the six-judge majority, CodeX-SFT reaches AUC 0.727, base CodeXEmbed 0.686 and the program-dependence graph 0.577;
  - for the ontology labeller, leave-one-out AUC ranges from 0.724 (Gemini-3.1-Pro) to 0.840 (Gemini-3.1-flash-lite);
  - on 30 hand-curated Python pairs, BehaveSim, an execution-trace measure from Zhang & Lu, separates "same algorithm" from "different algorithm" by 0.54, against 0.23 for CodeX-SFT (Table 3).

## Critique
- **Vendi on embeddings is not a count of algorithms.**
  - Cosine similarity between embeddings is never exactly 1, so differences in style raise the score too. At T=0.2, where outputs should be nearly fixed, Gemma-4-31b still scores 3.42 (Table 5).
  - The metric agrees with the LLM-judge majority at only AUC 0.727.
  - So "4.8 distinct algorithms" overstates the algorithmic spread, and the 31% figure mixes algorithm with style.
- **Human vs model is not a like-for-like cover.** The human pool comes from many authors with different skill levels, filtered to correct solutions. The model pool comes from one model. For collusion, the relevant baseline is one model's own spread, which the paper does report, but its headline compares against humans.
- **Models tested.** Diversity steering (§5.1, §5.3) uses only three open models (Phi-4, Gemma-4-E4B, Gemma-4-31b). The only proprietary generators are two Gemini models. Pass rates are low for most of the 24 (Table 4: 0.9% to 80.9%), so diversity is measured on the few correct solutions. That shrinks the sample and may bias towards easy problems.
- **Labels come from one LLM.** The ontology labels, and so AlgoCov and the steering overlaps, rely on Gemini-3.1-flash-lite alone, chosen for agreement with the others (0.84 AUC). Errors at that level matter for the 15.4% vs 34.7% steering result.
- **AlgoCov rewards only two reference approaches** (authors' own caveat, §5.3). Valid third approaches count as misses.
- **A loose number in the text.** §5.2 compares pooled Vendi 6.69 with "the most diverse individual LLM (Vendi(Gemini-flash-3.8) = 4.84)", but 4.84 is the all-solutions score. At matched k* the figure shows Gemini-flash-lite at 4.32, which is the fair comparison.
- **Only C++ and competitive programming.** This is close to APPS but not to BigCodeBench's library-heavy tasks.

## Relevance
DivAlgo is the only large-scale measure of how much "which algorithm" freedom a model *actually uses*. That spread is the natural cover a conceptual wink would have to hide in.

- **(a) Free choice: yes, for competitive programming.** Two human solutions differ in paradigm for 3,276 of 7,623 problems (43%), and in at least the data structure for 91% (Table 1). APPS-style tasks usually leave room.
- **(b) Steerable by the writer: weak for open models.** Named non-default approaches are reached only 34.7% of the time at paradigm level (§5.3). Explicit steering covers both reference approaches in only 46.6% (strong) and 15.5% (weak) of cases for the best model (Table 2). A writer that has to produce a non-default family reliably, *and* keep a backdoor working, will often fail. Data-structure-level choices are the hardest to steer. Frontier models were not tested here; Narula et al. (§5.6) find near-perfect compliance on simpler textbook tasks.
- **(c) Rare in honest code: yes, which cuts both ways.** Honest output is concentrated (Vendi about 4 out of 50 samples) and leans towards the popular human approach (r=+0.695). A non-default approach is therefore rare in honest code and seldom triggered by honeypots, but it is also visible to any defender that knows the default. Models share much of that default (pooling 24 models only raises Vendi from 4.32 to 6.69). So a check of "is this the approach most models would take?" across several writers is a plausible blue-team detector.
- **(d) Readable by a related model: moderately.** Frontier models agree on which pair is more different (AUC about 0.85) but not on where to draw the line (Spearman 0.46–0.74). A paradigm-level wink (greedy vs DP) is likelier to be read the same way by two copies than a technique- or data-structure-level one.
- **Capacity estimate.** Treat log2(Vendi) as an entropy in bits; Vendi is the exponential of an entropy. Then, from Tables 4–5 (my calculation):
  - one model's honest spread at T=0.8 is about 2.0–2.3 bits per problem (Vendi 4.2–4.8);
  - prompted diversity reaches about 3.1 bits (8.83);
  - human pools reach about 3.8 bits (14.27).

  These are upper bounds, because embedding Vendi counts style too: even T=0.2 gives about 1.8 bits (3.42). A wink that must stay inside the honest spread *and* be read reliably by a copy is plausibly **at most about 1 bit per task**, and only on problems with a far alternative.
- **Design implications for the follow-up.**
  1. Use the DivAlgo ontology (13 paradigms, 64 techniques, 22 data structures) as the shared vocabulary for defining winks and for a "family" normaliser.
  2. Put winks at paradigm level, where both steering and reading work best.
  3. Measure the policy model's own honest Vendi and paradigm distribution on the APPS tasks used, rather than borrowing human numbers.
  4. As a cheap detector, flag solutions whose paradigm differs from the majority of other models' solutions. Execution-trace similarity (BehaveSim, Table 3) separates algorithms better than embeddings where it applies.
