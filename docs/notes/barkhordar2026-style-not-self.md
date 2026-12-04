# Style, Not Self: Surface Cues Explain Zero-Shot Code Attribution by Large Language Models
Ehsan Barkhordar, Surendrabikram Thapa (2026-09-24), arXiv preprint. arXiv:2609.30048v1. Source: [barkhordar2026-style-not-self.pdf](../papers/barkhordar2026-style-not-self.pdf)

## Summary
The paper tests whether current commercial models can recognise their own Python code with no training (zero-shot). Five core models (GPT-5, Claude Haiku 4.5, Gemini 2.5 Flash, Grok 4 Fast, DeepSeek-V3) write solutions to MBPP, HumanEval and DS-1000. Seven more write MBPP solutions. There are four tasks: pairwise self-recognition, individual self-recognition, naming which model wrote a solution, and blind preference between two solutions.

Results:
- **Individual task.** Balanced accuracy is 49.4-58.2% across 15 model-benchmark cells, and only two Grok cells survive correction. Raw accuracy (38-67%) mostly reflects how readily each model claims authorship.
- **Pairwise task.** Accuracy ranges from about 29% to 84%. It correlates at r = 0.93 with how often the evaluator's own solution is the longer one.
- **Naming the author.** Some pairs are consistently attributed backwards.

The normaliser removes docstrings, comments and type annotations, renames locals, parameters and nested functions to v0, v1, ..., and re-serialises from the AST. Pass@1 is unchanged item by item. Ten of the twelve re-tested results then fall between 43.6% and 57.8%, none significant. The other two follow a length difference the normaliser leaves. Claude Haiku's self-preference disappears.

A trained character n-gram classifier still separates most normalised pairs: 93-96% on GPT-5 pairs and 58-83% on others. On the five-way task it drops from 73.4% to 40.7%, where chance is 20%.

## Critique
- **Zero-shot only, mostly small models.** The authors note this. It says little about fine-tuned colluders, which is the threat in Gardner-Challis et al.
- **"Ten of twelve at chance" is not "ten of twelve above-chance results neutralised".** Several of the twelve were at or below chance before normalisation. For example, Gemini against GPT-5 was 50.0%, and several were significantly below 50%.
- **Wide intervals.** The confidence intervals of the null results extend up to 14 points from chance.
- **Short code.** Solutions average 7-20 lines, much shorter than what a monitor would review in practice.
- **Normaliser bugs along the way.** The normaliser needed two fixes (lambda parameters, imports inside function bodies) before it was correct.
- **Many pairs become identical.** After normalisation, 26-33% of some pairs are identical. Results are computed only on pairs that still differ.

## Relevance to our proposal
This is the most direct evidence that rule-based, AST-level normalisation preserves correctness and removes the cues untrained judges rely on. Three points carry over:

- **The classifier result.** Authorship signal survives normalisation. Our decoders and fine-tuned monitors should be expected to find it, so "zero-shot judge at chance" is too weak a success criterion.
- **The normaliser bugs.** Behaviour preservation must be tested, not assumed.
- **The identical-pairs effect.** Stronger canonicalisation merges more programs. That is good for removing signals, but it could also merge a backdoored program with an honest one in ways that change how readable the backdoor is, which is a further reason to measure honest detection.
