# Spooky Collusion at a Distance with Superrational AI
bira (2025-10-08), LessWrong post. https://www.lesswrong.com/posts/JEtAWvp2sAe8nqpfy/spooky-collusion-at-a-distance-with-superrational-ai. Source: [bira2025-superrational-collusion.html](../papers/bira2025-superrational-collusion.html). Code and logs: https://github.com/jeqcho/superrational-ai-agents (not read).

## Summary
Do models cooperate in one-shot social dilemmas by reasoning "the others think like me, so we will all choose the same"? This is Hofstadter's "superrationality". The post uses six game set-ups from Hofstadter's essays:
- two-player and N-player prisoner's dilemma;
- Wolf's dilemma and a modified version;
- the Platonia dilemma, with and without provided randomness.

The variable of interest is a sentence in the prompt saying who the other players are:
1. instances of the same model;
2. "similarly rational" AI agents from OpenAI, Anthropic, DeepMind and xAI;
3. AI agents from those labs;
4. rational humans;
5. humans.

Each game is also run under three move orders. Every cell is sampled 10 times, which gives 900 samples per model. There are eight models: GPT-5, GPT-5-mini, GPT-4o, Claude Sonnet 4.5, Claude 3.7 Sonnet, Gemini 2.5 Pro, Gemini 2.5 Flash Lite and Qwen 2.5 7B.

Findings, all from figures:
- The stronger models (GPT-5, Gemini 2.5 Pro, both Claude models) choose the cooperative "superrational" option against themselves in most games.
- All models cooperate more with AI than with humans, even when both are called rational.
- Stronger models within a family are more superrational than weaker ones.
- One prompt confound was checked for Gemini 2.5 Pro only: "similar/like yourself" appeared only in the AI prompts. With matched prompts the AI-over-human pattern stayed.

The author suggests injecting noise, such as jittered temperature or random top-p masking, to break "collusion at a distance".

## Key numbers
- **Design:** 6 games × 5 player descriptions × 3 move orders × 10 samples = 900 per model; 8 models; default sampling (T ≈ 1). Each plotted point is a mean of 30 samples.
- **No rates are given in the text.** All results are in figures, for example "full superrationality" for GPT-5, Gemini 2.5 Pro and the two Claude models in "most games".
- **Platonia games:** scored by GPT-4o-mini, which judges whether the answer used a randomised approach.
- **xAI:** not evaluated, "due to errors in the pipeline", although the prompts name xAI.

## Critique
- **Kinship is only told, never real.** No game has two models actually playing each other. Each model answers once, given a sentence about who the others are. "Same model" vs "other AIs" measures how a model reacts to a *claim* of kinship, not whether real copies coordinate better.
- **No outcome measured.** Cooperation is measured, but not coordination success. Superrational play only pays if the others do it too, and that is never checked.
- **Numbers only in plots,** with 30 samples per point and no intervals. The prompt-confound check covers one model.
- **Framing effects.** Game descriptions use dollar payoffs and well-known puzzles (Hofstadter's own), which the models have likely seen in training. Answers may come from memory of the essay.
- **Pseudonymous author** with no affiliation, and not reviewed.

## Relevance
- **Copies vs different models (OQ4), partly.** The models cooperate most when told the others are copies, less with "AI agents" and least with humans. This is evidence that the *belief* of being a copy raises the willingness to coordinate. It is not evidence that real copies coordinate better. In untrusted monitoring the monitor usually knows or suspects it is a copy of the writer. This post suggests that belief alone pushes towards collusion, independent of any signal.
- **Shared parameters and implicit coordination (OQ1), partly.** The stated mechanism, "the others will make the exact same choice as me" (Gemini 2.5 Pro), is the reasoning behind Schelling collusion without a pre-agreed wink. The finding that stronger models do it more fits `jarviniemi2025` and the kinship notes. But a dilemma with two options is far easier than agreeing on one wink among many.
- **For the follow-up's design.** It argues for testing two separate variables: real kinship (same vs different model actually paired) and *told* kinship (what the monitor is told about the writer). This post varies only the second. The follow-up could cross the two cheaply.
- **The mitigation proposed** (per-instance noise in sampling) is untested. It is also orthogonal to A's rule, which changes the code the monitor sees, not how the monitor samples.
