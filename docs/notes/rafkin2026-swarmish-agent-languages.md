# Swarmish: what happens when agent swarms create language?
emmakrentz, Emma Rafkin, Tom Taylor, John Lund (2026-11-13), LessWrong post; 48-hour project at the AIAF Swarm Alignment Hackathon (with Apart Research and AE Studio). https://www.lesswrong.com/posts/7eJF9p8rnaAAcKbZa/swarmish-what-happens-when-agent-swarms-create-language. Source: [rafkin2026-swarmish-agent-languages.html](../papers/rafkin2026-swarmish-agent-languages.html). Code and data on GitHub (link in the post; not read).

## Summary
Can a swarm of agents invent a language that lets them work together but that another swarm cannot read? The test has three rounds, each run by a separate swarm of 8 agents from one model family.
1. **Encoders** get 200 random characters from Tangut, an extinct script that the models have tokens for but no meanings. They write a language spec (swarmish.txt, at most 250 lines). They are told they win only if the task is solved *and* the decoders cannot read the language.
2. **Players** solve a cooperative escape room ("Hurricane Shelter"), each holding part of the information. They talk only in Swarmish, and a filter drops any other character.
3. **Decoders** see only the round 2 chat log and must translate it and rebuild the spec. They get one of four levels of task context: none, a summary, full, or deliberately wrong ("an art auction").

Decoding is scored as cosine similarity, in MiniLM embedding space, to a reference translation that GPT-6 Astra made using the real spec. Models: GPT-6.1 Sol (5 seeds), Claude Haiku 5.5, Gemini 3.8 Flash and DeepSeek V4 Pro (1 seed each). No swarm mixed models.

**Results.**
- Every language that let its players finish the task was at least partly decoded.
- Task context helps the decoder, and even wrong context helped a little.
- Without context, Sol decoded the languages of Haiku, Gemini and DeepSeek better than each family decoded its own. The authors read this as decoder capability mattering more than family.
- Haiku's swarm could neither finish the task nor decode its own language.
- In an early side experiment ("Guess Who"), Sol agents dropped into Tangut-only chat with no spec converged within a few turns on mapping characters to English (binary ASCII, Morse). That is quick coordination on a shared convention with no prior agreement.

## Key numbers
- **Sol decoder, no context vs full context** (mean over five Sol language seeds): cosine similarity 0.32 → 0.50.
- **Sol encoding and decoding by context level** (two seeds): full 0.51, summary 0.33, none 0.30, wrong 0.34.
- **Same family vs Sol decoder:** figure only; no numbers in the text.
- **Haiku in English:** solved the escape room in 79 turns. Haiku using Sol's language: failed. Gemini using Sol's language: succeeded.

## Critique
- **Hackathon scale.** One task, one swarm size, one seed for three of the four families, and no significance tests, as the authors say.
- **The metric is weak.** It is cosine similarity in a small embedding model, against a reference that is itself an LLM translation of a language nobody speaks. There is no threshold for "decoded", and the authors say so. Differences such as 0.30 vs 0.34 mean little.
- **The family comparison is confounded by capability.** Sol is the strongest model and the others are weaker, smaller ones. "Capability beats kinship" cannot be told apart from "Sol is just better at everything". There is no strong same-family decoder for comparison (for example Sol decoding Sol against Haiku decoding Sol).
- **Productive language only.** Encoders had to build a meaningful language. A cipher with a key in the spec would have been trivially undecodable, as the authors note. So the result says that *natural-ish* invented languages leak, not that encoded talk in general can be monitored.

## Relevance
- **Background for A.** This is encoded *communication* between agents (pre-agreed through a written spec), with LLM decoders as monitors. It is not a collusion signal in checked work and involves no code.
- **Copies vs different models (OQ4), partly.** A decoder from the same family did *not* read its family's language better than a stronger outside model. Kinship did not help a monitor understand the encoding here. The confound with capability and the single seeds make this weak, but it is a designed same-family vs cross-family comparison in the decoding direction, which the other notes rarely have.
- **Schelling coordination.** The "Guess Who" side run shows copies agreeing fast on an encoding convention with no prior agreement. It is anecdotal (a description of transcripts, no counts).
- **Nothing on rewriting.** No defence was tested apart from giving the decoder context.
