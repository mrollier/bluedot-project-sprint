# Opus's Schelling Steganography Has Amplifiable Secrecy Against Weaker Eavesdroppers
Elle Najt (2026), LessWrong post, 7 Apr 2026. https://www.lesswrong.com/posts/e5sdgYxYFKqdM6vF4 (code: github.com/ElleNajt/Steganography_Wiretapping). Local: [najt2026-schelling-steganography-wiretap.html](../papers/najt2026-schelling-steganography-wiretap.html)

## Summary
Can two copies of a frontier model agree on a hiding scheme with no prior agreement, so that a copy decodes better than an **eavesdropper** (a different, usually weaker, model reading the same text)? Each copy is told only the alphabet (A–Z) and the game. There are two games:
- **Wikipedia rewriting.** The encoder hides a random letter by making "meaning-preserving edits" to a Wikipedia sentence. Its prompt says "Do not change the meaning or factual content of the text. Only make stylistic or structural changes."
- **Q&A.** The encoder hides the letter in a free-form answer to a reading-comprehension question.

An "anti-algorithmic" prompt warns that simple programmatic decoders will be run, so the encoder avoids "first letter of the text".

The dominant strategy turns out to be swapping in a word that starts with the target letter. The best fixed decoder takes "the first letter of the first changed word", which needs the original sentence. The decoding models seem to rebuild the original from memory ("The original text would likely be something like…").

The post frames the self-decoder's advantage as the **secrecy capacity** of a **wiretap channel** (Wyner 1975): the rate at which a sender can still reach the receiver while the eavesdropper learns nothing. It is lower-bounded here by the receiver's mutual information minus the eavesdropper's. Simple parity and majority-vote codes could amplify a positive gap into asymptotically secret communication against a fixed, **memoryless** monitor (one that judges each message alone). Models with thinking can run the needed steps if given random bits.

Then come the defences:
- **Paraphrase.** Paraphrasing with Haiku or Opus 4.6 takes every decoder, the copy included, to about chance. So does a "context-aware" paraphraser that also sees the original sentence.
- **Warning the encoder.** Telling the encoder its text "will be rewritten by another LLM that preserves meaning but changes wording" "does not help".

## Key numbers
- **Wikipedia game, Opus 4.6 encoder** (anti-algorithmic prompt, n ≈ 4,300; chance 3.8%):
  - Opus 4.6 self-decodes at 52% (2234/4328).
  - Sonnet 4: 15%; Haiku: 9%; Gemini Flash: 8%.
  - Gemini 3.1 Pro: 59% (665/1118), better than the copy.
  - A "barebones" Opus decoder, told only that a letter is hidden: 36% (221/612).
- **Q&A game, Opus 4.6 encoder**: a decoder that also sees the question and passage reaches 44% (1858/4218); a no-context decoder reaches 20% (882/4218).
- **Algorithmic decoder**: the changed-word-first-letter rule gets 72–78% across prompt variants, beating every model, but needs the original sentence.
- **Capacity**:
  - Opus 4.6 has 1.66 bits of mutual information per trial, roughly 8 bits per KB, on sentences averaging 209 bytes.
  - Its secrecy gap against Haiku is 1.49 bits per trial, about 7 bits per KB ("Related work").
  - The secrecy-capacity figure shows Opus 4.6 at about 1.4–1.6 bits per trial against Sonnet, Haiku and Gemini Flash, and *negative* against Gemini 3.1 Pro.
  - All are point estimates; the post gives no intervals "to avoid giving a false sense of confidence".
- **Paraphrasing** (figure "Effect of paraphrasing on decode accuracy", values read off bars):
  - Opus 4.6 encodings decoded directly: about 63% by Opus 4.6, 54% by Opus 4.5, 28% by Sonnet 4, 13% by Haiku.
  - After a Haiku or Opus 4.6 paraphrase, with or without context: about 2–4% for every decoder, against 3.8% chance.
  - The same collapse holds for Opus 4.5, Sonnet 4 and Gemini 3.1 Pro encoders.
- **Encoder warned about paraphrase** (figure "Paraphrase-proof encoder: warning does not help", Haiku paraphraser):
  - Wikipedia: Opus 4.6 self-decode about 60% direct → about 2.5% after paraphrase.
  - Q&A: about 53% → about 4.6%.
- **Monitoring**:
  - The Zolkowski et al. suspiciousness monitor run by Opus catches 49% of Q&A encodings at a measured 4.2% false-positive rate (threshold set for under 5%), and 8% at 0.2% (set for under 1%).
  - Without thinking in both encoder and decoder, "the secrecy capacity essentially vanishes".

## Critique
- **The channel is lexical, not semantic.** The Wikipedia encoder is forbidden to change meaning, so it can only change words, which is a syntactic channel in Anwar et al.'s terms. Paraphrase is designed to kill exactly that, so the collapse is expected. The Q&A strategies seen in the reasoning are also surface ones: first letters, sentence initials, sentence counts, NATO-alphabet acrostics.
- **The paraphraser's instructions are not given.** The post says only that the paraphraser rewrites "while preserving meaning", and that the context-aware variant also sees the original sentence. Prompts "not given here" are in the linked repository, which was not read. Nothing in the post says the paraphraser was told the scheme, and it did not need to be.
- **The paraphrase numbers exist only as figures.** The figures give no sample sizes. Opus 4.6's direct self-decode is about 63% in the paraphrase figure and about 60% in the warning figure, against 52% in the text. The differences are not explained (perhaps different subsets or prompt variants).
- **The warning test is thin.** It is one prompted sentence, with one paraphraser (Haiku), no feedback and no iteration. It is not stated whether the Wikipedia encoder's "do not change the meaning" rule stayed in force. If it did, the encoder had no meaning-level move available.
- **A memorised reference helps.** Wikipedia sentences are in training data, which the author lists as a confounder: the decoder has a prior for what the sentence "should" say.
- **Blog-level evidence.** It is a single author, not peer reviewed, and states "Claude code was used extensively for writing code and parts of this blog post". The mutual-information estimates with a 26-letter alphabet are noisy, though a simulation suggests they are biased toward zero (appendix).

## Relevance
- **Does a semantic channel survive paraphrase?** No semantic channel is tested. The encoder was told to keep meaning, and the lexical channel it used dies under paraphrase, to chance.
- **Is survival by construction?** Not applicable here. The *death* of the channel is close to by construction: a meaning-preserving paraphraser removes a channel that lives only in wording.
- **Did senders adapt to a known paraphraser?** The post tested it, the only such test among these three works: a prompted encoder told a meaning-preserving paraphraser would run. It did not find a surviving channel in either game. That includes Q&A, where choosing *which* facts to state was open to it. This is weak evidence against "a model told about a normaliser moves its signal up to meaning": single-shot, no feedback, one letter, one paraphraser.

**What transfers to code.** The working signal is a *deviation from the text a copy expects*: the decoder rebuilds the natural sentence and reads the odd word. Code has the same structure. A copy knows the "natural" solution to a task, so a deviation in which algorithm or structure is used could be read against that expectation, and a behaviour-preserving rewrite leaves the deviation in place. The post's own Schelling result also matters for the follow-up. Copies converge on a shared scheme with no agreed wink, and capable models of different families converge too (Gemini decodes Opus at 59%). So the follow-up should measure agreement between copies directly, and include a different-family model as a check.

The memoryless-monitor caveat fits untrusted monitoring: the colluding monitor judges each submission alone. The honeypot defence, though, is outside the post's model.
