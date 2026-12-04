# Investigating the Ability of LLMs to Recognize Their Own Writing
Christopher Ackerman, Nina Panickssery (2024-07-30), LessWrong / Alignment Forum post; an interim SPAR progress report. https://www.lesswrong.com/posts/ADrTuuus6JsQr5CSi/investigating-the-ability-of-llms-to-recognize-their-own. Source: [ackerman2024-llm-self-recognition-writing.html](../papers/ackerman2024-llm-self-recognition-writing.html)

## Summary
A follow-up to `panickssery2024`. The question is whether a model's self-recognition comes from knowing its own style, or from shallow cues such as length, "Sure," or formatting. The model tested is Llama3-8b, chat and base versions. Datasets:
- Summarisation: CNN, XSUM, and Dolly (1,188 items);
- Continuation: the SAD situational-awareness texts;
- 1,000 texts each, except Dolly.

Other texts come from humans, GPT-3.5, GPT-4, Claude 2, Claude 3.5 Sonnet and Llama 2 (7B, 13B). There are two formats: paired ("which did you write?") and individual ("did you write this?").

Main findings:
- **Length is a strong cue.** The chat model's texts are longer than the human ones in three of four datasets, and it uses that. Trimming all texts to a fixed length "destroys or severely degrades" its ability to tell itself from other AI models. It can still tell itself from humans, at a lower rate.
- **Recognition after controls.** After length control, the chat model tells its own text from human text at about 66–73% in the paired format and 58–83% in the individual format (chance 50%).
- **The base model fails.** The authors infer that recognition comes from post-training exposure to the model's own outputs.
- **Perplexity is not used.** Correlations between choice and relative perplexity are at most 0.16 and inconsistent.
- **No articulate introspection.** Asked to explain its choice, the model confabulates the same reasons for "yes" and for "no".
- **Possible human-vs-AI cue.** Claude 3.5 Sonnet, which has never seen Llama3's outputs, can also tell Llama3-chat text from human text above chance. So some "self-recognition" may only be "AI vs human" detection.

## Key numbers
- **Paired, length-controlled, vs humans:** about 66–73% across datasets (Summary).
- **Individual, vs humans:** 58–83% (Summary).
- **Vs other AI models after length normalisation:** destroyed or severely degraded, except against the base model's often degenerate text (Figure 3; exact values only in the figure).
- **Perplexity–choice correlation:** at most 0.16, inconsistent and often of the wrong sign (Figure 5).
- **Scale:** 1,000 texts per dataset (1,188 for Dolly); one model tested as evaluator.

## Critique
- **Interim report, one small model.** Only Llama3-8b is tested as the evaluator. Most numbers are only in figures, with no confidence intervals.
- **Human vs AI is the easy case.** The robust result is self vs human. Self vs other model, the case that matters for kinship, mostly disappears after one simple control.
- **The Sonnet control cuts both ways.** A model with no exposure to Llama3 detects Llama3 text about as well on two datasets. So undetected tells cannot be ruled out, as the authors admit.
- **The causal story is inferred** from the base vs chat contrast, which also differs in output consistency. The authors test that alternative only partly.

## Relevance
- **A simple normaliser removed model-vs-model self-recognition (OQ6, partly).** Trimming all texts to the same length, a fixed rule with no model, removed most of Llama3-8b's ability to tell itself from other LLMs. This is the text analogue of what A hopes for in code: shallow form carries much of the "this is mine" signal. But the setting is text, the evaluator is small and not colluding, and recognition against humans survived. It is evidence that some recognition is shallow and removable, not that all of it is.
- **Copies vs other models (OQ4), partly.** After controls, Llama3-8b recognises itself against humans but barely against other models. That is weak evidence that, for small models, recognition is mainly "AI-like vs human-like", not "me vs kin". It contrasts with `morgan-s2026-untrusted-monitoring-extra-bits` (AUROC 0.996 after SFT in code, barely moved by a minifier). The difference may be fine-tuning, model size or domain; neither study separates these.
- **Shared parameters (OQ1), partly.** The base model, with the same pretraining but without post-training on its own outputs, does not recognise itself. If this holds, kinship in the sense of shared base weights alone is not enough for passive recognition; shared post-training matters.
- **For honeypots.** If a monitor recognises "AI-written" more than "written by me", then honeypots written by another AI (as in Gardner-Challis et al.) are harder to tell apart than human-written ones. That supports making honeypots with a model, not by hand.
