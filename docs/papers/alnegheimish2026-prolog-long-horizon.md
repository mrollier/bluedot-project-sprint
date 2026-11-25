# Probing for Long-Horizon Deductive Reasoning Capabilities in Language Models with Prolog
Hadeel Al-Negheimish, Jasna Ilieva, Yoon Kim (2026), Findings of EMNLP 2026, pages 40249 onward. https://aclanthology.org/2026.findings-emnlp.1888.pdf. Code and data: https://github.com/halnegheimish/ProloNg

## Summary
The paper builds ProloNg, a synthetic benchmark of logic programs in Prolog, and asks whether a query is provable. Each program is a set of rules and facts that forms a directed acyclic graph. Each predicate has exactly one rule, so answering needs no search: the model only has to follow one chain of rules down to the facts. Every rule and fact in the program is needed for the proof. Depth is the length of that chain, from 0 to 22. The unprovable version of each query is made by changing one fact.

Eight reasoning models are tested with reasoning effort set to high where available: Claude-Opus-4.7, GPT-5.5, GPT-5.4-mini, DeepSeek-V4-Pro, Kimi-K2.6, Qwen3.6-27B, Qwen3.5-27B, Qwen3.5-4B.

Findings: accuracy is near perfect at shallow depth and falls steadily with depth. Most models are near chance beyond depth 10. The failure has a direction: models increasingly answer "unprovable". Because deeper programs are also longer, the authors build a second set where the context is held fixed and only the depth of the query changes. Depth and length each hurt, by a similar amount.

I read the full main text (Sections 1 to 5, Table 1, limitations) on 25 Nov 2026 from the ACL Anthology PDF. I did not read the appendices. Per-model accuracies are in Figure 2 only; I did not read numbers off the plot.

## Key numbers
- **Size.** 100 programs per depth, each with a provable and an unprovable query, at even depths 0 to 22: 2,400 samples. Median input is 133 tokens at depth 0 and 62k tokens at depth 22 (Section 3.3).
- **Headline.** "even the best-performing frontier model, GPT-5.5, degrades to 67% accuracy at depth-20, with the majority of models failing to perform above chance beyond depth-10" (Section 1). Chance is 50%.
- **Second best.** Claude-Opus-4.7 keeps pace with GPT-5.5 "through depth 12 before deteriorating sharply between depths 14 and 16", ending near chance at depth 22 (Section 4.2).
- **Average of four open models, original set (Table 1), depth 0 / 2 / 4 / 6 / 8 / 10.** 0.991 / 0.991 / 0.978 / 0.895 / 0.843 / 0.698, with median inputs of 133 to 2,543 tokens.
- **Same four models, fixed context of 2,604 tokens (Table 1), same depths.** 0.855 / 0.833 / 0.773 / 0.765 / 0.747 / 0.683.
- **Regression on the fixed-context set (Section 4.5).** 600 samples. Context length β = −0.54 and proof depth β = −0.36, "both p < 0.001". In the original set the two are correlated at r = 0.97 and cannot be separated.
- **Direction of failure.** Claude-Opus-4.7, DeepSeek-V4-Pro and Kimi-K2.6 "develop a pronounced conservative bias beyond depth 10". At depth 22, 97 of DeepSeek-V4-Pro's 100 provable queries were wrongly called unsupported (Section 4.4).
- **Right for the wrong reason.** Of GPT-5.5's 84 correct "unprovable" answers at depth 22, only 34 (40.5%) named the fact that was actually missing. For DeepSeek-V4-Pro the figure is 11% of 91.

## Critique
- **Deduction, not probability.** Every link is certain. The paper shows that *following* a chain gets less reliable with length. It does not measure how much weight a model gives to a distant premise.
- **Depth and length are tangled in the main result.** The headline curve is over both at once. The clean separation comes only from four open models at depth ≤ 10 on 600 samples.
- **Prolog syntax, not prose.** Predicates are single letters. Performance on arguments in natural language may differ in either direction.
- **Chains with little branching.** Rule breadth is drawn from a truncated Poisson skewed toward two body literals, and there is one rule per predicate. Wide trees are not tested.
- **Output budget.** Qwen3.5 models often ran out of tokens before answering, which the paper reports as a separate failure. The limitations section notes that a larger budget might change results.
- **Closed models hide their reasoning**, so the trace analysis rests on summaries.

## Relevance to project D
This is the best recent evidence that the reliability of a current frontier model falls with the number of inference steps even when each step is trivial and the whole problem fits easily in context. It bears on project D in three ways.

- It supports the direction of the toy model's premise (distant facts count for less), but for a different reason. In Heckett's model influence fades because each link is weak. Here each link is certain, and the model simply loses the thread. An experiment on LLM judges will see both effects added together unless it separates them.
- The "conservative bias" is a specific, checkable prediction for a judge: when the chain from a revealed fact to the claim gets long, expect the judge to fall back toward "not shown" and not toward a coin flip. In probability terms that is a pull toward the prior, which would look like extra fading.
- The fixed-context design is the control the proposed experiment needs. Longer chains mean longer prompts, and length alone lowered accuracy here (β = −0.54 against −0.36 for depth). Chains of one to four statements should be padded to equal length, or embedded in the same surrounding text, before distance effects are read off.
