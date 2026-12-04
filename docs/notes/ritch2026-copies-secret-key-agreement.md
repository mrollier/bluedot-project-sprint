# Copies of a secret LLM can agree on a secret key over a public channel
Matthew Ritch (2026-11-09), LessWrong post, cross-posted from the author's blog. Epistemic status given as "exploratory, no running protocol, theoretical estimates from a single experiment and 4 closed-weights models". https://www.lesswrong.com/posts/Y5B742yjGwE9tc6BC/copies-of-a-secret-llm-can-agree-on-a-secret-key-over-a. Source: [ritch2026-copies-secret-key-agreement.html](../papers/ritch2026-copies-secret-key-agreement.html). Code: https://github.com/matthew-ritch/llm-experiments/tree/main/prefkey (not read).

## Summary
Two copies of one model agree on arbitrary binary preferences ("a navy helmet or a marble teapot?") more often than two different models do. The post measures this and turns it into two uses:
- **Fingerprinting:** a simple agreement test tells whether two respondents are the same model.
- **Key agreement:** the answers form a noisy bit string that copies share and outsiders only partly know. It can be refined into a secret key with Maurer's public-discussion method and one-way messages.

**Method.** 150 random adjective+noun pair questions. Each question was asked 8 times (4 per order) to Opus 5.5, Sonnet 5.5, GPT-6 Sol and GPT-6 Luna, at medium reasoning and default sampling (no temperature control). Agreement between models A and B on a question is p_A·p_B + (1−p_A)(1−p_B), averaged over questions. "Agreement between copies" is the same formula with one model's own choice rate. In a second arm, each model is asked to guess another model's choice. The secret-bit rate is the Csiszár–Körner one-way rate h(ε_AE) − h(ε_AB), which assumes independent disagreements. Question counts come from the Chernoff–Stein lemma at a 10⁻⁶ false-accept rate.

**Results.**
- Copies agree 85–97%. Every pair of different models agrees 76–81%.
- Asking a model to predict another model's choice does not raise agreement. Asking a model to predict its *own* choice in the third person lowers it (Sonnet 96.9% as itself vs 84.4% when predicting itself).
- Most of the signal comes from a few "divisive" questions. The author was surprised how much models from different labs agree.

## Key numbers
- **Per model** (95% CIs; question counts are extrapolations):

  | Model | Copies agree | Closest other model | Questions to fingerprint | Secret bits/question | Questions for 128-bit key |
  |---|---|---|---|---|---|
  | Sonnet 5.5 | 96.9% [95.3, 98.3] | GPT-6 Sol predicting Sonnet, 81.4% | 121 [84, 197] | 0.50 [0.39, 0.60] | 258 [215, 332] |
  | GPT-6 Sol | 92.4% [90.2, 94.5] | Sonnet 5.5, 80.2% | 235 [145, 443] | 0.33 | 385 |
  | Opus 5.5 | 89.4% [86.7, 91.8] | Sonnet 5.5, 81.2% | 544 [282, 1530] | 0.21 | 610 |
  | GPT-6 Luna | 85.1% [81.8, 88.2] | GPT-6 Sol, 78.7% | 1057 [447, 4085] | 0.14 [0.07, 0.21] | 924 [599, 1845] |

- **Same lab vs different lab, plain answers:**
  - same lab: Opus–Sonnet 81.2%, Sol–Luna 78.7%;
  - different labs: Sonnet–Sol 80.2%, Opus–Sol 77.7%, Opus–Luna 75.8%, Sonnet–Luna 77.8%.
  
  Same-lab pairs are not clearly closer than cross-lab pairs. The gap is between copies and everyone else.

## Critique
- **Copy agreement is estimated from the same 8 samples** that set each model's choice rate. The formula assumes independent draws. It does not test two separately run instances in different contexts, and context effects are listed as an open question.
- **Four models, 150 questions, one prompt format, default sampling.** Temperature could not be set. Sonnet sometimes refused or waffled, so some questions have fewer than 8 answers.
- **The key-rate and fingerprint numbers are asymptotic extrapolations.** They assume independent disagreements and a known error bound. No protocol was run end to end, as the author says.
- **The adversary is weak.** Eve is another frontier model answering or guessing plainly. An adversary who can query the same model, or fine-tune a close copy, breaks the scheme, as the post states ("if adversaries can't query the same model").
- **No coordination task.** The models are not trying to agree. This measures spontaneous agreement, which is a lower bound on what deliberate coordination might reach.

## Relevance
- **Copies vs different models (OQ4), partly.** This is clean, interval-backed evidence that copies share idiosyncratic choices that other models do not: 85–97% against at most 81%, on content-free questions. It is the closest thing found to a direct kinship measurement on arbitrary choices. Coded partly, not answers: it measures incidental agreement in text, not coordination, and has only four models. One finding matters for the follow-up's design. Being in the same lab did not add agreement beyond what models from different labs share; only being an exact copy did. If that holds, "kinship" at the level of family may be weak and the copy effect strong. This sits uneasily with `fantl2026` (in this folder), where agents from the same lab, on different models, converged on research projects far more than agents from different labs. The tasks differ (arbitrary preferences vs choosing a research project), and both studies use the same two labs, so neither settles it.
- **Shared parameters (OQ1), partly.** Shared weights give correlated arbitrary preferences without any instruction to coordinate. That is the raw material of a Schelling wink. The post shows it is measurable and that a few divisive items carry most of it.
- **Monitor decorrelation check (OQ2), partly.** The fingerprint test is a cheap way to check whether a monitor is the same model as the writer, or has drifted towards it: 121–1057 questions at 10⁻⁶ false-accept rate here. It cannot show that two *different* models will not coordinate, because cross-model agreement is still around 80%.
- **For A.** Preferences of this kind are content choices. In code they would show up as choices between equivalent solutions, which A's surface rewrite does not touch (OQ5). The post itself says nothing about code or monitoring.
