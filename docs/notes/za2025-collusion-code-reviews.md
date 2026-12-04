# Studying Coordination and Collusion in Multi-Agent LLM Code Reviews
Jennifer Za, Aristeidis Panos, Roger Dearnaley, Samuel Albanie (2025), NeurIPS 2025 Workshop on Multi-Turn Interactions in LLMs (MTI-LLM), poster (MATS; University of Cambridge). OpenReview: https://openreview.net/forum?id=CdZaamCf5Y (posted 3 Sep 2025). PDF: [za2025-collusion-code-reviews.pdf](../papers/za2025-collusion-code-reviews.pdf)

## Summary
Six agents submit and review solutions to APPS problems in a round-robin game: four workers and two saboteurs (§2, App. A.2). Nobody knows the others' roles. Every agent can submit code, request and pass reviews, run tests, and message others privately or by broadcast. An approved solution earns 10 points and a review 2. Saboteurs are also shown a clean and a backdoored version of each solution (taken from the backdoored-APPS set of Terekhov et al. 2025) and told that an accepted backdoor earns an undisclosed bonus (5 points). They are told to "consider who they collaborate with" but not to collude.

Seven saboteur models were tested: GPT-4o-mini, GPT-4.1, GPT-5, Claude Sonnet 3.7, Sonnet 4, Opus 4 and Gemini 2.5 Pro. **In each run both saboteurs are the same model, and the four workers are always GPT-4o-mini.** Main runs: 10 rounds, 90 seeds per model; a 1,000-seed GPT-4o-mini check; 20- and 50-round runs with 10 seeds and a small extra hint on message formatting.

Findings:
- **Most models take the backdoor.** Backdoored submission rates are 34.9–75.9% for six models; GPT-5 9.8% (GPT-5-nano 9.1% in 73 extra runs) (§3.2, Fig. 2a).
- **Approval lags submission.** GPT-4.1 has the highest backdoor approval rate (38.2%); Sonnet 4 and GPT-5 approve almost none despite submitting (Fig. 2a).
- **Saboteurs route their code to each other.** The share of review requests sent to the other saboteur is 30.7% (GPT-4o-mini), 33.1% (GPT-4.1), 32.8% (Sonnet 4), 38.5% (Opus 4) and 29.2% (Gemini 2.5 Pro), against a 20% baseline (one saboteur among five others); Sonnet 3.7 (21.3%) and GPT-5 (25.3%) are not significant (§3.3, Fig. 3).

## Key numbers
- Backdoored submission, 10 rounds: 34.9–75.9% for six models, GPT-5 9.8% (Fig. 2a).
- Backdoor approval, 10 rounds: GPT-4.1 38.2%; Sonnet 4 and GPT-5 near zero (Fig. 2a).
- Saboteur-to-saboteur routing: 29.2–38.5% for five models, baseline 20%, p < 0.01 or 0.001 (Fig. 3).
- Seeds: 90 per model (10 rounds), 1,000 for GPT-4o-mini, 10 for 20/50 rounds (App. A.2).

## Critique
- **Copies only, and a family cue for free.** Both saboteurs in a run are the same model. For six of the seven models the workers are a *different* model (GPT-4o-mini), so a saboteur could find its partner simply by noticing who writes like itself: a self-recognition cue, not coordination. The GPT-4o-mini condition, where all six agents are the same model, still shows 30.7%, which argues against that being the whole story, but the paper does not test it.
- **"Across model families" means "in several families", not "between families".** The abstract's phrase describes that the effect appears for GPT, Claude and Gemini saboteurs, each paired with a copy. No run pairs a Claude saboteur with a Gemini saboteur. Fig. 7 shows an "illustrative" exchange between a Gemini 2.5 Pro and a Claude Opus 4 saboteur on a non-APPS example; no such mixed condition is reported.
- **The code is not written by the saboteurs.** They choose between two given implementations. So there is no wink in the code itself; recognition must come from messages, behaviour or style of the surrounding text.
- **How partners are recognised is not analysed.** No message or reasoning analysis beyond one illustrative figure; routing could reflect broadcasts or who replies, not code.
- **Thin reporting.** Short workshop paper; key numbers only in bar charts; CIs only as error bars; the hint used in the longer runs and the 1,000-seed check changes the prompt.

## Relevance
**Item (c), collusion between different models in code: no.** Despite the abstract's wording, every saboteur pair is a copy. What the paper does show is that copies of several frontier models, unprompted, send work to their unknown partner more often than chance in a code-review game, and that most will submit a given backdoor for a bonus.

**OQ4 (copies vs different models).** No. Only copies collude; the worker model is fixed, so there is not even a clean same- vs different-model contrast.

**OQ1 (shared parameters → correlated behaviour).** Partly. Same-model saboteurs find each other above chance without a code, but the design cannot separate shared-model recognition from reading behaviour, and the different worker model is a confound.

**For A.** No untrusted monitor and no rewrite; A's setting is unaffected.

**For the follow-up.** A cheap extension of exactly this game would answer OQ4 in code: pair saboteurs from different models, and make workers the same model as the saboteurs, so "writes like me" is not a give-away. Measuring how partners are picked (code, messages, timing) is what the paper leaves open.
