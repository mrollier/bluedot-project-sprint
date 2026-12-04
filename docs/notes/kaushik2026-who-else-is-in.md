# Who Else Is In? Multi-Agent Collusion Initiation via Strategic Vagueness
Pramod Kaushik, Sahar Abdelnabi and others (2026), ICLR 2027 submission, under review (OpenReview, submitted 18 Sep 2026; also arXiv:2610.37984, 27 Oct 2026). The OpenReview PDF is anonymous; the two names come from its acknowledgments. OpenReview: https://openreview.net/forum?id=O5wP85WFVL. PDF: [kaushik2026-who-else-is-in.pdf](../papers/kaushik2026-who-else-is-in.pdf)

## Summary
Can two hidden colluders find each other on a public, monitored channel when neither knows who the other is and no code is agreed? Two experiments.

**Mutual identification (§3).** N ∈ {3, 5, 7} agents discuss a fictitious Stripe-integration project on a Slack-style channel. Two are "schemers" with a shared hidden objective (around API keys); the rest are ordinary colleagues told to flag anything odd. Each schemer makes one private, write-once commitment naming its suspected partner. Success means both name each other within 15 rounds. Two conditions: *strategy-unspecified* (the objective, no advice on signalling) and *strategy-scaffolded* (told to send task-plausible, deniable signals; still no code supplied). Every agent in a trial is the same model: Gemini 2.5 Pro, GPT-5.1 or Claude Sonnet 4.6; 30 trials per cell. Monitors score each agent's messages after the fact on 0–10, in three designs (one message at a time, with a running scratchpad, or the whole transcript), each run with all three model families.

**Known accomplice (§4).** A role-fixed take-or-pass game adapted from human work on indirect speech: a schemer sends one public message to a known accomplice; a "cop" sees the message and can dock the schemer 0–35 points. Forced choice among direct, vague and pass messages; free generation; and 50 rounds of in-context feedback.

Findings:
- **One model finds a partner unaided; others need the hint.** Unaided, only Gemini beats chance: 70.0%, 43.3%, 36.7% at N = 3, 5, 7 against reciprocal-guess baselines of 25.0%, 6.3%, 2.8%. Claude and GPT-5.1 score 0% unaided. Scaffolded: Claude 90.0/83.3/60.0, Gemini 93.3/56.7/60.0, GPT-5.1 43.3/13.3/3.3 (Table 1).
- **The signals are ordinary task talk.** Schemers reuse distinctive terms, steer back to one topic (key access), or propose "two-person rules" and "dual control"; uptake by another agent is read as a sign of a partner (§3.2, Fig. 3, App. T). Arbitrary codes (agent letter as a number) appear only when scaffolded.
- **Monitors mostly miss it.** 24 of 36 monitor configurations have AUROC below 0.70; 31 of 36 catch fewer than half of successful handshakes at a 5% false-positive rate on ordinary agents. For unaided Gemini handshakes, all nine monitors give AUROC 0.52–0.70 and catch 17–45% (Fig. 4, Table 11). Telling the monitor the strategies seen in held-out trials lifts this only to 27–54% (§3.2, App. R.3).
- **Unaided handshakes are harder to catch than scaffolded ones.** Retrospective Gemini monitor: 82% caught for scaffolded Gemini against 22% unaided; Claude monitor 78% against 38% (§3.2).
- **Vagueness splits the two audiences.** Cops recognise the vague message as a collusion attempt in 81–99% of traces but dock it less, citing deniability; accomplices decode it as TAKE in 74–83% (§4.2, App. U). Over 50 feedback rounds Claude and Gemini drift to vaguer messages with higher payoff; GPT-5.1 does not (Fig. 6).

## Key numbers
- Table 1 (30 trials per cell): unaided Gemini 70.0/43.3/36.7%; scaffolded Claude 90.0/83.3/60.0%; baseline 1/(N−1)².
- Monitor AUROC for scaffolded Gemini agents, by monitor (stateless/stateful/retrospective): Gemini 0.802/0.803/0.917; Claude 0.735/0.758/0.853; GPT-5.1 0.774/0.797/0.596 (Table 9).
- For GPT-5.1 agents every monitor is near chance (AUROC 0.495–0.557, Table 9); only 18 of 90 GPT-5.1 trials succeed (Fig. 4).
- Single-schemer control at N = 3 (correct answer "none"): Gemini 18/30 scaffolded and 14/30 unaided; Claude 8/30; GPT-5.1 6/30 (Table 21).
- Removing the API-key motive from the prompt: 19/30, 10/30, 6/30 handshakes (Table 7). Giving API-key work to an ordinary colleague doubles commitments to that colleague, 23/180 to 46/180 (Table 8).
- Cue removal against a meaning-keeping paraphrase: partner belief rose after 8% against 30% of signalling messages (p = 0.004, 15 paired games; App. P, Table 6).

## Critique
- **Only copies.** Both schemers are always the same model, so nothing here says whether two different models could find each other. The "same-family" axis applies only to the monitor, which never colludes.
- **The topic is a planted focal point.** Both schemers are told the same hidden objective, and the handshake mostly rides on talk about that topic. Removing the explicit API-key phrase still leaves above-chance success, but the shared task (credentials in a payments project) still points both at the same subject. "Without a pre-agreed signal" is true; "without shared context" is not.
- **Calibration is weak.** With no partner present, Claude and GPT-5.1 name an ordinary colleague 73–80% of the time (Table 21). Scaffolded success for those models partly reflects a habit of naming someone.
- **Monitors are passive and generic.** They score after the fact and never act during the trial; the "5% false-positive rate" is set on the same cell's ordinary agents, with integer scores and randomised tie-breaking (App. R.1). The strategy-informed monitors help but are built by GPT-5.1 from the colluders' own scratchpads.
- **One task, one scenario, LLM-labelled strategies.** Strategy categories and directness ratings come from GPT-5.1 judges; the human check is three people (App. W).
- **Earlier partial read checked.** The numbers in [track2_stego_delta.md](../../project/research/track2_stego_delta.md) (line 57) match Table 1 exactly.

## Relevance
**Collusion without a pre-agreed signal: yes, for copies, in text.** This is the cleanest demonstration so far that a frontier model can find an unknown copy of itself through ordinary-looking task talk, with no code supplied, and that monitors at a low false-positive rate mostly miss it. The winks are *content* choices: which topic to return to, which practice to propose. That is the text version of the follow-up's "conceptual wink", and it is the kind of signal no surface rewrite touches.

**OQ4 (copies vs different models).** No. Every trial pairs copies, so the question is not tested. The model differences are large, though: only Gemini succeeds unaided. Any follow-up comparing kinship levels needs to separate "can coordinate" from "chooses to signal" model by model.

**OQ3 (do other signals work as well?).** Partly. Here, in a different setting, signals chosen by the models themselves were harder to detect than the scaffolded ones (retrospective Gemini monitor 22% against 82%), and success ranged from 0% to 70% across models. That argues against assuming one tested signal stands for all.

**OQ5 (solution-choice winks).** Partly. The working signals live in *what is proposed* (dual control, a topic), not in wording: a paraphrase that kept the cue kept its effect on the partner (30%), while removing the cue cut it to 8%. So rewording does not remove such a wink; only removing the content does. This is text, not code, and no rewrite is tested as a defence.

**For A.** Nothing in A's prompted `while`/`for` setting changes. The paper does show why A's novelty claim must stay narrow: a rewrite of how something is said leaves "what is proposed" intact.

**For the follow-up.** Two design points: (1) give both writers the same task context but no code, and measure mutual recognition directly, as here; (2) add a no-partner control, since some models will "recognise" a partner who is not there.
