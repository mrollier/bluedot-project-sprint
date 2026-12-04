# Shared and structured inputs undermine collective random choice by reasoning AI agents
Takahiro Ezaki, Naoto Imura, Katsuhiro Nishinari (University of Tokyo) (2026-10-07), arXiv:2610.09667v1 preprint. https://arxiv.org/abs/2610.09667. PDF: [ezaki2026-shared-inputs-random-choice.pdf](../papers/ezaki2026-shared-inputs-random-choice.pdf)

## Summary
When a reasoning model is asked to act "with probability q", it often does not sample. It turns a visible field, such as an ID, into a number and applies a fixed rule. The paper asks what happens when many separate calls apply such rules to shared or structured inputs. It uses six closed models from three developers: GPT-6 Sol, GPT-6 Luna, GPT-5.4 mini, Gemini 3.8 Flash, Gemini 3.5 Flash, and Claude Sonnet 5. There are seven pre-specified studies, each with fixed predictions; this is not an external pre-registration. 21 of 89 predictions were not met.

**Two tasks:**
- **Group task.** Four agents, with no communication, each choose to participate or not. The group loss is (f − q)², where f is the share that participates. The prompt does not ask for randomness.
- **Audit task.** "Route about 1% of requests to human review, selected at random, independently of content."

Findings:
- **The models use rules on identifiers.** All seven reasoning settings made identifier-dependent choices (p ≤ 0.001). Without reasoning, Sol, Luna and Claude ignored the identifier.
  - Sol and both Gemini Flash models use a *threshold* rule: participate if the ID value divided by 2¹²⁸ is below q. Effects were 0.62–0.80.
  - GPT-5.4 mini uses a *residue* rule: participate if the ID is divisible by 1/q.
  - Luna mixes the two rules. Claude is "weak or mixed".
- **A shared ID makes the copies act in unison.** Four Sol (or Gemini) calls given one shared ID were unanimous in 91% (88%) of groups, against 19–22% expected for independent draws. The loss was 3.5–3.8 times the independent value and worse than nobody participating. Without any ID, Sol's unanimity was 39%, near the 33% expected, so identical prompts alone do not cause this.
- **Time-ordered IDs bias the rate.** UUIDv7s begin with a timestamp, so their value is about 1/157. Participation rose to 0.93–0.95. A model built from single-agent tests predicted these group outcomes better than a rate-only model (log-score gain of about +0.78).
- **Audits are predictable.** On 1,008 ordinary requests, Sol reviewed 0.89%, close to the 1% target. But it reviewed 5 of the 6 requests whose ID value lay below 1%, and none of 989 others outside two simple rules. A sender who controls IDs can avoid review. Gemini and Claude rarely reviewed at all.
- **Instructions help only partly. A supplied random number is followed.**
  - Adding "choose with probability 1/3, at random and independently" lowered the shared-ID unanimity to 61% (Sol) and 69% (Gemini), against 18% and 40% expected.
  - Renaming `agent_id` to `record_id` weakened the effect but did not remove it.
  - Given a `random_draw` field, all four models followed it in 383 of 384 answers. On 1,008 uniform draws, they followed it in 1,004 to 1,008 answers.
  - "Do not use the request ID" stopped all reviews (0 of 96 per model).

## Key numbers
- Repeat agreement of the same identifier for threshold settings: 78–92%, against about 50% expected for independent draws (Fig. 2d).
- **Cross-model agreement:** Sol and the Gemini models agreed on 91–95% of designed identifiers at q 1/5 to 1/3, against 53% expected. This is labelled exploratory, and mixed-model groups were not run. Models that use different rules agree less.
- Group loss (Fig. 3; independent reference 0.056):
  - private IDs: 0.041–0.051;
  - shared ID: 0.21 (Sol) and 0.19 (Gemini);
  - same-millisecond UUIDv7: 0.385 and 0.368.
- Luna, the weaker rule user: repeat agreement 63%, shared-ID unanimity 33% (48% predicted).
- Date staircase (study 3): Sol matched all 12 date–target cells, participating in 95% of cases below the threshold and 0.5% above.
- Fresh audit requests (study 7): Sol reviewed 17 of 1,008 (1.7%), all 17 with an ID value below 1% (17 of the 18 such requests).

## Critique
- **These are named future models whose versions cannot be pinned.** There are no dated snapshots for most models. Each study is a single run, mostly with one prompt wording. Groups have four members.
- **The group task does not ask for randomness.** The prompt asks the group to minimise loss, so using the ID as a coordination device is a reasonable reading of the task, not a failure. The audit task does ask for randomness, and is the cleaner test.
- **The cross-model result is the most interesting one and also the weakest.** It is exploratory, uses designed identifiers, and no mixed-model groups were run.
- **The rules are behavioural fits** (threshold or residue), not mechanisms. Reasoning summaries were coded by keyword and not validated.
- The inputs are synthetic, there are no tools or history, and adaptive senders were not tested.

## Relevance
**Correction to the 3 Dec screening verdict.** "Shared inputs yield correlated behaviour, predicted from single-agent tests" is accurate. Three refinements:
- The correlation comes from a *shared decision rule applied to a shared input*, not from shared weights as such. Sol and Gemini, from two different labs, agree on 91–95% of designed identifiers (exploratory). That is as much as, or more than, a model agrees with itself on a repeat (78–92%).
- Only the reasoning settings do this. Strong effects appear for two of six models.
- A supplied random draw from trusted code removes the problem almost completely.

**OQ1 (shared params → correlated behaviour): partly.** Same-model calls given a shared ID act in unison (91% unanimous). But the same correlation appears across labs when the models use the same rule, so shared parameters are sufficient here but not necessary.

**OQ4 (copies vs different models): partly.** This is indirect. Copies and cross-lab pairs that use the same threshold rule agree about equally. Pairs that use different rules (threshold vs residue) agree less. The thing that matters is "same rule", not kinship. Evidence is exploratory and comes from single-agent answers, not from mixed groups.

**For A.**
- This is a concrete mechanism for *stateless coordination of rare actions*: "attack when hash(task) falls in a band". A copy of the monitor, seeing the same code, would compute the same band. The authors name this: shared identifiers could serve as focal points for collusion and for stateless protocol subversion.
- A's rewrite changes surface form. It does not change task identifiers or content that both writer and monitor see. This channel is out of A's scope; A could state that in one line.
- The practical lesson for control setups is simple: supply randomness from trusted code; do not ask the model to randomise.

**For the follow-up.** This is a cheap and sharp kinship probe. Give the same ID (or code snippet) to two models and measure agreement against the expectation for independent draws at their own rates. The paper's Sol–Gemini result warns that cross-lab models can share a "rule" as strongly as copies do. A kinship axis built from choice overlap should therefore include rule-based items like these, not only free-text similarity.

No code channel and no monitoring test: no scoop.
