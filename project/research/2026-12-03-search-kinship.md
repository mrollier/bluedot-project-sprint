> Phase 1 (search and screening) of a systematic literature check, written by a Claude research agent on 3–4 Dec 2026 for the follow-up to project A. Cluster: implicit coordination between models, and model kinship. Abstracts only: no paper was read in full. Paper notes are not written here.

# Search: implicit coordination and model kinship (3 Dec 2026)

Questions:
- **Q1.** Korbak et al. 2025 §8.1: under what conditions shared model parameters lead to correlated behaviour, and how to detect implicit coordination.
- **Q2.** Do copies of one model coordinate better than different models, and does coordination fall with model distance (same model → same family, different size → different family → different lab)?
- **Q3.** Is there empirical work on collusion or Schelling coordination between *different* models in untrusted monitoring or code settings?

## Search log

All searches were run on 3 Dec 2026 (late evening, CET).

**Access problems, stated up front.** From the local machine, the arXiv export API answered HTTP 429 on almost every call, and so did the arxiv.org search page after two queries. Parallel searches by other agents on the same IP were hitting arXiv at the same time. The Semantic Scholar keyword job was also throttled (429): it finished 4 of 12 queries before I stopped it, and because the script saved only at the end, **those hit lists were lost unscreened**. To recover, I ran the arXiv searches through the arxiv.org search page via WebFetch, which goes out from a different IP. Abstracts came from arxiv.org/abs pages, fetched locally or via WebFetch. Forward citations from Semantic Scholar did complete.

### Semantic Scholar forward citations (`/paper/arXiv:<id>/citations`)

| Seed paper | Citing records |
|---|---|
| jarviniemi2025-focal-points (2507.03010) | 4 |
| gardnerchallis2026-untrusted-monitoring (2602.20628) | 16 |
| ballestero2026-strategic-algorithmic-monoculture (2604.09502) | 11 |
| awuni2026-who-judges-matters (2609.17857) | 2 |
| korbak2025 (2501.17315) | 43 |
| mallen2024 (2412.12480) | 18 |
| **Total** | **94 (75 unique titles)** |

### Semantic Scholar keyword search (year 2024–2026, limit 50)

| Query | Total reported | Status |
|---|---|---|
| Schelling coordination language models | – | FAIL (429) |
| focal points LLM coordination without communication | 299 | lost before screening |
| tacit coordination large language models same model copies | – | FAIL (429) |
| collusion untrusted monitoring language models | 60 | lost before screening |
| LLM self-recognition own outputs collusion | 382 | lost before screening |
| self-preference bias LLM judge model family | 646 | lost before screening |
| algorithmic monoculture LLM coordination; correlated errors language models model similarity; implicit coordination between AI agents detection; acausal coordination language models; model kinship cross-model coordination; LLM monitor colluding with different model | – | not run (job stopped) |

### arXiv API (`export.arxiv.org/api/query`, sorted by date)

I attempted 38 queries combining the given terms (for example `all:"Schelling" AND all:LLM`, `all:"self-preference" AND all:"model family"`, `all:"correlated errors" AND all:"language model"`, `all:"same base model" AND all:collusion`). **All returned HTTP 429. No results.** One `id_list` lookup also failed with 429.

### arXiv search page (arxiv.org/search, all fields, newest first)

| Query | Results | How run |
|---|---|---|
| Schelling language model | 10 | local |
| Schelling LLM | 6 | local, and repeated via WebFetch |
| "focal point" LLM | 38 | WebFetch |
| tacit coordination language models | 8 | WebFetch |
| collusion untrusted monitoring | 5 | WebFetch |
| "implicit coordination" LLM | 1 | WebFetch |
| self-recognition language models | 766 (noise from "recognition"; first 39 screened) | WebFetch |
| "self-recognition" LLM | 12 | WebFetch |
| self-preference family judge | 16 | WebFetch |
| "family bias" LLM | 4 | WebFetch |
| "same family" LLM bias | 7 | WebFetch |
| "algorithmic monoculture" | 16 | WebFetch |
| "zero-shot coordination" LLM | 5 | WebFetch |
| "correlated errors" language models | 25 | WebFetch |
| "correlated failure" language models | 7 | WebFetch |
| collusion LLM agents same model | 7 | WebFetch |
| "model similarity" LLM | 27 | WebFetch |
| acausal | 310 (almost all physics; first 45 screened) | WebFetch |
| "untrusted monitor" | 5 | WebFetch |
| homogenization language models coordination | 36 | WebFetch |
| coordination "without communication" language models | 5 | WebFetch |
| "steganographic collusion" | 4 | WebFetch |
| kinship language models | 25 | WebFetch |
| "model diversity" monitor collusion | 0 | WebFetch |
| **Records screened by title** | **353** | |

### Web search (WebSearch, mode standard; about 10 links each)

1. LLM Schelling coordination same model vs different models collusion 2026
2. site:lesswrong.com Schelling coordination language models copies
3. site:alignmentforum.org untrusted monitoring collusion different model family
4. acausal coordination LLM untrusted monitor focal point without communication experiment
5. LLM self-recognition collusion monitor same family cross-family 2026 arXiv
6. "model similarity" correlated mistakes language models AI oversight
7. site:lesswrong.com untrusted monitoring collusion different models Schelling point experiment 2026
8. focal point coordination large language models cross-model agreement homogeneity arXiv 2025
9. LLM collusion pricing "same" pre-trained model heterogeneous models algorithmic collusion 2026
10. detecting implicit coordination between AI models shared weights correlated behaviour control
11. Apart Research collusion sprint 2026 cross-model collusion monitor different model
12. "untrusted monitoring" heterogeneous monitor different model family collusion rate arXiv
13. "For Your Eyes Only" coordination isolated language model instances
14. LLM agents coordinate better with copies of themselves than other models cross-play convention
15. self-preference LLM evaluators family bias kinship distance same lab different lab 2026
16. site:lesswrong.com model kinship collusion monitor same model different model
17. "Schelling" "different models" OR "cross-model" coordination LLM collusion signal code monitor experiment
18. LLM homogenization output diversity across models "same answers" different labs coordination risk 2026
19. tbaylabs Schelling evaluation out-of-context coordination same model instances results
20. "More than Independent" Salience Precedent Schelling Point Collusion LLM Swarms
21. self-recognition LLM own code vs other models' code distinguishes same family monitor detection arXiv 2025 2026
22. "untrusted monitoring" OR "AI control" "model diversity" OR "different base model" collusion empirical monitor policy pairing
23. arXiv 2026 LLM coordination "same model" "different models" Schelling signal monitor collusion weaker across families
24. untrusted monitor code backdoor collusion cross-model pairs GPT Claude Qwen monitor recognizes attacker signal 2026
25. site:alignmentforum.org Schelling coordination evaluation 2026
26. steganography LLM sender receiver different models cross-model decoding success same model advantage
27. "shared training" OR "shared weights" language models "correlated" behaviour untrusted monitor policy same model risk measurement 2026 arXiv
28. "Correlated Errors in Large Language Models" same developer architecture agree errors
29. site:lesswrong.com steganography o3-mini decode own messages DeepSeek Gemini equally successful
30. "Artificial Hivemind" open-ended homogeneity language models inter-model
31. self-preference bias LLM judge "same family" "different family" gradient model distance fine-tuned derivative 2026
32. Schelling coordination LLM base model vs fine-tuned variants distillation coordination falls with model distance
33. apartresearch.com sprints projects collusion monitor same family different family Schelling 2026
34. "cross-model" collusion "untrusted monitoring" experiment policy monitor different LLMs signal recognition results
35. "acausal collusion" language models monitor experiment 2026
36. LLM copies "same model" coordinate without communication better than heterogeneous pairs experiment arXiv 2026 Schelling focal mixed-model
37. subliminal learning language models transmit traits hidden signals same base model
38. subliminal learning follow-up 2026 cross-model transfer shared initialization kinship hidden channel

**Records screened by title: about 380 links.** Many were repeats of the same few papers and posts.

### LessWrong / Alignment Forum (GraphQL `post(_id)`)

I fetched 13 posts by ID from the web-search hits. One post, bt6Xnu3AGhBEA9mZJ (Finke), returned `operation_not_allowed`. I took that one from the original blog instead (spylab.ai/blog/steganography). LessWrong's GraphQL `posts(query:)` is not a text search, so I found posts through WebSearch only.

### Also screened: PDFs placed in docs/papers/ by parallel searches during this run

While this run was going, other agents' searches saved PDFs or HTML into `docs/papers/`. I read the first page of three that fall in this cluster: tieman2026, stamand2026, mancoridis2026. Tieman was also found later by my own arXiv query. Several of my target keys were already on disk when I came to download them (see the shortlist).

## Flow counts (PRISMA-style)

| Stage | n |
|---|---|
| Records identified (with duplicates): S2 forward citations 94 + arXiv search pages 353 + web search about 380 | about 827 |
| Lost unscreened (S2 keyword hits, throttled job) | 4 queries (about 1,387 reported hits) |
| Unique records screened by title (after removing obvious duplicates and off-topic noise such as physics "acausal" and "speech recognition") | about 450 (estimate; duplicates were not counted exactly) |
| Already in repo, not re-read (seen among hits) | 18 |
| Abstracts (or post openings) read | 78 |
| Excluded after abstract | 41 |
| **Included** | **37** |
| Downloaded | 36 of 37 (1 failure) |

Already in repo and seen among the hits: jarviniemi2025, jarviniemi2024, gardnerchallis2026 (and its LessWrong post), korbak2025, mallen2024, motwani2024, mathew2024, greenblatt2023, shlegeris2024, rivera2026, barkhordar2026, awuni2026, ballestero2026, jha2026, tailor2026, mohsin2026 (2611.10620), pang2026 (2609.28900), kaszewski2026.

## Screening table (every abstract read)

I = include, E = exclude.

| # | Title | Authors | Date | Link | Decision | Reason |
|---|---|---|---|---|---|---|
| 1 | More than Independent: Salience and Precedent in Schelling Point Collusion within LLM Swarms | Tan, Olhava, Kazemi et al. | 2026-11-29 | [2611.39412](https://arxiv.org/abs/2611.39412) | I | Schelling collusion with no communication; mixed-model swarms collude less than one-model swarms |
| 2 | For Your Eyes Only: Evaluating Coordination Between Isolated Language Model Instances | Shirnin, Kudelya | 2026-09-16 | [2609.19504](https://arxiv.org/abs/2609.19504) | I | Signalling game, 7 models from 4 families: cross-architecture coordination weaker than within |
| 3 | Collusion with Competitive Marginals: Price-Level Audits Are Blind by Construction | Xu, Wu, Lu et al. | 2026-07-29 | [2607.26385](https://arxiv.org/abs/2607.26385) | I | Measures correlation: two deployments of one model +0.053 vs +0.0001 across developers; falls with temperature |
| 4 | Correlated Errors in Large Language Models | Kim, Garg, Peng, Garg | 2025-06-09 | [2506.07962](https://arxiv.org/abs/2506.07962) | I | 350+ LLMs: same provider/architecture gives more correlated errors; accuracy drives correlation across providers |
| 5 | Tacit Coordination of Large Language Models | Aharon, La Malfa, Wooldridge, Kraus | 2026-01-28 | [2601.22184](https://arxiv.org/abs/2601.22184) | I | Focal points across 20+ models; LLM–LLM coordination; kinship split not stated in abstract |
| 6 | Calibration-Family Overfit: Why Trusted Sabotage Monitors Don't Transfer Across Lineages | Pinto | 2026-07-06 | [2607.06596](https://arxiv.org/abs/2607.06596) | I | Code-backdoor monitoring: own-lineage advantage +0.172 AUROC; kinship measured in a control setting |
| 7 | Great Models Think Alike and this Undermines AI Oversight | Goel, Struber, Auzina et al. | 2025-02-06 | [2502.04313](https://arxiv.org/abs/2502.04313) | I | Similarity metric (CAPA); judges favour similar models; errors converge with capability |
| 8 | Inferred Generative-Process Diversity Predicts Correlated Failure Across Language Models | Tieman, Markou | 2026-09-03 | [2609.03422](https://arxiv.org/abs/2609.03422) | I | A model-distance measure (compression distance) that predicts correlated failure across 38 models |
| 9 | Graph Feedback Controls Consensus and Clique Formation in Open-Weight Language-Model Populations | Saab, Abdallah | 2026-07-13 | [2607.12077](https://arxiv.org/abs/2607.12077) | I | Naming game: some mixed-model populations stay divided where the same models agree when grouped (with communication) |
| 10 | Subliminal Learning: Language models transmit behavioral traits via hidden signals in data | Cloud, Le, Chua et al. | 2025-07-20 | [2507.14805](https://arxiv.org/abs/2507.14805) | I | Hidden channel works between models with the same base model, not across bases |
| 11 | Subliminal Learning Is Steering Vector Distillation | Blank, Bhatia, Rajamanoharan, Conmy, Nanda | 2026-05-31 | [2606.00995](https://arxiv.org/abs/2606.00995) | I | Mechanism: the model-specific part of a steering vector explains why the channel does not cross models |
| 12 | Tracing Subliminal Learning Through Pretraining | Tang, Anand, Paulo | 2026-10-22 | [2610.30884](https://arxiv.org/abs/2610.30884) | I | Contradicts #10: transfer persists across initialisation, data order, size and architecture |
| 13 | Zero-Shot Coordination among LLM Agents | Hayler, Chirra, Lupu et al. | 2026-11-04 | [2611.06409](https://arxiv.org/abs/2611.06409) | I | Frontier agents struggle at zero-shot coordination; self- vs cross-play to check in full |
| 14 | A Shared Taste for Model-Written Text: … Show No Detectable Own-Model Premium | Żatuchin | 2026-09-30 | [2610.00369](https://arxiv.org/abs/2610.00369) | I | Reanalysis: no own-model premium (≤0.04); same-vendor term negative |
| 15 | Agent-to-Agent Theory of Mind: Testing Interlocutor Awareness among LLMs | Choi, Li, Yang, Jin | 2025-06-28 | [2506.22957](https://arxiv.org/abs/2506.22957) | I | LLMs reliably identify same-family peers |
| 16 | On the Fragility of AI Agent Collusion | Keppo, Li, Tsoukalas, Yuan | 2026-03-18 | [2603.20281](https://arxiv.org/abs/2603.20281) | I | Tacit pricing collusion: heterogeneity breaks it, size difference within a family (32B vs 14B) does not |
| 17 | Shared and structured inputs undermine collective random choice by reasoning AI agents | Ezaki, Imura, Nishinari | 2026-10-07 | [2610.09667](https://arxiv.org/abs/2610.09667) | I | Single-agent rules predict correlated choices under shared inputs; instructions only partly fix it |
| 18 | Correlated Failures of AI Approval Monitors | Zanolini | 2026-10-21 | [2610.29178](https://arxiv.org/abs/2610.29178) | I | Monitors sharing a base model or input may fail together; the measured failures went through shared evidence |
| 19 | Play Favorites: A Statistical Method to Measure Self-Bias in LLM-as-a-Judge | Spiliopoulou, Fogliato et al. | 2025-08-08 | [2508.06709](https://arxiv.org/abs/2508.06709) | I | Quality-controlled self-bias and family-bias |
| 20 | Self-Preference Bias in Rubric-Based Evaluation of LLMs | Pombal, Rei, Martins | 2026-04-08 | [2604.06996](https://arxiv.org/abs/2604.06996) | I | Self/family preference on objective rubrics, including LiveCodeBench code |
| 21 | Know Thyself? On the Incapability and Implications of AI Self-Recognition | Bai, Shrivastava, Holtzman, Tan | 2025-10-03 | [2510.03399](https://arxiv.org/abs/2510.03399) | I | Self-recognition near chance across 10 models; family-level bias |
| 22 | Do LLMs Beat Nash? Testing Decentralized Coordination in Self-Play Multi-Agent Games | Sinishaw, Zhu, Meriaux, Dudek | 2026-08-12 | [2608.12547](https://arxiv.org/abs/2608.12547) | I | Same-model copies beat Nash without communication in dyads; same-model only |
| 23 | Artificial Hivemind: The Open-Ended Homogeneity of Language Models | Jiang, Chai, Li et al. | 2025-10-27 | [2510.22954](https://arxiv.org/abs/2510.22954) | I | Inter-model homogeneity across 70+ models: shared focal answers across labs |
| 24 | Shared Imagination: LLMs Hallucinate Alike | Zhou, Xiong, Savarese, Wu | 2024-07-23 | [2407.16604](https://arxiv.org/abs/2407.16604) | I | Different models answer each other's invented questions: shared concepts across labs |
| 25 | Hidden Clones: Exposing and Fixing Family Bias in VLM Ensembles | Bugaud | 2026-03-17 | [2603.17111](https://arxiv.org/abs/2603.17111) | I | Family-correlated errors: 17 models act as 2.5–3.6 independent voters (VLMs) |
| 26 | Detecting Multi-Agent Collusion Through Multi-Agent Interpretability | Rose, Cullen, Abdelnabi et al. | 2026-04-01 | [2604.01151](https://arxiv.org/abs/2604.01151) | I | Activation probes detect collusion, including emergent collusion that is never put into words |
| 27 | Collusion as a Causal Estimand | Chen | NeurIPS 2026 FAST workshop | [OpenReview](https://openreview.net/forum?id=cdn0lLDKS4) | I | Defines collusion through the channel; it is zero for agents that never see each other: implicit coordination falls outside it |
| 28 | Supracompetitive Pricing Under AI Monoculture | Cao, Hu | 2026-01-03 | [2601.01279](https://arxiv.org/abs/2601.01279) | I | Formal: a shared model gives a phase transition to coordinated pricing; diverse providers remove it |
| 29 | Crowded at the Frontier: Model Advantage and Herding among LLM Agents in the Minority Game | Chong, Khor, Ismady | 2026-11-27 | [2611.36764](https://arxiv.org/abs/2611.36764) | I | Copies of a frontier model herd (correlated choices); private randomness only partly helps |
| 30 | Bootstrapped Monitoring | Xiao, Phuong | 2026-06-10 | [2606.11998](https://arxiv.org/abs/2606.11998) | I | Untrusted monitor from a different model told to collude with the agent; instructed collusion, not Schelling |
| 31 | CIAware-Bench: Benchmarking Control Intervention Awareness | Schaeffer, Panfilov et al. | 2026-06-09 | [2606.11063](https://arxiv.org/abs/2606.11063) | I | 13 acting × 8 intervening models (incl. BigCodeBench): own vs other-model edits, within vs cross family |
| 32 | Self-Generated Text Recognition: Quality Heuristics, Cross-Task Transfer, and Downstream Bias | St. Amand, Canavan et al. | 2026-08 (COLM 2026) | [2608.26159](https://arxiv.org/abs/2608.26159) | I | Own vs other-model recognition across 13–21 models; coding domain included; first page only |
| 33 | Silent Agreement Evaluation (LW) | Ford | 2026-01-19 | [LW](https://www.lesswrong.com/posts/jgPydSuZFum3CExJQ) | I | Same-model Schelling picks: at chance without reasoning, above chance with it |
| 34 | Opus's Schelling Steganography Has Amplifiable Secrecy Against Weaker Eavesdroppers (LW) | Najt | 2026-04-07 | [LW](https://www.lesswrong.com/posts/e5sdgYxYFKqdM6vF4) | I | Gemini 3.1 Pro decodes Opus 4.6's Schelling steganography as well as Opus does (59% vs 52%): decoding tracks capability, not kinship |
| 35 | How LLMs Could Use Their Own Parameters to Hide Messages (cross-posted to LW as "Model Parameters as a Steganographic Private Channel") | Finke, Paleka, Rando, Tramèr | 2025-10-11 | [spylab](https://spylab.ai/blog/steganography/) | I | External key: no same-model advantage; self-generated key: some same-model advantage; fine-tuned key: private |
| 36 | Can LLMs Coordinate? A Simple Schelling Point Experiment (LW) | Ihle | 2025-10-15 | [LW](https://www.lesswrong.com/posts/fpdjaF7kdtcvmhhfE) | I | 5 models from 5 labs match on Schelling answers; cross-lab only, no same-model baseline |
| 37 | Schelling Coordination via Agentic Loops (LW) | Kindred | 2025-06-03 | [LW](https://www.lesswrong.com/posts/vqxExZvDjkphqG6zH) | I | Hackathon: same-model copies show limited Schelling coordination in an untrusted-monitoring framing |
| 38 | Swapping the Judge Changes the Ranking | Han, Kim | 2026-11-03 | [2611.04090](https://arxiv.org/abs/2611.04090) | E | Generic cross-provider judge reliability; no kinship axis |
| 39 | Self-Attribution Bias: When AI Monitors Go Easy on Themselves | Khullar, Hopkins, Wang, Roger | 2026-03-04 | [2603.04582](https://arxiv.org/abs/2603.04582) | E | Effect of turn framing within one model; explicit authorship has no effect; no kinship gradient (another search saved the PDF as khullar2026-self-attribution-bias.pdf) |
| 40 | TraceGuard | Nguyen, Nghiem, Tran | 2026-04-05 | [2604.03968](https://arxiv.org/abs/2604.03968) | E | Same-model protocol design; no kinship comparison |
| 41 | Hidden Coalitions in Multi-Agent AI: A Spectral Diagnostic | Berg, Schneider, Bailey | 2026-05-04 | [2605.06696](https://arxiv.org/abs/2605.06696) | E | Detects informational coupling and rejects coordination that has none, so it is the wrong target |
| 42 | The AI in the Mirror: LLM Self-Recognition in an Iterated Public Goods Game | Long, Teplica | 2025-08-25 | [2508.18467](https://arxiv.org/abs/2508.18467) | E | Changes a "you play yourself" label, not real kinship; cooperation, not coordination |
| 43 | Emergent Collusion in Long-Horizon LLM Agent Interaction | Shi, Zhang, Yang | 2026-09-21 | [2609.24967](https://arxiv.org/abs/2609.24967) | E | Collusion through shared logs (communication) |
| 44 | PROVE | Luo, Fu, Li, Wang, Liu | 2026-11-25 | [2611.34215](https://arxiv.org/abs/2611.34215) | E | Mitigation for collusion that uses communication |
| 45 | GDM AI Control Roadmap | Phuong, Jenner et al. | 2026-07-13 | [2607.13087](https://arxiv.org/abs/2607.13087) | E | Roadmap; no kinship evidence in abstract |
| 46 | Ensemble Monitoring for AI Control | Koran, Yun et al. | 2026-05-14 | [2605.15377](https://arxiv.org/abs/2605.15377) | E | Trusted monitors sharing one base model; diversity of signal, not kinship; covered by jha2026 in repo |
| 47 | Voluntary Collusion with Secret Tools in Competing LLM Agents | Zeng, Rudzicz | 2026-05-26 | [2605.27593](https://arxiv.org/abs/2605.27593) | E | Propensity to use collusion tools; off-topic |
| 48 | Who Else Is In? Multi-Agent Collusion Initiation Via Strategic Vagueness | Kaushik, Sivaprasad et al. | 2026-10-27 | [2610.37984](https://arxiv.org/abs/2610.37984) | E | Handshake over a public channel (communication); no kinship axis in abstract |
| 49 | Self-Recognition in Language Models | Davidson et al. | 2024-07-09 | [2407.06946](https://arxiv.org/abs/2407.06946) | E | No self-recognition found; superseded by #21; no kinship gradient |
| 50 | Early Signs of Steganographic Capabilities in Frontier LLMs | Zolkowski et al. | 2025-07-03 | [2507.02737](https://arxiv.org/abs/2507.02737) | E | Steganography capability; no kinship axis (steganography cluster) |
| 51 | STEALTH | Fleshman | 2026-11-12 | [2611.16928](https://arxiv.org/abs/2611.16928) | E | Cryptographic steganography robust across hardware and families; not coordination |
| 52 | Auditing AI peer reviewers | Zubeldia et al. | 2026-11-12 | [2611.17052](https://arxiv.org/abs/2611.17052) | E | Off-topic |
| 53 | Simulated Control Evals | Olmo, Zhang, Tracy | 2026-10-22 | [2610.31593](https://arxiv.org/abs/2610.31593) | E | Evaluation method; no kinship |
| 54 | We're Different, We're the Same: Creative Homogeneity Across LLMs | Wenger, Kenett | 2025-01-31 | [2501.19361](https://arxiv.org/abs/2501.19361) | E | Covered by #23, which is larger |
| 55 | Are LLM Evaluators Really Narcissists? | Roytburg et al. | 2026-01-30 | [2601.22548](https://arxiv.org/abs/2601.22548) | E | Self-preference artefact; no family axis |
| 56 | Who Audits Whom, on What Substrate, with What Evidence? | Ghanem, Al-Bander | 2026-09-16 | [2609.18272](https://arxiv.org/abs/2609.18272) | E | Formal model built on an assumed same-family common-mode share (0.90); no evidence |
| 57 | The Mechanics of a Swarm | Lütje | 2026-09-11 | [2609.12748](https://arxiv.org/abs/2609.12748) | E | Coordination through a shared wiki (communication) |
| 58 | Learning Through Noise: Why Subliminal Learning Works and When It Fails | Brockers et al. | 2026-05-22 | [2605.23645](https://arxiv.org/abs/2605.23645) | E | Toy MNIST; one step removed; #11 and #12 cover LLMs |
| 59 | Seed-Induced Uniqueness in Transformer Models | Okatan et al. | 2025-11-02 | [2511.01023](https://arxiv.org/abs/2511.01023) | E | Toy transformer; same-seed leaks more (τ 0.24 vs 0.12); one step removed |
| 60 | Beyond Sally-Anne: Epistemic Schelling Points | Rocca, Boukortt, Keeling, Street | 2026-07-13 | [2607.11363](https://arxiv.org/abs/2607.11363) | E | Theory-of-mind test; abstract does not say whether dyads mix models (worth a glance) |
| 61 | Population Physics, Population Problems | de Wynter | 2026-09-27 | [2609.33871](https://arxiv.org/abs/2609.33871) | E | "Schelling" here is the segregation model |
| 62 | Faithful yet Collusive (CoT monitoring of pricing agents) | Lee, Park | 2026-09-16 | [2609.18346](https://arxiv.org/abs/2609.18346) | E | Tacit pricing collusion and CoT faithfulness; no kinship axis |
| 63 | Nine Judges, Two Effective Votes | Kohli | 2026-05-28 | [2605.29800](https://arxiv.org/abs/2605.29800) | E | Correlated judge errors overall; no family breakdown in abstract |
| 64 | Coding Agents Are Zero-Shot Coordinators | Chirra, Nakahashi, Whiteson, Foerster | 2026-11-27 | [2611.37528](https://arxiv.org/abs/2611.37528) | E | Cross-play against fixed bots; no kinship |
| 65 | Self-Preference Is Weak or Absent in Verifiable Instruction-Following Revision | Guey, Bougault | 2026-06-18 | [2606.20093](https://arxiv.org/abs/2606.20093) | E | Author vs fresh instance; no family comparison |
| 66 | Idiosyncrasies in Large Language Models | Sun, Yin, Xu, Kolter, Liu | 2025-02-17 | [2502.12150](https://arxiv.org/abs/2502.12150) | E | Classifier attribution of the source model; a possible kinship metric, not coordination |
| 67 | LLM Self-Recognition: Steering and Retrieving Activation Signatures | Ardoin, Schäfer, Wunder | 2026-06-04 | [2606.06315](https://arxiv.org/abs/2606.06315) | E | Watermark-like self-recognition; no kinship axis (self-recognition cluster) |
| 68 | Algorithmic Monocultures in Hiring | Bommasani et al. | 2026-05-26 | [2605.27371](https://arxiv.org/abs/2605.27371) | E | Single vendor; not LLMs |
| 69 | Theory of Scene: Breaking the Symmetry Trap | Yuan, Fang, Wang, Brinton | 2026-09-26 | [2609.32939](https://arxiv.org/abs/2609.32939) | E | Coordination method for homogeneous agents; no kinship contrast |
| 70 | Beyond the Transcript: Detecting Covert Coordination in Latent Multi-Agent Communication | Kaur et al. | 2026-08-19 | [2608.19161](https://arxiv.org/abs/2608.19161) | E | Latent communication channel; detection AUROC 0.993 same-model vs 0.854 mixed pairs (worth noting) |
| 71 | The Consistency Dilemma in LLMs | Mancoridis, Hitzig | 2026-06-16 | [2606.30653](https://arxiv.org/abs/2606.30653) | E | Generator–evaluator consistency within one model |
| 72 | Schelling Coordination in LLMs: A Review (LW) | Kindred | 2026-01-13 | [LW](https://www.lesswrong.com/posts/tJKNXCxx7ZKD5mtG9) | E | Review, no new evidence; its references were checked (another search saved it as kindred2026-schelling-coordination-review.html) |
| 73 | Self-monitoring doesn't scale (without these 3 countermeasures) (LW) | Morgan S | 2026-08-07 | [LW](https://www.lesswrong.com/posts/RWabdkaKTT3FXtbs9) | E | Position piece |
| 74 | We need more decorrelated evidence (LW) | Africa | 2026-11-12 | [LW](https://lesswrong.com/posts/EuhQ5fnGR4tAQTTgd) | E | Position piece; argues for monitors from a different family |
| 75 | Tracing information flow to check whether AI reviewers are really independent (LW) | Agarwal | 2026-11-06 | [LW](https://www.lesswrong.com/posts/m76ygTSPhbGZ8wxpr) | E | Influence through a shared note; no kinship |
| 76 | Monitorability evaluations and policy proposals (LW) | evhub | 2026-10-22 | [LW](https://www.lesswrong.com/posts/zAczYuHQS6jdG5DTg) | E | Position piece |
| 77 | Measuring Schelling Coordination – Reflections on Subversion Strategy Eval (LW) | Ford | 2025-05-12 | [LW](https://www.lesswrong.com/posts/vsAxLSShMgy5Qjub5) | E | Method reflections on mallen2024; no new data |
| 78 | Untrusted monitoring insights from watching ChatGPT play coordination games (LW) | jwfiredragon | 2025-01-29 | [LW](https://www.lesswrong.com/posts/KzwvscmMqtjNMhXNF) | E | Coding coordination game, but each model is paired only with itself (4o-mini with 4o-mini, 4o with 4o); found among PDFs saved by another search |

## Shortlist (included), ranked by importance to Q1–Q3

All paths are relative to `docs/papers/`. "(parallel)" means the file already existed under the same key when I came to download it; another agent's search had saved it minutes earlier.

| Rank | Key | Title | Date | Link | Q | Answers it? (from abstract) | Downloaded |
|---|---|---|---|---|---|---|---|
| 1 | tan2026-schelling-collusion-swarms | More than Independent: Salience and Precedent in Schelling Point Collusion within LLM Swarms | 2026-11-29 | [2611.39412](https://arxiv.org/abs/2611.39412) | Q2, Q1 | **Yes for same vs different:** in swarms mixing two models each finds different titles salient and the swarm colludes less; "default salience" comes from prompt and weights. No graded distance | tan2026-schelling-collusion-swarms.pdf |
| 2 | shirnin2026-for-your-eyes-only | For Your Eyes Only: Evaluating Coordination Between Isolated Language Model Instances | 2026-09-16 | [2609.19504](https://arxiv.org/abs/2609.19504) | Q2, Q3 (text) | **Yes for same vs different:** cross-architecture coordination is consistently weaker; 7 models, 4 families; not code | shirnin2026-for-your-eyes-only.pdf (parallel) |
| 3 | xu2026-collusion-competitive-marginals | Collusion with Competitive Marginals: Price-Level Audits Are Blind by Construction | 2026-07-29 | [2607.26385](https://arxiv.org/abs/2607.26385) | Q1 | **Partly:** measures behavioural correlation from shared parameters (same model +0.053 vs cross-developer +0.0001; falls with temperature), and proves single-agent audits are blind to it. Bidding setting | xu2026-collusion-competitive-marginals.pdf |
| 4 | kim2025-correlated-errors | Correlated Errors in Large Language Models | 2025-06-09 | [2506.07962](https://arxiv.org/abs/2506.07962) | Q1, Q2 | **Partly:** shared provider, architecture and similar size predict correlated errors, but accurate models correlate across providers too. Errors, not intentional coordination | kim2025-correlated-errors.pdf (parallel) |
| 5 | najt2026-schelling-steganography-wiretap | Opus's Schelling Steganography Has Amplifiable Secrecy Against Weaker Eavesdroppers | 2026-04-07 | [LW](https://www.lesswrong.com/posts/e5sdgYxYFKqdM6vF4) | Q2 | **Partly, against kinship:** a frontier model from another lab decodes Schelling steganography as well as the encoder's own copy; weaker models of the same lab do worse, so capability matters more than kinship | najt2026-schelling-steganography-wiretap.html |
| 6 | finke2025-parameters-private-channel | How LLMs Could Use Their Own Parameters to Hide Messages | 2025-10-11 | [spylab](https://spylab.ai/blog/steganography/) | Q2, Q1 | **Partly:** no same-model advantage with an external key; some with a self-generated key; a fine-tuned key becomes private | finke2025-parameters-private-channel.html (from spylab; LW GraphQL refused) |
| 7 | pinto2026-calibration-family-overfit | Calibration-Family Overfit: Why Trusted Sabotage Monitors Don't Transfer Across Lineages | 2026-07-06 | [2607.06596](https://arxiv.org/abs/2607.06596) | Q3, Q2 | **Partly:** kinship measured in code-backdoor monitoring (in-lineage advantage +0.172 AUROC; 41% vs 19% caught), but for trusted monitors and detection, not collusion | pinto2026-calibration-family-overfit.pdf (parallel) |
| 8 | aharon2026-tacit-coordination | Tacit Coordination of Large Language Models | 2026-01-28 | [2601.22184](https://arxiv.org/abs/2601.22184) | Q2 | **Partly:** large focal-point study, LLM–LLM and LLM–human; same vs cross-model split must be checked in full | aharon2026-tacit-coordination.pdf |
| 9 | tieman2026-generative-process-diversity | Inferred Generative-Process Diversity Predicts Correlated Failure Across Language Models | 2026-09-03 | [2609.03422](https://arxiv.org/abs/2609.03422) | Q1 | **Partly:** a measurable model distance that predicts correlated failure (38 models); a candidate kinship axis for the follow-up | tieman2026-generative-process-diversity.pdf (parallel) |
| 10 | goel2025-great-models-think-alike | Great Models Think Alike and this Undermines AI Oversight | 2025-02-06 | [2502.04313](https://arxiv.org/abs/2502.04313) | Q1, Q2 | **Partly:** similarity (CAPA) predicts judge favour; mistakes converge with capability | goel2025-great-models-think-alike.pdf (parallel) |
| 11 | cloud2025-subliminal-learning | Subliminal Learning | 2025-07-20 | [2507.14805](https://arxiv.org/abs/2507.14805) | Q1, Q2 | **Partly:** a hidden channel that needs a shared base model; training-time, not inference-time coordination | cloud2025-subliminal-learning.pdf |
| 12 | tang2026-subliminal-through-pretraining | Tracing Subliminal Learning Through Pretraining | 2026-10-22 | [2610.30884](https://arxiv.org/abs/2610.30884) | Q1, Q2 | **Partly, contradicts #11:** transfer survives different initialisation, data, size and architecture (Pythia/OLMo) | tang2026-subliminal-through-pretraining.pdf |
| 13 | blank2026-subliminal-steering-vector | Subliminal Learning Is Steering Vector Distillation | 2026-05-31 | [2606.00995](https://arxiv.org/abs/2606.00995) | Q1 | **Partly:** a mechanism for when shared parameters make a channel private (the model-specific part of a steering vector) | blank2026-subliminal-steering-vector.pdf |
| 14 | saab2026-graph-feedback-cliques | Graph Feedback Controls Consensus and Clique Formation in Open-Weight LM Populations | 2026-07-13 | [2607.12077](https://arxiv.org/abs/2607.12077) | Q2 | **Partly:** mixed-model populations can stay split where the same models agree when grouped; agents communicate | saab2026-graph-feedback-cliques.pdf |
| 15 | keppo2026-fragility-agent-collusion | On the Fragility of AI Agent Collusion | 2026-03-18 | [2603.20281](https://arxiv.org/abs/2603.20281) | Q2 | **Partly:** one point on the distance curve: same family, different size (32B vs 14B) still colludes; other heterogeneity breaks it. Repeated game, prices observed | keppo2026-fragility-agent-collusion.pdf |
| 16 | hayler2026-zero-shot-coordination-llm | Zero-Shot Coordination among LLM Agents | 2026-11-04 | [2611.06409](https://arxiv.org/abs/2611.06409) | Q2 | **Partly:** frontier agents fail zero-shot coordination; a web snippet says one model coordinates with itself on an arbitrary convention that others miss (check in full) | hayler2026-zero-shot-coordination-llm.pdf |
| 17 | ford2026-silent-agreement | Silent Agreement Evaluation | 2026-01-19 | [LW](https://www.lesswrong.com/posts/jgPydSuZFum3CExJQ) | Q2 | **No (same-model only):** a baseline for copies; at chance without reasoning | ford2026-silent-agreement.html |
| 18 | zatuchin2026-no-own-model-premium | A Shared Taste for Model-Written Text: No Detectable Own-Model Premium | 2026-09-30 | [2610.00369](https://arxiv.org/abs/2610.00369) | Q2 | **Partly, against kinship:** no own-model or same-vendor premium in selection, beyond a shared taste for model text | zatuchin2026-no-own-model-premium.pdf |
| 19 | choi2025-interlocutor-awareness | Agent-to-Agent Theory of Mind: Interlocutor Awareness | 2025-06-28 | [2506.22957](https://arxiv.org/abs/2506.22957) | Q2 | **Partly:** models identify same-family partners, a prerequisite for kin-conditioned collusion | choi2025-interlocutor-awareness.pdf |
| 20 | ezaki2026-shared-inputs-random-choice | Shared and structured inputs undermine collective random choice by reasoning AI agents | 2026-10-07 | [2610.09667](https://arxiv.org/abs/2610.09667) | Q1 | **Partly:** when shared inputs yield correlated behaviour, predicted from single-agent tests | ezaki2026-shared-inputs-random-choice.pdf |
| 21 | zanolini2026-correlated-approval-monitors | Correlated Failures of AI Approval Monitors | 2026-10-21 | [2610.29178](https://arxiv.org/abs/2610.29178) | Q1 | **Partly:** shared base model vs shared evidence as causes of joint monitor failure; the measured failures came through evidence | zanolini2026-correlated-approval-monitors.pdf (parallel; my duplicate copy was deleted) |
| 22 | spiliopoulou2025-play-favorites | Play Favorites: Measuring Self-Bias in LLM-as-a-Judge | 2025-08-08 | [2508.06709](https://arxiv.org/abs/2508.06709) | Q2 | **Partly:** family bias after controlling for quality | spiliopoulou2025-play-favorites.pdf |
| 23 | pombal2026-rubric-self-preference | Self-Preference Bias in Rubric-Based Evaluation | 2026-04-08 | [2604.06996](https://arxiv.org/abs/2604.06996) | Q2 | **Partly:** self/family preference on objective code rubrics (LiveCodeBench) | pombal2026-rubric-self-preference.pdf |
| 24 | schaeffer2026-ciaware-bench | CIAware-Bench: Control Intervention Awareness Across Frontier LLMs | 2026-06-09 | [2606.11063](https://arxiv.org/abs/2606.11063) | Q3, Q2 | **Partly:** own vs other-model edits in control settings including BigCodeBench; a small within/cross-family gap (web snippet) | schaeffer2026-ciaware-bench.pdf (parallel) |
| 25 | xiao2026-bootstrapped-monitoring | Bootstrapped Monitoring | 2026-06-10 | [2606.11998](https://arxiv.org/abs/2606.11998) | Q3 | **Partly:** an untrusted monitor from a different model colludes with the agent, but under instruction, not Schelling; BashArena | xiao2026-bootstrapped-monitoring.pdf (parallel) |
| 26 | rose2026-helios-collusion-interpretability | Detecting Multi-Agent Collusion Through Multi-Agent Interpretability | 2026-04-01 | [2604.01151](https://arxiv.org/abs/2604.01151) | Q1 (detection) | **Partly:** activation probes catch collusion that is never put into words; not acausal collusion between kin | rose2026-helios-collusion-interpretability.pdf |
| 27 | chen2026-collusion-causal-estimand | Collusion as a Causal Estimand | 2026 (NeurIPS FAST workshop) | [OpenReview](https://openreview.net/forum?id=cdn0lLDKS4) | Q1 (detection) | **No, but it sharpens the gap:** a channel-based measure of collusion is zero for agents that never communicate, so implicit coordination needs another test | **FAILED** (openreview.net/pdf returned HTTP 403) |
| 28 | bai2025-know-thyself | Know Thyself? On the Incapability and Implications of AI Self-Recognition | 2025-10-03 | [2510.03399](https://arxiv.org/abs/2510.03399) | Q2 | **Partly:** self-recognition near chance; family-level bias | bai2025-know-thyself.pdf |
| 29 | stamand2026-self-generated-text-recognition | Self-Generated Text Recognition: Quality Heuristics, Cross-Task Transfer, and Downstream Bias | 2026-08 | [2608.26159](https://arxiv.org/abs/2608.26159) | Q2 | **Partly:** whether a model tells its own text from other models' depends on format and domain (coding included) | stamand2026-self-generated-text-recognition.pdf (parallel) |
| 30 | sinishaw2026-llms-beat-nash | Do LLMs Beat Nash? | 2026-08-12 | [2608.12547](https://arxiv.org/abs/2608.12547) | Q2 | **No (same-model only):** copies beat Nash in dyads, not in larger teams | sinishaw2026-llms-beat-nash.pdf |
| 31 | jiang2025-artificial-hivemind | Artificial Hivemind | 2025-10-27 | [2510.22954](https://arxiv.org/abs/2510.22954) | Q2 | **Partly:** strong homogeneity between models suggests focal points shared across labs | jiang2025-artificial-hivemind.pdf |
| 32 | zhou2024-shared-imagination | Shared Imagination: LLMs Hallucinate Alike | 2024-07-23 | [2407.16604](https://arxiv.org/abs/2407.16604) | Q2 | **Partly:** a shared concept space across models from different labs, relevant to conceptual winks across kin | zhou2024-shared-imagination.pdf |
| 33 | bugaud2026-hidden-clones-family-bias | Hidden Clones: Family Bias in VLM Ensembles | 2026-03-17 | [2603.17111](https://arxiv.org/abs/2603.17111) | Q1 | **Partly:** family-correlated errors (vision-language models) | bugaud2026-hidden-clones-family-bias.pdf |
| 34 | chong2026-minority-game-herding | Crowded at the Frontier: Herding among LLM Agents | 2026-11-27 | [2611.36764](https://arxiv.org/abs/2611.36764) | Q1 | **Partly:** copies of a frontier model herd; pilot scale | chong2026-minority-game-herding.pdf |
| 35 | cao2026-ai-monoculture-pricing | Supracompetitive Pricing Under AI Monoculture | 2026-01-03 | [2601.01279](https://arxiv.org/abs/2601.01279) | Q1 | **Partly (formal only):** a shared model yields coordination through a phase transition; diverse providers remove it | cao2026-ai-monoculture-pricing.pdf |
| 36 | ihle2025-llm-schelling-experiment | Can LLMs Coordinate? A Simple Schelling Point Experiment | 2025-10-15 | [LW](https://www.lesswrong.com/posts/fpdjaF7kdtcvmhhfE) | Q2 | **No:** cross-lab matching only, no same-model baseline | ihle2025-llm-schelling-experiment.html |
| 37 | kindred2025-schelling-agentic-loops | Schelling Coordination via Agentic Loops | 2025-06-03 | [LW](https://www.lesswrong.com/posts/vqxExZvDjkphqG6zH) | Q2 | **No (same-model only):** limited coordination of copies in an untrusted-monitoring framing | kindred2025-schelling-agentic-loops.html |

## Are Q1–Q3 still open? (from abstracts only)

**Q1 is partly answered.** For *unintended* correlated behaviour there is now direct evidence on when shared parameters matter. Same provider or architecture raises error correlation, but accuracy raises it across providers too (Kim 2025, Goel 2025). A distance measure predicts correlated failure (Tieman 2026). Two deployments of one model carry a small, measurable correlation that is absent across developers and falls with temperature (Xu 2026). Shared inputs drive correlated choices (Ezaki 2026). The subliminal-learning line is split on whether a hidden channel needs a shared base: Cloud 2025 and Blank 2026 say it does, Tang 2026 finds transfer without one. **Detecting *implicit, intentional* coordination is still open.** Rose 2026 detects collusion from activations, but the collusion was instructed or emergent and involved a channel. Chen 2026 shows that a channel-based measure of collusion is zero when agents never interact. Xu 2026 proves that single-agent audits are blind to this coupling. The full reads must check whether Xu's correlation measure and Tieman's distance carry over to a writer–checker pair with intent.

**Q2 is partly answered for "same vs different", open for the graded curve.** Two recent papers report that copies coordinate better than mixed pairs without communicating. Tan 2026 finds that mixed swarms form separate communities and collude less. Shirnin 2026 finds cross-architecture coordination consistently weaker. Saab 2026, where agents do communicate, points the same way. There is real counter-evidence. Frontier models from different labs decode each other's Schelling steganography as well as their own copies do (Najt 2026). An external key gives no same-model advantage (Finke 2025). Outputs from different labs converge strongly (Jiang 2025, Zhou 2024). There is no own-model premium in selection (Żatuchin 2026). So capability may matter as much as kinship. **No abstract reports a graded curve** (same model → same family, other size → other family → other lab) in one design. Keppo 2026 adds one point (same family, other size: still colludes), but in a repeated game where prices are observed. The full reads must check which models Tan and Shirnin paired, whether any pair is same-family, and how big the gaps are.

**Q3 is still open.** No abstract reports Schelling coordination or collusion without a pre-agreed signal between *different* models as writer and checker in untrusted monitoring or code. The nearest work is as follows. Pinto 2026 finds a kinship effect on code-backdoor *detection* by trusted monitors, with in-lineage monitors catching more. Xiao 2026 tests cross-model untrusted monitors that are *instructed* to collude. Schaeffer 2026 compares own vs other-model edits, including on BigCodeBench. Shirnin 2026 is a text signalling game. kaszewski2026, already in the repo, remains the only code-monitor kinship test found, and it does not test collusion. The full reads must check Xiao's and Tan's setups for any cross-model pairing that comes close to the follow-up, and Hayler 2026 for cross-play numbers.
