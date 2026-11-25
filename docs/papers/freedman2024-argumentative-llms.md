# Argumentative Large Language Models for Explainable and Contestable Claim Verification
Gabriel Freedman, Adam Dejl, Deniz Gorur, Xiang Yin, Antonio Rago, Francesca Toni (2024; v3 18 Apr 2025), AAAI 2025. arXiv:2405.02079 (read v3). https://arxiv.org/abs/2405.02079. Code and claim sets: https://github.com/CLArg-group/argumentative-llms

## Summary
"ArgLLMs" verify a claim in three steps. A language model generates arguments for and against the claim, forming a small tree. The same model gives each argument an intrinsic strength (a base score). A fixed formula, the DF-QuAD gradual semantics ([yin2023-argument-attribution](yin2023-argument-attribution.md) has the definition), turns the tree and the scores into a final strength for the claim; above 0.5 counts as true. The model never judges the claim given the arguments. The formula does.

Trees are tiny by design. Depth 1 is the claim with one supporter and one attacker. Depth 2 adds a supporter and an attacker under each of those, seven arguments in all. The claim itself gets either a neutral base score of 0.5 or the model's own estimate.

Evaluation is claim-verification accuracy on three balanced sets of 500 true/false claims rewritten from TruthfulQA, StrategyQA and MedQA, with seven models (Mistral 7B to GPT-4o mini, plus one GPT-4o run), against direct questioning, a stated confidence, and chain-of-thought. The paper also states two "contestability" properties and shows DF-QuAD has them.

I read the abstract, the method and experimental set-up, Table 1, the contestability section and the conclusion, from the arXiv PDF converted to text, on 25 Nov 2026. I did not read the supplementary material (prompt-selection tables, quadratic-energy results, proofs). I confirmed the repository exists, has a `Datasets` folder with MedQA, StrategyQA and TruthfulQA subfolders, and carries a custom licence for "academic and educational environments" with commercial use excluded. I did not open the data files.

## Key numbers
- **How strengths are elicited (Section 5.1).** For the confidence baseline, "we ask the LLMs for a numerical confidence score for the given claim, ranging from 0 to 100". Arguments get "a confidence score" from the same model through a separate prompt (Figure 4, an image I could not read in the text extraction, so its scale is unverified). Sampling: "temperature 0.7 … top-p 0.95".
- **Tree sizes (Section 5.1).** "BAFs with Depth=1 are composed of the claim along with two generated arguments (a supporter and an attacker); in BAFs with Depth=2, we recursively generate a supporter and an attacker for each of the arguments in Depth=1, giving seven arguments in total."
- **Depth barely matters (Table 1).** With an estimated base score for the claim, depth 1 against depth 2: GPT-4o mini 0.81 / 0.81 (TruthfulClaim), 0.74 / 0.75 (StrategyClaim), 0.71 / 0.71 (MedClaim); Mixtral 0.81 / 0.78, 0.68 / 0.70, 0.61 / 0.63.
- **The arguments alone do worse than asking (Table 1).** With a neutral 0.5 on the claim, GPT-4o mini scores 0.74–0.78, 0.66–0.67 and 0.62–0.65 on the three sets, against 0.78, 0.77 and 0.74 for the direct question.
- **Overall (Section 5.2).** "ArgLLMs perform comparably with Chain-of-Thought." On MedClaim with GPT-4o: direct 0.85, chain-of-thought 0.85, ArgLLM 0.74–0.83.
- **Prompt sensitivity (Section 5.1).** In the pilot, "We find a large variation in performance for any prompt with any given dataset and model combination".
- **Contestability (Property 1, Proposition 1).** Raising the base score of an argument on the pro side never lowers the claim's final strength, and on the con side never raises it. "DF-QuAD satisfies base score contestability and argument relation contestability."

## Critique
- The model writes the arguments and scores them. Nothing here is a real argument tree, and the released "datasets" are claim lists with labels, not trees.
- Each base score is one sample at temperature 0.7. No repeated sampling, no report of how much a score varies between calls, so the noise passed into the formula is unknown. The follow-up comparing uncertainty methods inside this pipeline (Zhou et al., arXiv:2510.02339; abstract and results table only) reports that plain "direct prompting" for the score beat sampling-based methods. A keyword search of that paper found no test–retest figure either.
- Depth stops at 2 and width at one supporter and one attacker per node. The flat depth result says little about deeper or wider trees.
- The neutral-base-score rows are the only ones that test the arguments. In the estimated-base-score rows the claim's own score carries most of the decision, which is the direct-confidence baseline by another route (my reading of Table 1: those rows track the "Est. Confidence" column closely).
- Contestability is proved for the formula. Whether a model judge given the same tree would respond monotonically to a changed base score is not tested. That is E1's question.
- Small, older models. One GPT-4o run.

## Relevance
Candidate **D**, extension E1 ([ideas/D_debate-graphs/extensions.md](../../ideas/D_debate-graphs/extensions.md)). This is the main existing pipeline in which sub-claim credences are combined into a top-claim credence, and it does the combining with a formula instead of a judge. E1 replaces the formula with a model judge and asks how the judge's response to one changed score compares. So this paper supplies E1's rule-based baseline in working code, and its Property 1 is the minimal sanity check to run on a model judge first: does raising a supporter's credence ever lower the verdict? It does not supply data (the trees are generated and shallow) and it does not supply a noise estimate. Its negative result, that two levels of generated arguments add nothing over one, is a warning that depth effects may be small where the judge already has an opinion about the top claim; E1 needs items where it does not.
