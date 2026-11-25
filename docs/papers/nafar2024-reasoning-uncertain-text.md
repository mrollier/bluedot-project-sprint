# Reasoning over Uncertain Text by Generative Large Language Models
Aliakbar Nafar, Kristen Brent Venable, Parisa Kordjamshidi (2024; v3 27 Dec 2024), AAAI 2025. arXiv:2402.09614 (read v3; v1 was titled "Probabilistic Reasoning in Generative Large Language Models"). https://arxiv.org/abs/2402.09614. Code and data: https://github.com/HLR/BLInD

## Summary
The paper introduces BLInD (Bayesian Linguistic Inference Dataset). Each instance is a small Bayesian network written out in plain English ("If orange event is True, then grey event is True with probability of 12%"), followed by a probability query. The model must return a number, and the answer is checked against exact inference from the Python library pgmpy.

The networks are trees. All variables are binary. Every network is a connected directed acyclic graph in which "each node has at most one parent (arborescence)". There are nine splits, V2 to V10, by number of variables. Conditional probabilities are drawn uniformly from 0.01 to 0.99. A network with V variables therefore has 2 + 4(V − 1) stated probabilities.

Models: GPT-3.5 (gpt-3.5-turbo-0613), GPT-4 (gpt-4-0613), Llama-3-70B-instruct. Five methods are compared: answering directly, chain-of-thought, writing Python (PAL), writing a Monte Carlo simulation, and writing a ProbLog program. Two helper steps are also tested: first extract the numbers, or first write down the graph.

The finding: asked directly, models fail almost completely beyond three or four variables. Asked to translate the text into a program, the best model is almost perfect at every size.

I read the abstract, the dataset and methodology sections, the experiments section with Tables 1 and 4, the CLADDER comparison and the start of Appendix A on 25 Nov 2026, from the arXiv v3 PDF. I did not read Appendices B to D in full.

## Key numbers
- **Test set.** 100 instances per split, 900 in total, the same for every model (Experiments, "Evaluation Splits").
- **Scoring.** An answer is correct if it is within ±0.01 of the true probability. Accuracy "at a threshold of 0.01 was nearly identical to that at 0.05".
- **Direct answers collapse with size (Table 1, accuracy in %, V2 / V3 / V4 / V5 / V10).**
  - GPT-4, zero-shot direct: 44 / 23 / 9 / 9 / 2.
  - GPT-4, zero-shot chain-of-thought: 79 / 63 / 27 / 10 / 6.
  - GPT-4, few-shot chain-of-thought: 78 / 64 / 36 / 25 / 7.
  - Llama-3, zero-shot chain-of-thought: 63 / 45 / 21 / 17 / 2.
  - GPT-3.5, zero-shot chain-of-thought: 53 / 8 / 4 / 5 / 0.
- **Averages over V2–V10 (Table 1).** GPT-4 chain-of-thought 24 to 29; Llama-3 21 to 22; GPT-3.5 9 to 12.
- **Programs fix it (Table 4, average over V2–V10).** GPT-4: ProbLog 98, Monte Carlo 94, PAL 48. Llama-3: ProbLog 89, Monte Carlo 87. GPT-3.5: ProbLog 62. GPT-4 with ProbLog still scores 96 at V10.
- **Not about wording.** On an adaptation of CLADDER with natural-sounding contexts (at most 4 variables, 100 instances) the same trend holds. The authors conclude that difficulty "depends on the depth of reasoning required and the number of variables involved".
- **Graph counts (Table 6).** The generator produces 1, 2, 4, 9, 20, 47, 101, 163 and 116 distinct tree shapes for V2 to V10.

## Critique
- **The score is exact-match, not size of error.** A model that updates in the right direction but by too little counts the same as one that answers at random. The paper says nothing about under- or over-updating.
- **No analysis by distance.** Results are split by number of variables only. The paper does not report error against the number of steps between the evidence and the queried variable, nor against the shape of the tree, though the data would allow both.
- **Queries are filtered to be hard.** Only queries that involve every variable in the network are kept, so "number of variables" and "length of the required calculation" are the same thing here.
- **Old models.** GPT-4-0613 and Llama-3. Nothing from 2025 or 2026, and no models with built-in reasoning. The ProbLog result suggests a current reasoning model with code execution would score near 100.
- **Small samples.** 100 per cell, so a cell reading of 5 against 10 is within noise.
- **Licence.** The paper gives no licence for the dataset. I did not check the repository's licence file.

## Relevance to project D
This is the closest existing dataset to the "evidence tree around a claim" in Heckett's model: binary variables, tree-shaped dependence, stated conditional probabilities, an exact answer. For step 4 of the report's next steps it is the natural starting material, and its generator can produce trees with chosen depth and branching.

It also carries the main warning for that experiment. If the conditional probabilities are stated as numbers, the task is arithmetic. A weak model fails it for reasons that have nothing to do with how it weighs evidence (GPT-4 at 6% on ten variables), and a strong model with reasoning switched on will simply compute the exact answer (GPT-4 with ProbLog at 96 to 100%). Either way the result would say little about a judge reading an argument. A test of "does influence fade with distance" needs a measure of how far the answer moved, in log-odds, compared with the correct move, at each distance. This paper does not report that, and nothing else I found does.
