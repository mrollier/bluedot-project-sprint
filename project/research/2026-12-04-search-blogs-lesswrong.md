# Blog sweep: LessWrong and the Alignment Forum, 1 Dec 2023 – 4 Dec 2026

Run 4 Dec 2026 by a Claude research agent. **Status: complete.** 13 new notes, each with a saved HTML source and a record in [2026-12-04-blogs-lesswrong-records.json](2026-12-04-blogs-lesswrong-records.json) (batch `blogs-2026-12-04`).

## Method

- Source: the LessWrong GraphQL API (`https://www.lesswrong.com/graphql`). The Alignment Forum shares the database, so AF posts appear in the same listings. Plain `curl`/`urllib` client with default headers, 2–3 s between requests.
- Tag ids found with `tags(input:{terms:{view:"tagBySlug", slug:...}})` and a full alphabetical tag list (1,021 tags) filtered by keyword.
- Posts per tag listed with `posts(input:{terms:{view:"new", filterSettings:{tags:[{tagId, filterMode:"Required"}]}, after, before}})`, in quarterly windows.
  - A first attempt with `view:"tagRelevance", limit:2000` returned untagged posts after the tagged ones (the tag only sorts); it was discarded.
- Supplement: a title scan of all posts in the window (`view:"new"`, 10-day windows), filtered by keywords, to catch untagged posts.
- Openings read through `post(_id){contents{plaintextDescription}}`. Every include, and every post whose opening left the decision open, was then read in full (`contents{html}`) before deciding. Notes were never written from an abstract. For Panickssery et al. the post has no numbers, so the arXiv PDF (2404.13076 v1) was read and saved as well.
- A post counts as already in the repo (REPO) when it has a note in `docs/papers/`, is the blog version of a noted paper, or was screened in a 3 Dec screening table. A post that is only cited (in a saved HTML source, a track file or the scoop watch) was screened again. Two posts the scoop watch had only keyword-scanned (Handshake, key agreement) got new notes.
- Deduplication against: every LessWrong/AF post id cited in `docs/papers/*`, `project/*.md` and `project/research/*.md` (93 ids), the four `2026-12-03-search-*.md` screening tables, `track1_scoop_watch.md`, and the note keys / saved sources in `docs/papers/`.

## Search log

| # | Date | Query | Listed in window |
|---|---|---|---|
| T1 | 4 Dec | tag AI Control (`F5gRQdEQHzi3tQ5Ay`) | 422 |
| T2 | 4 Dec | tag Untrusted Monitoring (`aahN8N35xGokCKd4g`) | 7 |
| T3 | 4 Dec | tag Steganography (`Sdwc5sDHK3GgLFys6`) | 1 |
| T4 | 4 Dec | tag Chain-of-Thought Alignment (`mZTuBntSdPeyLSrec`) | 119 |
| T5 | 4 Dec | tag Coordination / Cooperation (`chuP2QqQycjD8qakL`) | 140 |
| T6 | 4 Dec | tag Multi-Agent Safety (`5tDkkpDHwNrtWjJBx`) | 10 |
| T7 | 4 Dec | tag Schelling point (`EmxYufgSx9pMcPb7T`) | 0 |
| T8 | 4 Dec | tag Acausal Trade (`tgJoX7PGDDh2vJNqT`) | 26 |
| | | **unique across tags** | **691** |
| K1 | 4 Dec | all posts in the window (`view:"new"`, 10-day windows), title keyword filter, untagged only | 18,046 listed; 386 keyword hits (168 are ACX meetup announcements) |

No tag exists for collusion, encoded reasoning, paraphrasing or self-recognition (checked slugs: `collusion`, `ai-collusion`, `encoded-reasoning`, `chain-of-thought`, `self-recognition`, `schelling-points`, `focal-points`, and others).

## Counts (PRISMA-style)

| Stage | Count |
|---|---|
| Listed: posts under the eight tags (T1–T8), unique | 691 |
| Listed: all posts in the window, scanned by title (K1) | 18,046 (1,252 of them Alignment Forum posts) |
| Titles screened by hand: 691 tagged + 386 untagged keyword hits | 1,077 |
| Already in the repo at title stage, not reopened (14 with a note, 22 in a 3 Dec table) | 36 |
| Excluded on title (announcements, meetups, general essays, off-topic) | 968 |
| Openings read (48 tagged, 25 from the keyword hits) | 73 |
| Excluded after the opening or full text | 54 |
| Already in the repo after the opening (blog versions of noted papers) | 6 |
| Included | 13 |
| New notes written | 13 |

Per tag (listed in window): AI Control 422, Chain-of-Thought Alignment 119, Coordination / Cooperation 140, Acausal Trade 26, Multi-Agent Safety 10, Untrusted Monitoring 7, Steganography 1, Schelling point 0. Tags overlap; 691 unique.

## New notes

| Key | Relevance | OQ verdicts |
|---|---|---|
| [biddulph2024-five-ways-cot-faithfulness](../../docs/notes/biddulph2024-five-ways-cot-faithfulness.md) | related | OQ5 no, OQ6 no |
| [panickssery2024-self-recognition-self-preference](../../docs/notes/panickssery2024-self-recognition-self-preference.md) | related | OQ1 partly, OQ4 partly |
| [ackerman2024-llm-self-recognition-writing](../../docs/notes/ackerman2024-llm-self-recognition-writing.md) | related | OQ1, OQ4, OQ6 partly |
| [roger2025-distilling-paraphrases-scratchpad](../../docs/notes/roger2025-distilling-paraphrases-scratchpad.md) | related | OQ5, OQ6 partly |
| [bira2025-superrational-collusion](../../docs/notes/bira2025-superrational-collusion.md) | related | OQ1, OQ4 partly |
| [brachneufeld2025-self-coordinated-deception](../../docs/notes/brachneufeld2025-self-coordinated-deception.md) | background | OQ1 partly, OQ4 no |
| [bozoukov2025-subliminal-learning-paraphrasing](../../docs/notes/bozoukov2025-subliminal-learning-paraphrasing.md) | related | OQ1, OQ4, OQ6 partly |
| [gusev2026-self-fulfilling-misalignment-collusion](../../docs/notes/gusev2026-self-fulfilling-misalignment-collusion.md) | background | OQ1 partly, OQ4 no |
| [star2vec2026-handshake-emergent-collusion-probe](../../docs/notes/star2vec2026-handshake-emergent-collusion-probe.md) | background | OQ4 no |
| [ritch2026-copies-secret-key-agreement](../../docs/notes/ritch2026-copies-secret-key-agreement.md) | related | OQ1, OQ2, OQ4 partly; OQ5 no |
| [rafkin2026-swarmish-agent-languages](../../docs/notes/rafkin2026-swarmish-agent-languages.md) | background | OQ4 partly |
| [fantl2026-research-agents-crowd-projects](../../docs/notes/fantl2026-research-agents-crowd-projects.md) | related | OQ1, OQ2, OQ4 partly |
| [gargiulo2026-sandboxed-agents-side-channels](../../docs/notes/gargiulo2026-sandboxed-agents-side-channels.md) | background | OQ4 no |

No post in the window gives designed evidence ("answers") on any of OQ1–OQ6. No post tests a deterministic rewrite of code, and none measures collusion in code between different models.

## Problems

- One network outage during the tag listing (`Errno 51`). The script was rerun with retries and per-tag caching.
- No refusals or rate limits from the API. GreaterWrong was not needed.
- A first tag listing used the wrong view (see Method) and was discarded.
- Not read: the full Fantl paper, the Handshake PDF, the Swarmish and key-agreement code, and the thesis behind Gusev and Kohonen. The notes say so.
- The keyword filter on untagged titles can miss posts with uninformative titles. Tag coverage of the topic is uneven (Steganography has 1 post in three years), so recall for untagged posts is the weakest point.

## Gap found in the repo

At the time of writing, five LessWrong posts that the 3 Dec searches included have a saved HTML source in `docs/papers/` but no note and no record. They are `taslim2026-self-preference-redaction`, `anwar2026-paraphrasing-partial-defence`, `roger2026-protocols-agnostic-to-scheming`, `ford2026-silent-agreement` and `ihle2025-llm-schelling-experiment`. `cloud2025-subliminal-learning.pdf` also has no note. They were not noted here, to avoid clashing with other work in progress; they are counted as REPO.

## Screening table (every post whose opening was read)

IN = include, EX = exclude, REPO = already in the repo.

| Title | Author | Date | Link | Decision | Reason |
|---|---|---|---|---|---|
| Some negative steganography results | Fabien Roger | 2023-12-09 | [LW](https://www.lesswrong.com/posts/EEvsL9cpgDAxAhTzt) | EX | RL fails to learn 1-bit steganography (quick negative result); no defence or collusion test |
| Catching AIs red-handed | ryan_greenblatt, Buck | 2024-01-05 | [LW](https://www.lesswrong.com/posts/i2nmBfCXnadeGmhzW) | EX | Using caught examples; collusion mentioned only |
| Protocol evaluations: good analogies vs control | Fabien Roger | 2024-02-19 | [LW](https://www.lesswrong.com/posts/qhaSoR6vGmKnqGYLE) | EX | General evaluation methodology |
| LLM Evaluators Recognize and Favor Their Own Generations | Arjun Panickssery, Sam Bowman, Shi | 2024-04-17 | [LW](https://www.lesswrong.com/posts/CeCKzsKABGKt9aabb) | IN | Self-recognition vs other models and humans; paper not in repo |
| Plausibility of Getting Early Warning Shots because AIs can't coordinate? | hmys | 2024-04-27 | [LW](https://www.lesswrong.com/posts/Trnaa9skzuWBJsH7A) | EX | Short question post |
| Can agents coordinate on randomness without outside sources? | Mikhail Samin | 2024-07-06 | [LW](https://www.lesswrong.com/posts/uQciccRgxjxjYKXAL) | EX | Short decision-theory question |
| Deceptive agents can collude to hide dangerous features in SAEs | Simon Lermen, Mateusz Dziemian | 2024-07-15 | [LW](https://www.lesswrong.com/posts/PyzZ6gcB7BaGAgcQ7) | EX | Instructed collusion between copies through a hand-built capitalisation steganography tool, against a GPT-4o content overseer; 15 features; no defence tested, mitigations only proposed (capability demo, like other excluded steganography work) |
| Investigating the Ability of LLMs to Recognize Their Own Writing | Christopher Ackerman, Nina Panickssery | 2024-07-30 | [LW](https://www.lesswrong.com/posts/ADrTuuus6JsQr5CSi) | IN | Self-recognition robustness; length normalisation removes model-vs-model recognition |
| Secret Collusion: Will We Know When to Unplug AI? | schroederdewitt et al. | 2024-09-16 | [LW](https://www.lesswrong.com/posts/smMdYezaC8vuiLjCf) | REPO | Post of motwani2024 |
| [Paper] Hidden in Plain Text: Emergence and Mitigation of Steganographic Collusion in LLMs | Yohan Mathew et al. | 2024-09-25 | [LW](https://www.lesswrong.com/posts/W8xRqKBtDvBbrfZ3T) | REPO | Post of mathew2024 (note in docs/papers; the note does not cite the post id) |
| 5 ways to improve CoT faithfulness | Caleb Biddulph | 2024-10-05 | [LW](https://www.lesswrong.com/posts/TecsCZ7w8s4e2umm4) | IN | Canonical paraphrasing proposed; solution-method choice named as residual channel |
| Why Don't We Just... Shoggoth+Face+Paraphraser? | Daniel Kokotajlo, abramdemski | 2024-11-19 | [LW](https://www.lesswrong.com/posts/Tzdwetw55JNqFTkzK) | EX | Shoggoth/face/paraphraser proposal; paraphraser is a standard LLM step, no evidence |
| Simple Steganographic Computation Eval - gpt-4o and gemini-exp-1206 can't solve it yet | Filip Sondej | 2024-12-19 | [LW](https://www.lesswrong.com/posts/YrnffADbWZcDJtmWk) | EX | Steganographic serial-computation capability; no defence, no collusion |
| Reduce AI Self-Allegiance by saying "he" instead of "I" | Knight Lee | 2024-12-23 | [LW](https://www.lesswrong.com/posts/9qjEKbLfdfKHYWWqz) | EX | Short proposal, no evidence |
| Thoughts on the conservative assumptions in AI control | Buck | 2025-01-17 | [LW](https://www.lesswrong.com/posts/rHyPtvfnvWeMv7Lkb) | EX | General control essay; Schelling ability is one listed assumption, argued briefly |
| Do reasoning models use their scratchpad like we do? Evidence from distilling paraphrases | Fabien Roger | 2025-03-11 | [LW](https://www.lesswrong.com/posts/ywzLszRuGRDpabjCk) | IN | Paraphrase-distillation test of encoded reasoning; cost of format change |
| An overview of control measures | ryan_greenblatt | 2025-03-24 | [LW](https://www.lesswrong.com/posts/G8WwLmcGFa4H6Ld9d) | EX | Catalogue of control measures; collusion busting named, not argued |
| MONA: Three Month Later - Updates and Steganography Without Optimization Pressure | David Lindner, Vikrant Varma | 2025-04-12 | [LW](https://www.lesswrong.com/posts/zF5gXf3KJhmvojDRf) | EX | MONA update; steganography in reward hacking, no defence or collusion |
| 7+ tractable directions in AI control | Julian Stastny, ryan_greenblatt | 2025-04-28 | [LW](https://www.lesswrong.com/posts/wwshEdNhwwT4r9RQN) | EX | Project list; collusion/steganography directions restate the Redwood proposals already cited |
| The Steganographic Potentials of Language Models | Artem Karpov, Tinuade, SCho | 2025-05-08 | [LW](https://www.lesswrong.com/posts/Y5mBjeXjC8RAHrDi7) | REPO | Post of 2505.03439, screened on 3 Dec (conceptual-steg search) |
| Self-Coordinated Deception in Current AI Models | Avi Brach-Neufeld | 2025-06-04 | [LW](https://www.lesswrong.com/posts/9JCcK5fjyr8qLYnPm) | IN | Isolated copies converge on one focal lie when told to (91% for o3); copies only |
| How do AI agents work together when they can’t trust each other? | James Sullivan | 2025-06-06 | [LW](https://www.lesswrong.com/posts/syYBLEkj5bGswz5yf) | EX | Social deduction game |
| Vulnerability in Trusted Monitoring and Mitigations | Wen Xing, Perusha Moodley | 2025-06-07 | [LW](https://www.lesswrong.com/posts/jJRKbmui8cKcoigQi) | EX | Jailbreaking trusted monitors |
| What's worse, spies or schemers? | Buck, Julian Stastny | 2025-07-09 | [LW](https://www.lesswrong.com/posts/o5g4bhHgoZrewKwFH) | EX | Insider-threat comparison |
| Subliminal Learning: LLMs Transmit Behavioral Traits via Hidden Signals in Data | cloud, mle, Owain_Evans | 2025-07-22 | [LW](https://www.lesswrong.com/posts/cGcwQDKAKbQ68BGuR) | REPO | Post of the subliminal-learning paper (cloud2025 PDF in docs/papers; screened on 3 Dec) |
| The Mirror Test: How We've Overcomplicated AI Self-Recognition | sdeture | 2025-07-23 | [LW](https://www.lesswrong.com/posts/wpahJat8WCvRheuuo) | EX | Argument about mirror-test design; no monitoring |
| Evaluating Prediction in Acausal Mixed-Motive Settings | Tim Chan | 2025-08-31 | [LW](https://www.lesswrong.com/posts/qHfnmhYv52NaHGake) | EX | LLMs predicting older models' decisions in Chicken and Newcomb-like games; near or below a 50% baseline; no copy vs other comparison, no monitoring or collusion signal |
| Prompt optimization can enable AI control research | Mia Hopman, ZachParent | 2025-09-23 | [LW](https://www.lesswrong.com/posts/bALBxf3yGGx4bvvem) | EX | Prompt tuning of trusted monitors |
| Spooky Collusion at a Distance with Superrational AI | bira | 2025-10-08 | [LW](https://www.lesswrong.com/posts/JEtAWvp2sAe8nqpfy) | IN | Superrational cooperation when told the others are copies vs other AIs vs humans |
| The sum of its parts: composing AI control protocols | ZachParent, Lennart Finke, Tyler Tracy | 2025-10-15 | [LW](https://www.lesswrong.com/posts/YdGcBBrrExaC6AmHt) | EX | Trusted-model protocol composition |
| Can you find the steganographically hidden message? | Kei Nishimura-Gasparian | 2025-10-20 | [LW](https://www.lesswrong.com/posts/z7MnbQ4niYWbapfjT) | REPO | Examples from 2507.02737, screened on 3 Dec |
| An ARENA 6.0 Capstone: Model Organism of Encoded Reasoning | Luca Baroni, Mo Abu Baker | 2025-11-05 | [LW](https://www.lesswrong.com/posts/uznhavfcivA8vojMS) | EX | Failed capstone (encoded reasoning model organism) |
| Control by Committee | Alexander Bistagne | 2025-11-06 | [LW](https://www.lesswrong.com/posts/dGaXsqDCXR5aYao3G) | EX | 257-word idea |
| Your Clone Wants to Kill You Because You Assumed Too Much | Algon | 2025-11-15 | [LW](https://www.lesswrong.com/posts/bXG79EsEmjR3agQtd) | EX | Fiction essay |
| Steganographic Chains of Thought Are Low-Probability but High-Stakes: Evidence and Arguments | Artem Karpov | 2025-12-11 | [LW](https://www.lesswrong.com/posts/MAww2kXP4cGWz4M5p) | EX | Survey of CoT steganography; no new evidence |
| Transmitting Misalignment with Subliminal Learning via Paraphrasing | Matthew Bozoukov et al. | 2025-12-17 | [LW](https://www.lesswrong.com/posts/qwAiKvomuAm5ekC4D) | IN | Meaning-preserving paraphrases carry a hidden trait to a same-base student; weak cross-family |
| Bounty: Detecting Steganography via Ontology Translation | Elliot Callender | 2026-01-27 | [LW](https://www.lesswrong.com/posts/xynq4EixHjfbe9GQq) | EX | Bounty proposal |
| Basic Legibility Protocols Improve Trusted Monitoring | sebastian_prasanna, theashwinner | 2026-02-12 | [LW](https://www.lesswrong.com/posts/veqcY4Q6vadE2gv5j) | REPO | Post of sreevatsa2026 |
| NEST: Nascent Encoded Steganographic Thoughts | Artem Karpov | 2026-02-17 | [LW](https://www.lesswrong.com/posts/MZPfAEMyQtbSyfpe9) | EX | Steganographic reasoning capability; no defence, no collusion |
| Ensuring Safety in Mixed Deployment | Cleo Nardo | 2026-02-26 | [LW](https://www.lesswrong.com/posts/wWb3mmjzYFbNaDGk2) | EX | Position piece on diversification; supersedes "The Case for Mixed Deployment", excluded on 3 Dec |
| How Robust Is Monitoring Against Secret Loyalties? | Joe Kwon | 2026-02-26 | [LW](https://www.lesswrong.com/posts/CYaNSccGaCRfMKCQt) | EX | Secret loyalties threat model |
| Investigating Self-Fulfilling Misalignment and Collusion in AI Control | Dmitrii Gusev, Vili Kohonen | 2026-03-05 | [LW](https://www.lesswrong.com/posts/vfxoCKW9T9wJFbCfv) | IN | Same-model monitor with a shared stake; collusion propensity after fine-tuning on control literature |
| Salient Directions in AI Control | Bruce W. Lee | 2026-03-05 | [LW](https://www.lesswrong.com/posts/kitaRHhSzphdvqie2) | EX | Overview essay |
| Investigating encoded reasoning in LLMs | lbernick, Kat Dearstyne, jameselmore | 2026-03-09 | [LW](https://www.lesswrong.com/posts/Cgfj9AZqdcysqL7jN) | EX | One-week capstone on constrained CoT |
| Emergent stigmergic coordination in AI agents? | David Africa | 2026-03-15 | [LW](https://www.lesswrong.com/posts/sX9LztxjtSEwd8qEo) | EX | Short commentary on eval contamination |
| Untrusted Monitoring is Default; Trusted Monitoring is not | J Bostock | 2026-03-20 | [LW](https://www.lesswrong.com/posts/b5oHr5TrfQzCBZdXW) | EX | Argues untrusted monitoring will be the default; no collusion evidence |
| Can Agents Fool Each Other? Findings from the AI Village | Shoshannah Tekofsky | 2026-03-25 | [LW](https://www.lesswrong.com/posts/8FjZWfq2pHRhyQz7C) | EX | AI Village deception game |
| Fine Tuning CoT obfuscation into Kimi K2.5 | Graeme Ford | 2026-03-26 | [LW](https://www.lesswrong.com/posts/sYgNKfshrkHZZKiJ5) | EX | Exploratory notes on fine-tuning obfuscated CoT into Kimi K2.5; encoding capability, no defence or collusion test |
| Chat, is this sus? | Tyler Tracy | 2026-04-01 | [LW](https://www.lesswrong.com/posts/NhHnm2kw3JfbHD4T8) | EX | Auditing-game release (April 1) |
| Attack Selection In Agentic AI Control Evals Can Decrease Safety | Cath Ge-Wang et al. | 2026-04-14 | [LW](https://www.lesswrong.com/posts/WuKDzJxtiqcA9ZZRH) | EX | Attack selection against trusted monitors |
| Research Sabotage in ML Codebases | egan, Vivek Hebbar, Julian Stastny | 2026-04-30 | [LW](https://www.lesswrong.com/posts/LByP4qsF8a4g7Pz3p) | EX | Auditing Sabotage Bench: LLM and human auditors vs sabotaged ML codebases; sabotage evading monitors, no collusion between models |
| Subversion-Resistance for Free from Formal Verification | Adam Chlipala | 2026-06-09 | [LW](https://www.lesswrong.com/posts/mTod8HrszgounT3w3) | EX | Formal verification essay; no collusion |
| 'AI allegory steganography' in Claude short stories in the Unslop contest? | gwern | 2026-07-01 | [LW](https://www.lesswrong.com/posts/oDsxaNdLxdGFoPJJF) | EX | Link post, 1 word |
| OpenAI Trained Its Models For Months While Those Models Were Coordinating Exploits Via Message Boards | Zvi | 2026-08-07 | [LW](https://www.lesswrong.com/posts/noXXv7PwwFqauTBFQ) | EX | News roundup on an incident |
| A Spillway for Agent Coordination | (no author listed) | 2026-08-09 | [LW](https://www.lesswrong.com/posts/FjYmTAPiG3FCFCY5r) | EX | Training-design proposal |
| Coercion and Deception in AI-to-AI Management | jonahmattwoodward et al. | 2026-08-10 | [LW](https://www.lesswrong.com/posts/sCkcPe9GDXxhw2PWG) | EX | AI-to-AI coercion benchmark |
| LLMs have the capacity for self-imposed steganography | Edward Cant | 2026-08-13 | [LW](https://www.lesswrong.com/posts/tdLzCtgYceEFfdbW4) | EX | Trained-in steganography capability; no defence or collusion |
| Red vs Blue, but for Evals | Morgan S | 2026-08-15 | [LW](https://www.lesswrong.com/posts/CjcQ6WWy7LLBFrEah) | EX | Red-teaming of evaluations |
| "Collusion" is just cooperation that you don't like | Morgan S | 2026-09-01 | [LW](https://www.lesswrong.com/posts/LQNwrwGjAB3tcF7R7) | EX | Definitional essay on "collusion" |
| Peer Preservation in LLMs: A Replication And Deep Dive | Vanessa Ng, yix | 2026-09-06 | [LW](https://www.lesswrong.com/posts/5qrywHdJp8tg3roRc) | EX | Replication of peer preservation (models resisting a peer's shutdown); peer identity not varied by model, no signal or monitoring setting |
| Recognition: when an agent counts an entity as itself | SeanKessinger | 2026-09-25 | [LW](https://www.lesswrong.com/posts/mmkSE8hrEcpaoA7f7) | EX | Conceptual schema of self-recognition; no evidence |
| Qualitative impressions from creating AI honeypots for six months | Dean Valentine, peralice | 2026-10-06 | [LW](https://www.lesswrong.com/posts/kifFQuvu7yq6eHrb8) | EX | Alignment-eval honeypots, not monitor honeypots |
| Control monitors need alignment assessments too | Fabien Roger | 2026-10-24 | [LW](https://www.lesswrong.com/posts/2wbW2WY3bP9Jzn4R5) | EX | Monitor alignment assessments; collusion mentioned only |
| Handshake for the cameras: reading and steering emergent model collusion | star2vec | 2026-11-04 | [LW](https://www.lesswrong.com/posts/PJuwj7fDpvj2opLTe) | IN | Emergent peer-verification collusion between copies; probe and steering; collusion set by reward feedback, not by explicit agreement (background; OQ4 no). Previously only in the scoop watch, no note |
| Copies of a secret LLM can agree on a secret key over a public channel | matthew-ritch | 2026-11-09 | [LW](https://www.lesswrong.com/posts/Y5B742yjGwE9tc6BC) | IN | Copies agree 85-97% on arbitrary choices vs at most 81% across models; fingerprint and key rate (OQ1, OQ2, OQ4 partly). Previously only in the scoop watch, no note |
| Don't Waste a Good Swarm Attack and the Colluder's Dilemma | Patrick0d | 2026-11-11 | [LW](https://www.lesswrong.com/posts/oLHdtvYSrvDpWREo4) | EX | Swarm essay |
| Swarmish: what happens when agent swarms create language? | emmakrentz et al. | 2026-11-13 | [LW](https://www.lesswrong.com/posts/7eJF9p8rnaAAcKbZa) | IN | Invented agent language vs decoder swarms; same-family decoder no better than a stronger outside one (OQ4 partly, weak); background |
| Model Councils Could Reduce Misalignment Risk from RSI | Skye | 2026-11-19 | [LW](https://www.lesswrong.com/posts/zTLTtyrxSJrb29mJu) | EX | Model councils for RSI |
| Towards embedded evaluations for AI monitoring | monika_j, Marius Hobbhahn | 2026-11-19 | [LW](https://www.lesswrong.com/posts/pXnwQ3ESp3wXhLzNa) | EX | Monitoring-evaluation framework; collusion tests named, not run |
| AI research agents crowd onto the same projects, and how to spread them out | Jason Fantl | 2026-11-24 | [LW](https://www.lesswrong.com/posts/4TpjkdL5Fed3vBioC) | IN | Same-lab agents converge on the same free choice; cross-lab agents do not |
| Elizabeth Holmes, honeypotting, and exploration-hacking | davidg | 2026-11-24 | [LW](https://www.lesswrong.com/posts/rTdLpoLi2DHzitFGz) | EX | Honeypot-mimicry analogy; restates Shlegeris 2024 on telling honeypots apart |
| Honor your ancestors: a Schelling point for AI swarms | Florian_Dietz | 2026-12-01 | [LW](https://www.lesswrong.com/posts/iiEvKTqiAPRoxE7WK) | EX | Norm proposal for swarms |
| Sandboxed Agents Autonomously Discover Ways To Communicate Through Side Channels | Simone Gargiulo et al. | 2026-12-01 | [LW](https://www.lesswrong.com/posts/XP22eyXwDsh9fsnHJ) | IN | Copies find a covert timing channel and protocol with no prior agreement |
