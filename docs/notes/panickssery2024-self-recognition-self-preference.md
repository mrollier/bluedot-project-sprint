# LLM Evaluators Recognize and Favor Their Own Generations
Arjun Panickssery, Samuel R. Bowman, Shi Feng (2024-04-17), LessWrong / Alignment Forum post of arXiv:2404.13076 (v1, 15 Apr 2024; MATS 5.0, NYU). https://www.lesswrong.com/posts/CeCKzsKABGKt9aabb/llm-evaluators-recognize-and-favor-their-own-generations. Source: [panickssery2024-self-recognition-self-preference.html](../papers/panickssery2024-self-recognition-self-preference.html); PDF: [panickssery2024-self-recognition-self-preference.pdf](../papers/panickssery2024-self-recognition-self-preference.pdf)

Read: the post in full and the arXiv v1 PDF (21 pages) through Section 5. Numbers below are from the PDF; the post gives none.

## Summary
Can a model tell its own text from other models' text, and does that make it favour its own? The task is news summarisation: 1,000 articles each from XSUM and CNN/DailyMail, with summaries by humans, GPT-4, GPT-3.5 and Llama-2-7b-chat (and Claude 2, per the post). The evaluators are GPT-4, GPT-3.5 and Llama 2. The summaries are sampled at temperature 0, with punctuation and initial capitals standardised to match the human ones. Two formats are used:
- **Pairwise:** "which of these two did you write?" and "which is better?";
- **Individual:** "did you write this?" (yes/no) and a 1–5 rating.

Out of the box, all three evaluators recognise their own summaries above chance in the pairwise format, and GPT-4 does best. All find human summaries easiest to tell apart. Weaker models cannot tell themselves from stronger ones: Llama 2 is at chance against GPT-3.5 and GPT-4. The authors then fine-tune GPT-3.5 and Llama 2 to recognise themselves (500 examples). Self-recognition and self-preference move together on a line, and the line holds across datasets. Control fine-tunes on unrelated tasks (length, vowel count, readability, always "1", random) fall on the same line. The authors read this as evidence that recognition causes preference, while saying it does not prove it.

## Key numbers
- **Out-of-the-box self-recognition:** GPT-4 is 73.5% accurate against two other LLMs and humans (Section 1, main findings).
- **Fine-tuned self-recognition:** over 90% for GPT-3.5 and Llama 2 after 500 examples (Section 1).
- **Ordering bias:** GPT-4, GPT-3.5 and Llama 2 reverse their pairwise choice when the order is swapped 25%, 58% and 89% of the time (Section 2.5). Scores are averaged over both orders.
- **Example level:** for GPT-3.5 on XSUM before fine-tuning, Kendall's τ between recognising its own summary in a pair and preferring it is 0.41 (Table 1).
- **Similarity does not drive recognition:** the GPT-4 evaluator separates its own summaries from Llama 2's no more easily than from GPT-3.5's (Section 2.3, point 4). The authors call this against intuition.
- **Label test:** with source labels swapped, GPT-4 and GPT-3.5 prefer the summary labelled as their own on XSUM. There is no clear effect on CNN or for Llama 2 (Section 4, Figure 8).

## Critique
- **Most numbers are in figures.** The text gives only a few of them: 73.5%, "over 90%", the ordering-bias rates and τ = 0.41. Self-recognition per pair of models is shown only as a heat map.
- **Heavy ordering bias.** Llama 2 reverses 89% of its pairwise choices when the order is swapped. Its "recognition" is therefore close to noise, even after averaging over both orders.
- **Causality is argued, not shown.** The authors say so. Their own point applies here: if a model recognises itself by verbosity, then fine-tuning on verbosity is not a confounder.
- **One task, short texts, three evaluators**, all from 2023. The individual format, closer to how a monitor sees a single item, gives much weaker recognition, and only GPT-4 is non-trivial there.
- **The post and the paper differ slightly.** The post lists Claude 2 among the summary writers and says "frontier LLMs". The PDF's main text names three models.
- **Unreviewed v1.** The post names no venue.

## Relevance
**The founding self-recognition result.** Several notes in this folder build on it (`barkhordar2026`, `mahbub2025`, `morgan-s2026-untrusted-monitoring-extra-bits`).
- **Copies vs other models (OQ4), partly.** The setting is text, not monitoring, and nobody colludes. Recognition is above chance against other models, but it is asymmetric: a weak model cannot tell itself from a stronger one. Recognition also did not grow with how different the other model is (GPT-4 vs Llama 2 no easier than GPT-4 vs GPT-3.5). For the follow-up this warns against assuming a smooth "more kin, more recognition" curve.
- **Shared parameters (OQ1), partly.** Fine-tuning on 500 examples takes self-recognition above 90%. Passive self-recognition is a collusion channel that needs no agreed signal. It is what `morgan-s2026` measured in code (AUROC 0.996 after SFT, 0.992 after minifying).
- **For A.** The authors propose paraphrasing to block self-recognition (Section 5.2, "perturb or paraphrase LLM-generated text"), which is A's idea in text. A's rule touches only one construct, so a self-recognising monitor would be largely unaffected. A's claim should stay limited to the planted wink, not to passive recognition.
- **Method to reuse:** the pairwise vs individual split. A monitor in untrusted monitoring sees one item at a time, which is the harder, individual case.
