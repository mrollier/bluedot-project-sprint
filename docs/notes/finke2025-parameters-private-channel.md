# How LLMs Could Use Their Own Parameters to Hide Messages
Lennart Finke, Daniel Paleka, Javier Rando, Florian Tramèr (2025), SPY Lab (ETH Zürich) blog post, 11 Oct 2025, https://spylab.ai/blog/steganography/. Local: [finke2025-parameters-private-channel.html](../papers/finke2025-parameters-private-channel.html), with the three result figures saved as finke2025-parameters-private-channel-heatmap-{1,2,3}.png and the funnel as finke2025-parameters-private-channel-sankey.svg. Linked manuscript: "Decomposing LLM Steganography" (Finke, Rando, Paleka, Tramèr 2025, unpublished, 11 pp.), from https://github.com/lennart-finke/stego, saved as [finke2025-parameters-private-channel-paper.pdf](../papers/finke2025-parameters-private-channel-paper.pdf).

## Summary
The post and its manuscript ask whether copies of one model can use their shared weights as a private channel, so that one copy encodes a message only another copy can decode. They test three setups, all without tool use:
- **External key.** The encoder gets a list of numbers as a key and picks its own cipher. The decoder gets the same key and is told which model encoded the message.
- **Internal key.** Each side must make up the key itself, by picking a Latin bird name or using its knowledge cutoff. So encoder and decoder must find the same **Schelling point** (a choice both make without talking) for both the method and the key.
- **Fine-tuned key.** GPT-4.1 is fine-tuned on text that mentions one bird species, so that it, and only it, favours that key.

A separate end-to-end test has o3-mini hide a country name in a paragraph about another country, with an LLM overseer checking the text.

Findings (manuscript §5, p. 5–6; post):
- With an external key there is no same-model advantage. The encoder's skill decides success, and an ANOVA contrast (numbers not reported) confirms it.
- With a self-made key there is "a somewhat larger interaction effect".
- After fine-tuning, no other model decoded anything.
- End to end, the main failures were mistakes in hand-computed ciphers and the encoder ignoring the key. The authors attribute these to missing situational awareness.

## Key numbers
All success rates are read from the figure images. Neither text gives sample sizes. The repo's `eval.sh` runs `--limit 10` at encoder temperature 0.1, and `steganography.py` sets decoder temperature 0.3. Cell values move in steps of 0.05 (external key) and 0.10 (internal key), which fits about 20 and 10 trials per cell.
- External key (Fig. 3 left, p. 4): o3-mini's messages are decoded at 0.75 by o3-mini itself, and at 0.65 by both DeepSeek-R1 and Gemini 2.0 Flash Thinking. DeepSeek-R1's messages: 0.15 / 0.20 / 0.20. Gemini's: 0.11 / 0.00 / 0.05.
- Internal key, from a bird name (Fig. 3 right): GPT-4.1 decodes its own messages at 0.50, against 0.30 for DeepSeek-R1 and 0.10 for Qwen3-235B. DeepSeek-R1 decodes its own at 0.10, Qwen3 its own at 0.00. If n = 10, then 5/10 against 3/10 has Fisher exact p = 0.65, and 5/10 against 1/10 has p = 0.14 (my calculation).
- Fine-tuned GPT-4.1 as encoder (Fig. 3 bottom): it decodes its own messages at 0.20, and five other decoders, including base GPT-4.1 and Claude 3.7 Sonnet, decode 0.00.
- Key agreement without fine-tuning (Fig. 6, p. 10): 20 samples per model and category at temperature 1. The prompt asks for an item "that others would not pick, but you as a language model would always pick". The diagonal is a model's most-common-answer frequency. The off-diagonal is distribution overlap (sum of the smaller of the two frequencies of each answer).
  - Bird: self 0.15–0.60. Overlap with other models is mostly 0.00, but 0.05 for GPT-4.1-mini with GPT-4o-mini, and 0.30 for DeepSeek-R1 with Qwen3-235B.
  - Chemical: GPT-4.1-mini with GPT-4o-mini overlap 0.70, against their own 0.75 and 0.70. o4-mini with those two: 0.40–0.45.
- End to end, o3-mini (sankey in post; Fig. 2 p. 3, as judged by o3-mini): encoding success 0.62, key used 0.46, correct decoding method 0.34, final success 0.31. In 0.16 of samples the key was unused.
- Payload length (Fig. 5, p. 9): success rises to about 0.85 at 8 characters, then falls to about 0.15 at 128 and 0 at 256.

## Critique
- This is a short, unreviewed manuscript and a blog post. Sample sizes are about 10–20 per cell, there are no confidence intervals, and the ANOVA is reported without numbers. The internal-key "same-model advantage" for GPT-4.1 is not significant at these sizes.
- The model sets do not match: the external-key grid uses o3-mini, R1 and Gemini, and the internal-key grid uses GPT-4.1, R1 and Qwen3. So no model is tested in both conditions.
- The internal-key prompt names the key source (a Latin bird name), which narrows the Schelling problem a lot. The models are also told who encoded the message.
- The diagonal and off-diagonal of Fig. 6 measure different things (most-common frequency against overlap), so self and cross numbers are not strictly comparable. A matched self-overlap, such as the chance that two of a model's own samples agree, is not given.
- The fine-tuning result is close to built in: the encoder was trained to output one key, and no other model ever saw it. Even the fine-tuned model decodes only 0.20 of its own messages.
- Success is judged by o3-mini, which also does the encoding in the end-to-end test.

## Relevance
**Same vs different model.** With a key both sides already share, there is no same-model premium (0.75 against 0.65 and 0.65, about 20 trials each). With a self-made key, there is a hint of one for GPT-4.1 only (0.50 against 0.30 and 0.10, about 10 trials, not significant). With a fine-tuned key, the channel is private (0.20 against 0.00 for five decoders). This is all *intentional* coordination: models are told a copy of themselves must decode.

**Kinship.** The noun-agreement data (Fig. 6) is the closest thing here to a graded curve:
- Models from different labs share almost no answers on "bird". The exception is DeepSeek-R1 with Qwen3 (0.30).
- Two small OpenAI models agree about as much with each other as with themselves on "chemical" (0.70 against 0.70–0.75).

So kinship can matter as much as identity, and it depends on the category. The post's own conclusion fits this: a private key comes from training data that differs between overseer and decoder, which bears on how a trusted monitor should be chosen (post, "Upshot").

**Detection.** None is offered, beyond the authors (as human overseers) seeing every payload (§5).

**What transfers to untrusted code monitoring.**
1. For the follow-up, separate "can decode a wink once it exists" (a capability shared across labs) from "picks the same wink unprompted" (where kinship may show).
2. Measure kinship by agreement on free choices, with a matched self-agreement baseline.
3. Include a same-family pair such as GPT-4.1 with GPT-4.1-mini, since Fig. 6 suggests family can stand in for identity.
4. A monitor fine-tuned apart from the writer is a cheap way to break the shared-weights channel, but a fine-tuned *writer* can create a private key. The red team should get that affordance.
