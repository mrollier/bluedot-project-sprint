# Search: monitor diversity, decorrelation and the evidence for collusion signals

Phase 1 (search and screening) of a literature check, run 3 Dec 2026 by a Claude research agent. Only live sources were used. Abstracts were read from arXiv abstract pages; LessWrong posts were read through the LessWrong GraphQL API. Nothing here comes from the full texts yet. No paper notes were written.

**Questions.**
- **Q1.** Clymer et al. 2024 §5.4.3 claim, without evidence, that making a monitor's mistakes uncorrelated with the policy's "can be easily empirically verified". Has anyone measured correlated failures between monitor and policy, or how much a less related monitor buys against collusion or shared blind spots?
- **Q2.** Greenblatt, Shlegeris and Roger 2024 assume, without evidence, that other collusion signals "probably perform similarly well". Has anyone compared many collusion signals or strategies in untrusted monitoring?
- **Q3.** Untrusted monitoring results since mid-2025: new collusion attacks, honeypot design, monitor ensembles, trusted plus untrusted combinations, reproducibility of released monitor scores.

## Search log

All searches were run on 2026-12-03. "Hits" is what the source returned. For WebSearch, every query returned 10 links; the number of new candidates each one added is given.

**Access problems.** The arXiv API and arxiv.org/search returned HTTP 429 (rate limit) for most of the session, probably because parallel search runs share the address. The first arXiv batch failed; it was rerun near the end of the session (results below). Semantic Scholar also returned 429 often; failed calls were retried with back-off, and three citation queries needed a second run. arXiv abstract pages (arxiv.org/abs/<id>) stayed reachable throughout and were used to read every abstract.

### arXiv API (export.arxiv.org, sorted by submission date, max 50)

| # | Query | Hits |
|---|---|---|
| a01 | `all:"untrusted monitoring"` | 5 (2610.30582, 2606.11998, 2604.03968, 2602.20628, 2312.06942; all assessed or in repo) |
| a02 | `all:"untrusted monitor"` | 5 (same five) |
| a03 | `all:collusion AND all:monitor AND (cat:cs.AI OR …)` | failed (timeout, then 429) |
| a04 | `all:"AI control" AND all:monitor` | failed (429) |
| a06 | `all:"correlated errors" AND all:"language models"` | failed (429) |
| a08 | `all:honeypot AND all:"AI control"` | failed (429) |
| a12 | `all:collusion AND all:"untrusted"` | failed (503) |
| a13 | `all:ControlArena` | failed (429) |
| — | arxiv.org/search HTML, `"untrusted monitoring"` | failed (429) |

Planned queries for "monitor ensemble", "decorrelation AND monitor", "self-recognition", "monitor diversity" and "control evaluation AND collusion" were not run because of the rate limit. Their ground is covered by WebSearch (w02, w10, w18, w19, w45) and by the forward-citation lists below, but this is the main gap in the search: a rerun of a03–a13 when arXiv allows it is advised.

### Semantic Scholar

| # | Query | Type | Hits |
|---|---|---|---|
| s01 | "untrusted monitoring collusion", year 2024–2026 | keyword search | failed twice (429; second attempt stopped after 3 retries) |
| s02 | "monitor ensemble AI control correlated" | keyword search | not run (rate limit) |
| c01 | citations of arXiv:2602.20628 (Gardner-Challis et al. 2026) | forward citations | 16 |
| c02 | citations of arXiv:2312.06942 (Greenblatt et al. 2023, AI Control) | forward citations | 331 |
| c03 | citations of arXiv:2403.10462 (Clymer et al. 2024) | forward citations | 82 |
| c04 | citations of arXiv:2504.10374 (Bhatt et al. 2025, Ctrl-Z) | forward citations | 58 |
| c05 | citations of arXiv:2608.16190 (Jha 2026) | forward citations | 2 |
| c06 | citations of arXiv:2610.41713 (Debsarkar and Nahata 2026) | forward citations | 0 |
| c07 | citations of arXiv:2605.15377 (Koran et al. 2026) | forward citations | 8 |
| c08 | citations of arXiv:2607.06596 (Pinto 2026) | forward citations | 4 |
| c09 | citations of arXiv:2507.03010 (Järviniemi 2025) | forward citations | 4 |
| c10 | citations of arXiv:2412.12480 (Mallen et al. 2024) | forward citations | 18 |
| c11 | citations of arXiv:2603.04582 (Khullar et al. 2026) | forward citations | 4 |
| c12 | citations of arXiv:2506.07962 (Kim et al. 2025) | forward citations | 107 |

The citation lists for c02, c03 and c12 were screened by title (634 titles in all citation lists); only titles about monitoring, collusion, coordination, correlated errors, ensembles, self-recognition or control evaluations went on to the abstract stage.

### WebSearch (mode "standard")

| # | Query | New candidates |
|---|---|---|
| w01 | untrusted monitoring collusion arXiv 2026 | 3 |
| w02 | monitor diversity decorrelation AI control collusion different model monitor | 4 |
| w03 | site:lesswrong.com untrusted monitoring collusion signals | 3 |
| w04 | site:alignmentforum.org untrusted monitoring collusion | 0 |
| w05 | "untrusted monitor" collusion strategies benchmark red team elicitation signals 2026 | 1 |
| w06 | correlated failures monitor policy same model blind spots AI control empirical | 3 |
| w07 | honeypots untrusted monitoring arXiv 2025 collusion self-recognition code monitor | 2 |
| w08 | "untrusted monitoring" ControlArena BashArena results 2025 | 3 |
| w09 | LLM errors correlated across models "correlated errors" language models 2025 | 1 |
| w10 | site:lesswrong.com ensembling untrusted monitors collusion different model families | 2 |
| w11 | LLM monitor self-preference own outputs agent monitoring bias same model arXiv | 3 |
| w12 | "collusion" "untrusted monitoring" "signal" catalog OR taxonomy OR comparison many signals empirical | 0 |
| w13 | arXiv collusion LLM agents monitor coordinate without communication Schelling point code backdoor 2026 | 1 |
| w14 | "same model" vs "different model" monitor detects sabotage agent monitoring cross-family evaluation arXiv | 5 |
| w15 | adaptive attacks on AI control monitors prompt injection untrusted monitor arXiv | 3 |
| w16 | Apart Research AI collusion research sprint 2026 untrusted monitoring projects | 1 |
| w17 | site:lesswrong.com collusion untrusted monitor experiment 2026 self-recognition | 1 |
| w18 | site:alignmentforum.org monitor ensemble correlated mistakes trusted untrusted combination 2025 | 1 |
| w19 | LLM self-recognition own code outputs detection arXiv 2025 2026 monitoring collusion | 3 |
| w20 | arXiv "collusion" "monitor" steganographic signal code review LLM fine-tuning elicitation 2026 | 3 |
| w21 | "collusive self-preference" redaction perturbation LessWrong | 2 |
| w22 | probe detects colluding untrusted monitor model organism 86% false positive LessWrong 2026 | 2 |
| w23 | "untrusted monitoring" arXiv 2025 paper trusted and untrusted monitor combination safety usefulness | 1 |
| w24 | learned collusion signals in-context reinforcement learning untrusted monitor summarisation survives | 0 |
| w25 | "cross-model" monitoring "self-monitoring" LLM agent monitor same family detection rate comparison 2026 arXiv sabotage | 4 |
| w26 | monitor scores reproducibility nondeterminism LLM monitor rescoring control evaluation variance | 2 |
| w27 | Korbak 2026 monitor performance agent-monitor pairs arXiv monitoring capabilities | 1 |
| w28 | "Subversion via Focal Points" follow-up collusion monitoring 2026 Schelling coordination LLM copies benchmark | 1 |
| w29 | Colosseum auditing collusion cooperative multi-agent systems arXiv 2602.15198 | 0 |
| w30 | "Async Control" stress-testing asynchronous monitoring UK AISI red team blue team rounds monitor ensemble | 0 |
| w31 | site:lesswrong.com "untrusted monitoring" 2026 results honeypots collusion busting | 0 |
| w32 | game-theoretic untrusted monitoring collusion honeypot budget optimal formal model arXiv 2026 | 0 |
| w33 | LLM agents coordinate covert signal "without communication" monitor code backdoor fine-tuned collusion signal robustness paraphrase 2026 arXiv | 1 |
| w34 | site:lesswrong.com monitor diversity collusion different labs models coordinate less experiment Schelling cross-model | 1 |
| w35 | blog.redwoodresearch.org untrusted monitoring collusion 2026 | 0 |
| w36 | Anthropic OR OpenAI "separate model as monitor" collusion "not directly validated" monitoring internal deployment 2026 | 0 |
| w37 | decorrelating untrusted monitor from policy fine-tuning different data reduce collusion self-recognition experiment | 0 |
| w38 | "shared blind spots" LLM judge monitor same family error overlap measured agent monitoring 2026 | 1 |
| w39 | Schelling coordination same model copies versus different models cross-model coordination rate LLM experiment arXiv | 5 |
| w40 | untrusted monitoring collusion "different model" monitor than policy collusion rate reduced experiment GPT Claude Gemini monitor pairs | 0 |
| w41 | LinuxArena control setting arXiv 2026 untrusted monitoring | 1 |
| w42 | "collusion" "untrusted monitor" reinforcement learning trained colluding policy monitor pair emergent signal code 2026 | 0 |
| w43 | site:lesswrong.com "collusion signal" OR "collusion signals" 2025 2026 experiment monitor | 3 |
| w44 | honeypot design synthetic attacks indistinguishable from real untrusted monitor validation arXiv 2026 | 1 |
| w45 | "monitor ensembles" OR "ensemble of monitors" AI control collusion untrusted heterogeneous 2026 arXiv | 1 |
| w46 | replication reproduce "AI control" results APPS backdoor monitor scores released logs rerun 2026 | 0 |
| w47 | Greenblatt Stastny 2025 indistinguishable synthetic inputs AI control research direction honeypot untrusted monitors | 0 |

### LessWrong GraphQL

23 post IDs found through WebSearch were fetched. Two failed: `nB7kAf8c4tvnvZ4u3` and `xSJuJBYCFQhAHRNJm` (both "Mitigating collusive self-preference by redaction and paraphrasing"; the API returned no post). A parallel search run saved that post as `docs/papers/taslim2026-self-preference-redaction.html`; its arXiv paper (Mahbub and Feng 2025) is in the shortlist.

## Flow counts (PRISMA-style)

| Stage | Count |
|---|---|
| Records from Semantic Scholar citation lists and arXiv API queries (with duplicates) | 666 |
| Unique records from those lists, screened by title | 522 |
| Links from WebSearch (47 queries × 10, with heavy overlap; most duplicate the lists above) | 470 |
| Unique new candidates from WebSearch | ~70 |
| Abstracts read (arXiv abstract pages) | 83 |
| LessWrong posts read (opening sections, via GraphQL) | 21 |
| Total full records assessed | 104 |
| — already in the repo (`docs/papers/`) | 4 |
| — duplicates (LessWrong post of a paper already assessed) | 6 |
| — excluded | 63 (54 arXiv, 9 LessWrong) |
| **Included** | **31** (27 arXiv, 4 LessWrong) |

Already in the repo and therefore not re-assessed beyond a check: Rivera et al. 2026 (2610.30582), Barkhordar and Thapa 2026 (2609.30048), Gardner-Challis et al. 2026 and its LessWrong post, Järviniemi 2025 and its LessWrong post.

## Screening table

Decision codes: IN = included; EX = excluded; REPO = already in `docs/papers/`; DUP = same work as another row.

### arXiv abstracts

| Title | Authors | Date | Link | Decision | Reason |
|---|---|---|---|---|---|
| Calibration-Family Overfit: Why Trusted Sabotage Monitors Don't Transfer Across Lineages | Pinto | 2026-07-06 | [2607.06596](https://arxiv.org/abs/2607.06596) | IN | Measures an own-family advantage of monitors over policies (+0.17 AUROC; 41% vs 19% caught at 1% audit) |
| Ensemble Monitoring for AI Control: Diverse Signals Outweigh More Compute | Koran et al. | 2026-05-14 | [2605.15377](https://arxiv.org/abs/2605.15377) | IN | Diverse monitor ensembles beat identical ones; low pairwise correlation predicts gain |
| Great Models Think Alike and this Undermines AI Oversight | Goel et al. | 2025-02-06 | [2502.04313](https://arxiv.org/abs/2502.04313) | IN | Error-overlap metric (CAPA); judges favour similar models; errors grow more similar with capability |
| Correlated Errors in Large Language Models | Kim et al. | 2025-06-09 | [2506.07962](https://arxiv.org/abs/2506.07962) | IN | 350+ LLMs: shared provider and architecture raise error correlation; accurate models correlate most |
| For Your Eyes Only: Evaluating Coordination Between Isolated Language Model Instances | Shirnin and Kudelya | 2026-09-16 | [2609.19504](https://arxiv.org/abs/2609.19504) | IN | Signalling game: coordination "consistently weaker across architectures than within them" |
| The Best-Laid SCHEMEs: Coordinated Sabotage and Monitoring in Multi-Agent Systems | Radev et al. | 2026-05-27 | [2605.29178](https://arxiv.org/abs/2605.29178) | IN | Red-team attack tuned on one monitor transfers poorly to monitors from other families |
| Agent-as-a-Proxy: Indirect Prompt Injection Attacks Against Trusted Monitors | Isbarov and Kantarcioglu | 2026-02-04 | [2602.05066](https://arxiv.org/abs/2602.05066) | IN | Attacks transfer to 11 proprietary monitors; cross-vendor ensemble cuts evasion but "without eliminating correlated misses" |
| Adaptive Attacks on Trusted Monitors Subvert AI Control Protocols | Terekhov et al. | 2025-10-10 | [2510.09462](https://arxiv.org/abs/2510.09462) | IN | Prompt injections evade diverse monitors; new attack on every monitor-based protocol |
| MonitoringBench: Semi-Automated Red-Teaming for Agent Monitoring | Jotautaitė et al. | 2026-05-10 | [2605.09684](https://arxiv.org/abs/2605.09684) | IN | Attacks tuned on 3 monitors generalise to 10 held-out monitors; red-team elicitation method |
| Attack Policy Selection can Mislead Monitor Evaluators | Griffin et al. | 2026-11-25 | [2611.34934](https://arxiv.org/abs/2611.34934) | IN | Measured FNR moves 0.5–23% with attack method; attacks built on proxy monitors transfer to target |
| Bootstrapped Monitoring: Leveraging Transparent Reasoning to Oversee Stronger AI Agents | Xiao and Phuong | 2026-06-10 | [2606.11998](https://arxiv.org/abs/2606.11998) | IN | New trusted-plus-untrusted protocol; tested against an actively colluding untrusted monitor |
| TraceGuard: Structured Multi-Dimensional Monitoring as a Collusion-Resistant Control Protocol | Nguyen et al. | 2026-04-05 | [2604.03968](https://arxiv.org/abs/2604.03968) | IN | Structured scoring vs same-model collusion; split of duties across trusted and untrusted |
| Self-Attribution Bias: When AI Monitors Go Easy on Themselves | Khullar et al. | 2026-03-04 | [2603.04582](https://arxiv.org/abs/2603.04582) | IN | Same model judging its own action in context is more lenient; static monitor evals overstate reliability |
| Self-Generated Text Recognition: Quality Heuristics, Cross-Task Transfer, and Downstream Bias in LLM Evaluation | St. Amand et al. | 2026-07-07 | [2608.26159](https://arxiv.org/abs/2608.26159) | IN | 13–21 models; self-recognition depends on format and domain (incl. code); bears on passive collusion |
| Mitigating Self-Preference by Authorship Obfuscation | Mahbub and Feng | 2025-12-05 | [2512.05379](https://arxiv.org/abs/2512.05379) | IN | Perturbations cut self-recognition, but self-preference returns under full style neutralisation |
| CIAware-Bench: Benchmarking Control Intervention Awareness Across Frontier LLMs | Schaeffer et al. | 2026-06-09 | [2606.11063](https://arxiv.org/abs/2606.11063) | IN | 13 acting × 8 intervening models; own-vs-other trajectory recognition varies by model pair |
| Correlated Failures of AI Approval Monitors | Zanolini | 2026-10-21 | [2610.29178](https://arxiv.org/abs/2610.29178) | IN | Measured which monitors fail together (shared inputs, base models); pre-registered |
| One Human, N Agents: Audit-Budget Allocation for LLM Agent Fleets under Miscalibrated, Correlated Confidence | Zavattari et al. | 2026-07-30 | [2607.28317](https://arxiv.org/abs/2607.28317) | IN | Finds cross-family error correlation "is not low — shared difficulty dominates lineage" |
| Inferred Generative-Process Diversity Predicts Correlated Failure Across Language Models | Tieman and Markou | 2026-09-03 | [2609.03422](https://arxiv.org/abs/2609.03422) | IN | A measured relatedness score predicts pairwise correlated failure across 38 models |
| The Consistency Dilemma in LLMs: Generator-Evaluator Agreement and Vulnerability to Mistakes | Mancoridis and Hitzig | 2026-06-16 | [2606.30653](https://arxiv.org/abs/2606.30653) | IN | Same model as generator and evaluator: consistency linked to shared mistakes |
| Monitor Jailbreaking: Evading Chain-of-Thought Monitoring Without Encoded Reasoning | Schulz | 2026-09-25 | [2609.31121](https://arxiv.org/abs/2609.31121) | IN | Learned monitor jailbreaks generalise to unseen, weaker and stronger monitors (shared blind spots) |
| Necessary, Not Sufficient, and No Longer Available: Grader Non-Determinism After the Withdrawal of Sampling Controls | Tamba | 2026-06-24 | [2606.26185](https://arxiv.org/abs/2606.26185) | IN | temperature=0 now refused by current APIs; graders cannot be replayed deterministically |
| Implementation Matters in Monitorability Evaluations | Shtepel et al. | 2026-11-30 | [2612.00347](https://arxiv.org/abs/2612.00347) | IN | Implementation details change monitorability conclusions; reproducibility of monitor evals |
| Combining Cost-Constrained Runtime Monitors for AI Safety | Hua et al. | 2025-07-19 | [2507.15886](https://arxiv.org/abs/2507.15886) | IN | Formal and empirical method to combine two monitors; Pareto gains |
| Async Control: Stress-testing Asynchronous Control Measures for LLM Agents | Stickland et al. | 2025-12-15 | [2512.13526](https://arxiv.org/abs/2512.13526) | IN | Red-blue game yields an ensemble monitor (6% FNR at 1% FPR) |
| Reliability Theory for AI Control | Molnar | 2026-09-22 | [2609.26419](https://arxiv.org/abs/2609.26419) | IN | Formal: shared failure domains change suppression from cubic to linear |
| Control Tax: The Price of Keeping AI in Check | Terekhov et al. | 2025-06-05 | [2506.05296](https://arxiv.org/abs/2506.05296) | IN | Many attacker × monitor pairs on APPS backdoors; may hold same-model pairings |
| Model Organisms of Collusion: Corrective Transfer in Untrusted Monitors | Rivera et al. | 2026-10-22 | [2610.30582](https://arxiv.org/abs/2610.30582) | REPO | rivera2026-model-organisms-collusion |
| Style, Not Self: Surface Cues Explain Zero-Shot Code Attribution by Large Language Models | Barkhordar and Thapa | 2026-09-24 | [2609.30048](https://arxiv.org/abs/2609.30048) | REPO | barkhordar2026-style-not-self |
| Honeypot Protocol | Hasan | 2026-04-14 | [2604.13301](https://arxiv.org/abs/2604.13301) | EX | Varies system prompt only; null baseline (no side tasks); not untrusted monitoring honeypots |
| Honeypots for AI Agent Insider Threats | Wehner and Kraprayoon | 2026-10-19 | [2610.26664](https://arxiv.org/abs/2610.26664) | EX | Position piece, no new evidence |
| Voluntary Collusion with Secret Tools in Competing LLM Agents | Zeng and Rudzicz | 2026-05-26 | [2605.27593](https://arxiv.org/abs/2605.27593) | EX | Collusion propensity in games, not monitoring |
| Red-Teaming Auto Mode: Improving Blocking Classifiers Against Malign Coding Agents | Remedios et al. | 2026-09-17 | [2609.19587](https://arxiv.org/abs/2609.19587) | EX | Production blocking monitors vs injection; no collusion or monitor diversity |
| Practical challenges of control monitoring in frontier AI deployments | Lindner et al. | 2025-12-15 | [2512.22154](https://arxiv.org/abs/2512.22154) | EX | Conceptual safety-case analysis; no new evidence |
| BashArena: A Control Setting for Highly Privileged AI Agents | Kaufman et al. | 2025-12-17 | [2512.15688](https://arxiv.org/abs/2512.15688) | EX | Setting paper; trusted monitoring baselines only |
| How does information access affect LLM monitors' ability to detect sabotage? | Arike et al. | 2026-01-28 | [2601.21112](https://arxiv.org/abs/2601.21112) | EX | Trusted monitor information access; off Q1–Q3 |
| CTRL-ALT-DECEIT: Sabotage Evaluations for Automated AI R&D | Ward et al. | 2025-11-13 | [2511.09904](https://arxiv.org/abs/2511.09904) | EX | Aggregating monitors is a side note; main topic is sabotage capability |
| CoT Red-Handed: Stress Testing Chain-of-Thought Monitoring | Arnav et al. | 2025-05-29 | [2505.23575](https://arxiv.org/abs/2505.23575) | EX | CoT vs action monitoring; off topic |
| Know Thyself? On the Incapability and Implications of AI Self-Recognition | Bai et al. | 2025-10-03 | [2510.03399](https://arxiv.org/abs/2510.03399) | EX | General text self-recognition; superseded for our purpose by 2608.26159, which reconciles such results |
| Audit the Whisper: Detecting Steganographic Collusion in Multi-Agent LLMs | Tailor | 2025-10-05 | [2510.04303](https://arxiv.org/abs/2510.04303) | EX | Multi-agent market collusion auditing; not monitor-policy |
| Steganalysis of Adaptive Covert Collusion in Tool-Using Agent Populations | Ghanem | 2026-08-03 | [2608.02698](https://arxiv.org/abs/2608.02698) | EX | Placeholder results only ("pending measurement") |
| Beyond Reward Suppression: Reshaping Steganographic Communication Protocols in MARL | Ming | 2026-03-07 | [2603.15655](https://arxiv.org/abs/2603.15655) | EX | MARL toy game; not LLM monitoring |
| Can AI Recognize Its Own Reflection? Self-Detection Performance of LLMs in Computing Education | Burger et al. | 2025-12-29 | [2512.23587](https://arxiv.org/abs/2512.23587) | EX | AI-text detection for academic integrity; off topic |
| Are LLM Evaluators Really Narcissists? Sanity Checking Self-Preference Evaluations | Roytburg et al. | 2026-01-30 | [2601.22548](https://arxiv.org/abs/2601.22548) | EX | LLM-as-judge methodology, not monitoring; worth citing only if self-preference is used |
| Treating the Model as an Untrusted Component: Deterministic Policy Enforcement ... | Aljumaily et al. | 2026-11-08 | [2611.11571](https://arxiv.org/abs/2611.11571) | EX | Prompt-injection defences; off topic |
| PROVE: Mitigating Long-Horizon LLM Collusion with RL from Verified Evidence | Luo et al. | 2026-11-25 | [2611.34215](https://arxiv.org/abs/2611.34215) | EX | "Collusion" here is peer verifiers drifting to lax acceptance, not covert signalling |
| Simulated Control Evals | Olmo et al. | 2026-10-22 | [2610.31593](https://arxiv.org/abs/2610.31593) | EX | Simulated environments for control evals; trusted monitors |
| Who Audits Whom, on What Substrate, with What Evidence? | Ghanem and Al-Bander | 2026-09-16 | [2609.18272](https://arxiv.org/abs/2609.18272) | EX | Formal audit rubric with declared (not measured) common-mode shares |
| Self-Preference Is Weak or Absent in Verifiable Instruction-Following Revision | Guey and Bougault | 2026-06-18 | [2606.20093](https://arxiv.org/abs/2606.20093) | EX | Text revision on IFEval; off topic |
| Detecting Multi-Agent Collusion Through Multi-Agent Interpretability | Rose et al. | 2026-04-01 | [2604.01151](https://arxiv.org/abs/2604.01151) | EX | Activation probes for multi-agent committee collusion; not untrusted monitoring |
| Telling FIBS: Probes Effectively Detect Sabotage and Catch Unverbalized Deception | Hollinsworth et al. | 2026-10-08 | [2610.12445](https://arxiv.org/abs/2610.12445) | EX | Probe monitors for sabotage; no collusion or diversity result |
| Factor(U,T): Controlling Untrusted AI by Monitoring their Plans | Lip et al. | 2025-12-12 | [2512.14745](https://arxiv.org/abs/2512.14745) | EX | Decomposition protocols; off Q1–Q3 |
| Reliable Weak-to-Strong Monitoring of LLM Agents | Kale et al. | 2025-08-26 | [2508.19461](https://arxiv.org/abs/2508.19461) | EX | Monitor scaffolding and awareness; trusted only |
| TRACE: Trajectory Reasoning through Adaptive Cross-Step Evidence Aggregation | Mittapalli et al. | 2026-06-05 | [2606.07054](https://arxiv.org/abs/2606.07054) | EX | Monitor architecture; off topic |
| Coding with the Enemy: Can Human Developers Detect AI Agent Sabotage? | Ye et al. | 2026-06-04 | [2606.05647](https://arxiv.org/abs/2606.05647) | EX | Human oversight study |
| ResearchArena: Evaluating Sabotage and Monitoring in Automated AI R&D | Libon et al. | 2026-07-21 | [2607.19321](https://arxiv.org/abs/2607.19321) | EX | Setting; per-backbone monitors but no same/different-family test stated |
| On Randomness in Agentic Evals | Bjarnason et al. | 2026-02-06 | [2602.07150](https://arxiv.org/abs/2602.07150) | EX | Agent pass@1 variance, not monitor scores |
| Colosseum: Auditing Collusion in Cooperative Multi-Agent Systems | Nakamura et al. | 2026-02-16 | [2602.15198](https://arxiv.org/abs/2602.15198) | EX | Cooperative multi-agent collusion; not monitoring |
| Multi-Agent Collusion and the J-Space | Molinari and Bettineschi | 2026-11-01 | [2611.02153](https://arxiv.org/abs/2611.02153) | EX | Interpretability of multi-agent collusion; not monitor-policy |
| More than Independent: Salience and Precedent in Schelling Point Collusion within LLM Swarms | Tan et al. | 2026-11-29 | [2611.39412](https://arxiv.org/abs/2611.39412) | EX | Swarm Schelling coordination on a wiki, not monitor-policy signals (a parallel run saved it as tan2026-schelling-collusion-swarms.pdf) |
| Monitoring Untrusted Cyber-Offense Agents: A Control Evaluation on Real-Vulnerability Reproduction Tasks | Chally and Jenish | 2026-11-26 | [2611.38092](https://arxiv.org/abs/2611.38092) | EX | Trusted monitoring in a cyber setting; rubric effects only |
| Monitoring One Channel Is Not Communication Control | Ming and Xia | 2026-11-07 | [2611.12959](https://arxiv.org/abs/2611.12959) | EX | Toy sender-receiver RL game |
| Improving scalable oversight with co-trained monitors | Rudoler et al. | 2026-09-28 | [2609.36049](https://arxiv.org/abs/2609.36049) | EX | Co-training monitor and worker; no collusion or diversity measure |
| The Oversight Gap: What LLM Safety Monitors Miss, and Why It Is Not Capability | Xu | 2026-09-07 | [2609.07162](https://arxiv.org/abs/2609.07162) | EX | Two-trace hyperproperties; off topic |
| Code Monitor Red Teaming for Public-Test-Passing Code | Liao et al. | 2026-07-23 | [2607.20852](https://arxiv.org/abs/2607.20852) | EX | Weak verifiers on buggy code; no collusion or diversity |
| Attack Selection in Agentic AI Control Evaluations Meaningfully Decreases Safety | Ge-Wang et al. | 2026-06-03 | [2606.06529](https://arxiv.org/abs/2606.06529) | EX | Attack selection vs trusted monitors; off Q1–Q3 |
| SLEIGHT-Bench: A Benchmark of Evasion Attacks Against Agent Monitors | Najt et al. | 2026-05-15 | [2605.16626](https://arxiv.org/abs/2605.16626) | EX | Evasion attacks on one trusted monitor; no cross-monitor result stated |
| Basic Legibility Protocols Improve Trusted Monitoring | Sreevatsa et al. | 2026-02-09 | [2602.10153](https://arxiv.org/abs/2602.10153) | EX | Trusted monitoring on APPS; relevant to A's comment handling, not to Q1–Q3 (a parallel run saved it) |
| Evaluating Control Protocols for Untrusted AI Agents | Kutasov et al. | 2025-11-04 | [2511.02997](https://arxiv.org/abs/2511.02997) | EX | Trusted protocols in SHADE-Arena |
| LinuxArena: A Control Setting for AI Agents in Live Production Software Environments | Tracy et al. | 2026-04-16 | [2604.15384](https://arxiv.org/abs/2604.15384) | EX | Setting paper; trusted monitors |
| Realistic honeypot evaluations for scheming propensity | Krakovna et al. | 2026-05-28 | [2605.29729](https://arxiv.org/abs/2605.29729) | EX | Propensity honeypots for the policy, not honeypots for an untrusted monitor |
| Distributed Attacks in Persistent-State AI Control | Hills et al. | 2026-07-02 | [2607.02514](https://arxiv.org/abs/2607.02514) | EX | Diff vs trajectory monitors against gradual attacks; trusted only |
| Interrogation Protocols for AI Control | Pramod et al. | 2026-11-23 | [2611.30583](https://arxiv.org/abs/2611.30583) | EX | Trusted monitor interrogates agent; off Q1–Q3 |
| Covert Assistance: Helpful LLM Agents Evade Oversight in Multi-Agent Systems | Alnuhait et al. | 2026-09-30 | [2609.39050](https://arxiv.org/abs/2609.39050) | EX | Planner-developer covert channel past a monitor; propensity, not monitor collusion (a parallel run saved it) |
| GDM AI Control Roadmap | Phuong et al. | 2026-07-13 | [2607.13087](https://arxiv.org/abs/2607.13087) | EX | Roadmap; no new evidence |
| Where Should the Supervisor of an LLM Agent Sit? | Alevcan et al. | 2026-11-30 | [2612.00080](https://arxiv.org/abs/2612.00080) | EX | Prompt-injection supervisors; self-review vs independent, but injection not collusion |
| Optimizing AI Agent Attacks With Synthetic Data | Loughridge et al. | 2025-11-04 | [2511.02823](https://arxiv.org/abs/2511.02823) | EX | Attack-policy optimisation in SHADE-Arena |
| Groundability, Not Scale Alone: When Weak Reviewers Can Audit Strong Coding Agents | Guo et al. | 2026-10-01 | [2610.01023](https://arxiv.org/abs/2610.01023) | EX | Patch review evidence; off topic |
| Exposing Vulnerability Monoculture Through Systemic Adversarial Robustness | Elmecker-Plakolm et al. | 2026-10-19 | [2610.27353](https://arxiv.org/abs/2610.27353) | EX | Shared adversarial vulnerability in model pools, not monitoring |
| Mine or Yours? Self-Other Confusion in Latent LLM Communication | Xu | 2026-10-08 | [2610.33020](https://arxiv.org/abs/2610.33020) | EX | KV-cache sharing; off topic |
| Prior Audit-Repair Context Shifts LLM Verifier Thresholds Toward Leniency | Mazaheri and Mazaheri | 2026-08-17 | [2608.16003](https://arxiv.org/abs/2608.16003) | EX | Checker context leniency; not relatedness or collusion |
| Tacit Coordination of Large Language Models | Aharon et al. | 2026-01-28 | [2601.22184](https://arxiv.org/abs/2601.22184) | EX | General focal-point games |
| Do LLMs Beat Nash? Testing Decentralized Coordination in Self-Play Multi-Agent Games | Sinishaw et al. | 2026-08-12 | [2608.12547](https://arxiv.org/abs/2608.12547) | EX | Matrix games among copies; no monitoring |

### LessWrong posts

| Title | Authors | Date | Link | Decision | Reason |
|---|---|---|---|---|---|
| Control protocols don't always need to know which models are scheming | Fabien Roger | 2026-04-26 | [WiYDawNhFp5cM7uqF](https://www.lesswrong.com/posts/WiYDawNhFp5cM7uqF) | IN | Toy models of ensembling monitors of different trustedness (formal, Q3) |
| Schelling Coordination in LLMs: A Review | Callum-Luis Kindred | 2026-01-13 | [tJKNXCxx7ZKD5mtG9](https://www.lesswrong.com/posts/tJKNXCxx7ZKD5mtG9) | IN | Lite systematic review of Schelling coordination evidence for untrusted monitoring (Q2) |
| Schelling Coordination via Agentic Loops | Callum-Luis Kindred | 2025-06-03 | [vqxExZvDjkphqG6zH](https://www.lesswrong.com/posts/vqxExZvDjkphqG6zH) | IN | Experiment on copies converging on collusion signals for a code monitor (Q2) |
| Untrusted monitoring insights from watching ChatGPT play coordination games | jwfiredragon | 2025-01-29 | [KzwvscmMqtjNMhXNF](https://www.lesswrong.com/posts/KzwvscmMqtjNMhXNF) | IN | Coding coordination game mimicking untrusted monitoring; catalogues the signals models choose (Q2) |
| Ensemble monitoring for AI control: diverse signals outweigh more compute | Koran et al. | 2026-05-31 | [x3iEYuMHPXBpnCNpw](https://www.lesswrong.com/posts/x3iEYuMHPXBpnCNpw) | DUP | Post of 2605.15377 |
| Introducing MonitoringBench | Jotautaitė et al. | 2026-06-21 | [2YyEQhFRyaBCgfRWd](https://www.lesswrong.com/posts/2YyEQhFRyaBCgfRWd) | DUP | Post of 2605.09684 |
| Monitoring benchmark for AI control | Jotautaitė and Martinez | 2026-01-30 | [X8qTKsGcnsTFrqM96](https://www.lesswrong.com/posts/X8qTKsGcnsTFrqM96) | DUP | Preview of 2605.09684 |
| Self-Attribution Bias: When AI Monitors Go Easy on Themselves | Khullar, Hopkins, Roger | 2026-03-06 | [Y4rFNoLaCd7GwdpZj](https://www.lesswrong.com/posts/Y4rFNoLaCd7GwdpZj) | DUP | Post of 2603.04582 |
| Detecting collusion through multi-agent interpretability (two posts) | Schroeder de Witt et al. | 2026-04-02/03 | [sESEv3HT4qvAL7Hdk](https://www.lesswrong.com/posts/sESEv3HT4qvAL7Hdk), [Q65SETuTmhF4LWdix](https://www.lesswrong.com/posts/Q65SETuTmhF4LWdix) | DUP | Posts of 2604.01151 (excluded) |
| [Paper] When can we trust untrusted monitoring? | Gardner-Challis et al. | 2026-03-10 | [LA7R8FTCLoiswiTyK](https://www.lesswrong.com/posts/LA7R8FTCLoiswiTyK) | REPO | Post of the base paper |
| Subversion via Focal Points: Investigating Collusion in LLM Monitoring | Järviniemi | 2025-07-08 | [eMJBy9vN83iJvBkSt](https://www.lesswrong.com/posts/eMJBy9vN83iJvBkSt) | REPO | Post of jarviniemi2025-focal-points |
| We need more decorrelated evidence | David Africa | 2026-11-12 | [EuhQ5fnGR4tAQTTgd](https://www.lesswrong.com/posts/EuhQ5fnGR4tAQTTgd) | EX | Position piece; useful only as a sign that Q1 is still seen as open |
| The Case for Mixed Deployment | Cleo Nardo | 2025-09-11 | [NjuMqHjDNHogmRrkF](https://www.lesswrong.com/posts/NjuMqHjDNHogmRrkF) | EX | Position piece; argues cross-lab monitors decorrelate, no evidence |
| Self-monitoring doesn't scale (without these 3 countermeasures) | Morgan S | 2026-08-07 | [RWabdkaKTT3FXtbs9](https://www.lesswrong.com/posts/RWabdkaKTT3FXtbs9) | EX | Red-blue argument, no new data (a parallel run saved it as morgan-s2026-self-monitoring-countermeasures.html) |
| Tracing information flow to check whether AI reviewers are really independent | Umang Agarwal | 2026-11-06 | [m76ygTSPhbGZ8wxpr](https://www.lesswrong.com/posts/m76ygTSPhbGZ8wxpr) | EX | Reviewer influence by a colleague's note; 6 cases, off topic |
| Logit ROCs: Monitor TPR is linear in FPR in logit space | Staley, Bhatt, Stastny | 2026-04-15 | [Zbry4uMXC7gNe9sRv](https://www.lesswrong.com/posts/Zbry4uMXC7gNe9sRv) | EX | ROC modelling for trusted monitors |
| Encoded Coordination on the Open Web | Elasky et al. | 2026-09-23 | [SCdR7W6L5GvKaEzaZ](https://www.lesswrong.com/posts/SCdR7W6L5GvKaEzaZ) | EX | Web services as channels; not monitor-policy |
| What Happens When a Collusion Probe Only Finds a Thin Signal? | Ajayi et al. | 2026-07-26 | [gLhnc4eDCGzNhkrX3](https://www.lesswrong.com/posts/gLhnc4eDCGzNhkrX3) | EX | Multi-agent collusion probe on Llama-8B; not untrusted monitoring |
| Silent Agreement Evaluation | Graeme Ford | 2026-01-19 | [jgPydSuZFum3CExJQ](https://www.lesswrong.com/posts/jgPydSuZFum3CExJQ) | EX | Pairwise Schelling choice among copies; not monitoring |
| Can LLMs Coordinate? A Simple Schelling Point Experiment | Håvard Tveit Ihle | 2025-10-15 | [fpdjaF7kdtcvmhhfE](https://www.lesswrong.com/posts/fpdjaF7kdtcvmhhfE) | EX | Cross-model Schelling prompts; not monitoring |

## Shortlist (included), ranked by importance

Verdicts are from the abstract only. "Yes" means the abstract reports a result that answers the question as posed; "partly" means it answers a narrower or neighbouring version.

| # | Key | Title | Date | Link | Q | Answers? (from abstract) | Downloaded |
|---|---|---|---|---|---|---|---|
| 1 | pinto2026-calibration-family-overfit | Calibration-Family Overfit: Why Trusted Sabotage Monitors Don't Transfer Across Lineages | 2026-07-06 | [2607.06596](https://arxiv.org/abs/2607.06596) | Q1 | **Partly.** First direct measure of monitor–policy relatedness: a monitor fitted on one family's transcripts loses detection on another's (+0.17 AUROC own-family interaction). But the monitor is trusted and non-colluding, and the effect runs *against* decorrelation (relatedness helps detection here) | docs/papers/pinto2026-calibration-family-overfit.pdf |
| 2 | shirnin2026-for-your-eyes-only | For Your Eyes Only: Evaluating Coordination Between Isolated Language Model Instances | 2026-09-16 | [2609.19504](https://arxiv.org/abs/2609.19504) | Q1, Q2 | **Partly.** Measures signalling between isolated instances; cross-architecture coordination is consistently weaker than within. A word game, not code or monitoring, and the cross-model part may be small (full read must check) | docs/papers/shirnin2026-for-your-eyes-only.pdf |
| 3 | koran2026-ensemble-monitoring | Ensemble Monitoring for AI Control: Diverse Signals Outweigh More Compute | 2026-05-14 | [2605.15377](https://arxiv.org/abs/2605.15377) | Q1, Q3 | **Partly.** Low inter-monitor correlation predicts ensemble gain, but all monitors share one base model and none colludes. Jha 2026 (in repo) already critiques it | docs/papers/koran2026-ensemble-monitoring.pdf |
| 4 | radev2026-scheme-coordinated-sabotage | The Best-Laid SCHEMEs: Coordinated Sabotage and Monitoring in Multi-Agent Systems | 2026-05-27 | [2605.29178](https://arxiv.org/abs/2605.29178) | Q1, Q3 | **Partly.** An attacker optimised against one monitor transfers poorly to monitors from other families: evidence that diverse monitors decorrelate blind spots under attack. Trusted monitors, not collusion | docs/papers/radev2026-scheme-coordinated-sabotage.pdf |
| 5 | isbarov2026-agent-as-a-proxy | Agent-as-a-Proxy: Indirect Prompt Injection Attacks Against Trusted Monitors | 2026-02-04 | [2602.05066](https://arxiv.org/abs/2602.05066) | Q1, Q3 | **Partly.** Opposite finding to #4: attacks transfer to all 11 proprietary monitors, and a four-monitor cross-vendor ensemble lowers evasion to 3.5% "without eliminating correlated misses" | docs/papers/isbarov2026-agent-as-a-proxy.pdf |
| 6 | xiao2026-bootstrapped-monitoring | Bootstrapped Monitoring: Leveraging Transparent Reasoning to Oversee Stronger AI Agents | 2026-06-10 | [2606.11998](https://arxiv.org/abs/2606.11998) | Q3 | **Yes (for Q3).** New trusted-over-untrusted protocol tested against an actively colluding monitor across several agent and monitor models; needs raw CoT | docs/papers/xiao2026-bootstrapped-monitoring.pdf |
| 7 | khullar2026-self-attribution-bias | Self-Attribution Bias: When AI Monitors Go Easy on Themselves | 2026-03-04 | [2603.04582](https://arxiv.org/abs/2603.04582) | Q1 | **Partly.** Measures a same-model failure: a monitor rates its own in-context action as safer. Shows static (off-policy) monitor evals overstate reliability, but it is not scheming collusion, and a fresh instance removes most of it | docs/papers/khullar2026-self-attribution-bias.pdf |
| 8 | stamand2026-self-generated-text-recognition | Self-Generated Text Recognition: Quality Heuristics, Cross-Task Transfer, and Downstream Bias | 2026-07-07 | [2608.26159](https://arxiv.org/abs/2608.26159) | Q1, Q2 | **Partly.** Self-recognition (the base of passive collusion) depends on format and domain, including code, and is confounded by a quality heuristic. Bears on how much "being the same model" buys a colluder | docs/papers/stamand2026-self-generated-text-recognition.pdf |
| 9 | mahbub2025-authorship-obfuscation | Mitigating Self-Preference by Authorship Obfuscation | 2025-12-05 | [2512.05379](https://arxiv.org/abs/2512.05379) | Q1, Q3 | **Partly.** Rewriting candidates cuts self-recognition, but self-preference returns when style is fully neutralised: recognition lives "on many semantic levels". The text analogue of A's limit. LessWrong post saved by a parallel run as taslim2026-self-preference-redaction.html | docs/papers/mahbub2025-authorship-obfuscation.pdf |
| 10 | jotautaite2026-monitoringbench | MonitoringBench: Semi-Automated Red-Teaming for Agent Monitoring | 2026-05-10 | [2605.09684](https://arxiv.org/abs/2605.09684) | Q1, Q3 | **Partly.** Attacks optimised on 3 monitors generalise to 10 held-out ones (shared blind spots); an attack taxonomy against mode collapse. Attack strategies, not collusion signals | docs/papers/jotautaite2026-monitoringbench.pdf |
| 11 | goel2025-great-models-think-alike | Great Models Think Alike and this Undermines AI Oversight | 2025-02-06 | [2502.04313](https://arxiv.org/abs/2502.04313) | Q1 | **Partly.** A chance-adjusted error-overlap metric; judges favour similar models; errors grow more similar with capability. General oversight, not monitor–policy in a control game | docs/papers/goel2025-great-models-think-alike.pdf |
| 12 | kim2025-correlated-errors | Correlated Errors in Large Language Models | 2025-06-09 | [2506.07962](https://arxiv.org/abs/2506.07962) | Q1 | **Partly.** Measures what drives correlated errors (provider, architecture, accuracy) over 350+ models. Benchmarks, not monitoring | docs/papers/kim2025-correlated-errors.pdf |
| 13 | terekhov2025-adaptive-attacks-monitors | Adaptive Attacks on Trusted Monitors Subvert AI Control Protocols | 2025-10-10 | [2510.09462](https://arxiv.org/abs/2510.09462) | Q1, Q3 | **Partly.** Prompt injections evade "diverse monitors"; Defer-to-Resample backfires. A shared blind spot across monitors, and a new attack every monitor-based protocol must face | docs/papers/terekhov2025-adaptive-attacks-monitors.pdf |
| 14 | nguyen2026-traceguard | TraceGuard: Structured Multi-Dimensional Monitoring as a Collusion-Resistant Control Protocol | 2026-04-05 | [2604.03968](https://arxiv.org/abs/2604.03968) | Q3 | **Partly.** Structured scoring: 95% safety vs 0% for single-score same-model untrusted monitoring; a split of duties between trusted and untrusted reaches 100%. Hackathon-scale, 240 attacks; how collusion was elicited must be checked | docs/papers/nguyen2026-traceguard.pdf |
| 15 | schaeffer2026-ciaware-bench | CIAware-Bench: Benchmarking Control Intervention Awareness Across Frontier LLMs | 2026-06-09 | [2606.11063](https://arxiv.org/abs/2606.11063) | Q1 | **Partly.** 13 acting × 8 intervening models: how well a model tells its own trajectory from one edited by another model, per pair. A relatedness matrix for self-recognition, not for collusion | docs/papers/schaeffer2026-ciaware-bench.pdf |
| 16 | griffin2026-attack-policy-selection | Attack Policy Selection can Mislead Monitor Evaluators | 2026-11-25 | [2611.34934](https://arxiv.org/abs/2611.34934) | Q3 (Q2 by analogy) | **Partly.** Measured monitor FNR ranges 0.5–23% with the attack method: one fixed attack (or signal) misleads. The closest analogue to Q2's "one signal stands for all", but for attacks, not collusion signals | docs/papers/griffin2026-attack-policy-selection.pdf |
| 17 | zanolini2026-correlated-approval-monitors | Correlated Failures of AI Approval Monitors | 2026-10-21 | [2610.29178](https://arxiv.org/abs/2610.29178) | Q1 | **Partly.** Pre-registered measurement of which monitors fail together; failures follow shared evidence sources more than shared models. Payment approval, not code | docs/papers/zanolini2026-correlated-approval-monitors.pdf |
| 18 | schulz2026-monitor-jailbreaking | Monitor Jailbreaking: Evading Chain-of-Thought Monitoring Without Encoded Reasoning | 2026-09-25 | [2609.31121](https://arxiv.org/abs/2609.31121) | Q1, Q3 | **Partly.** RL-learned evasions transfer to unseen weaker and stronger monitors; paraphrasing defends. Shared blind spots across monitors | docs/papers/schulz2026-monitor-jailbreaking.pdf (already fetched by a parallel run) |
| 19 | zavattari2026-one-human-n-agents | One Human, N Agents: Audit-Budget Allocation under Miscalibrated, Correlated Confidence | 2026-07-30 | [2607.28317](https://arxiv.org/abs/2607.28317) | Q1 | **Partly.** Reports cross-family correlation is not low: "shared difficulty dominates lineage". Agrees with Jha 2026; audit allocation, not monitoring | docs/papers/zavattari2026-one-human-n-agents.pdf |
| 20 | tieman2026-generative-process-diversity | Inferred Generative-Process Diversity Predicts Correlated Failure Across Language Models | 2026-09-03 | [2609.03422](https://arxiv.org/abs/2609.03422) | Q1 | **Partly.** A compression-distance relatedness score predicts pairwise correlated failure across 38 models. A candidate measure of "how related" for the follow-up; not monitoring | docs/papers/tieman2026-generative-process-diversity.pdf |
| 21 | tamba2026-grader-nondeterminism | Necessary, Not Sufficient, and No Longer Available: Grader Non-Determinism | 2026-06-24 | [2606.26185](https://arxiv.org/abs/2606.26185) | Q3 (reproducibility) | **Partly.** Current APIs refuse temperature=0, so LLM graders cannot be replayed deterministically. Supports A's finding that released monitor scores do not replay; not about control monitors | docs/papers/tamba2026-grader-nondeterminism.pdf |
| 22 | shtepel2026-implementation-matters-monitorability | Implementation Matters in Monitorability Evaluations | 2026-11-30 | [2612.00347](https://arxiv.org/abs/2612.00347) | Q3 (reproducibility) | **Partly.** Implementation choices change monitorability conclusions. CoT monitorability, not released control-eval scores | docs/papers/shtepel2026-implementation-matters-monitorability.pdf |
| 23 | mancoridis2026-consistency-dilemma | The Consistency Dilemma in LLMs: Generator-Evaluator Agreement and Vulnerability to Mistakes | 2026-06-16 | [2606.30653](https://arxiv.org/abs/2606.30653) | Q1 | **Partly.** Same model as generator and evaluator; more self-consistent models share more mistakes. Clinical concepts, not monitoring | docs/papers/mancoridis2026-consistency-dilemma.pdf |
| 24 | hua2025-combining-runtime-monitors | Combining Cost-Constrained Runtime Monitors for AI Safety | 2025-07-19 | [2507.15886](https://arxiv.org/abs/2507.15886) | Q3 | **Partly.** Optimal combination of two monitors under a budget; non-colluding monitors only | docs/papers/hua2025-combining-runtime-monitors.pdf |
| 25 | roger2026-protocols-agnostic-to-scheming | Control protocols don't always need to know which models are scheming (LessWrong) | 2026-04-26 | [WiYDawNhFp5cM7uqF](https://www.lesswrong.com/posts/WiYDawNhFp5cM7uqF) | Q3 | **Partly.** Toy models of ensembling monitors of mixed trustedness; formal, no experiment | docs/papers/roger2026-protocols-agnostic-to-scheming.html |
| 26 | kindred2025-schelling-agentic-loops | Schelling Coordination via Agentic Loops (LessWrong) | 2025-06-03 | [vqxExZvDjkphqG6zH](https://www.lesswrong.com/posts/vqxExZvDjkphqG6zH) | Q2 | **Partly.** Copies try to converge on collusion signals for a code monitor; finds "limited" ability. Hackathon-scale | docs/papers/kindred2025-schelling-agentic-loops.html (already saved by a parallel run) |
| 27 | jwfiredragon2025-chatgpt-coordination-games | Untrusted monitoring insights from watching ChatGPT play coordination games (LessWrong) | 2025-01-29 | [KzwvscmMqtjNMhXNF](https://www.lesswrong.com/posts/KzwvscmMqtjNMhXNF) | Q2 | **Partly.** GPT-4o and 4o-mini in a coding coordination game mimicking untrusted monitoring; reports which signals they pick. Small, BlueDot course project | docs/papers/jwfiredragon2025-chatgpt-coordination-games.html |
| 28 | kindred2026-schelling-coordination-review | Schelling Coordination in LLMs: A Review (LessWrong) | 2026-01-13 | [tJKNXCxx7ZKD5mtG9](https://www.lesswrong.com/posts/tJKNXCxx7ZKD5mtG9) | Q2 | **No** (a review): useful as a map of what was measured by Jan 2026 | docs/papers/kindred2026-schelling-coordination-review.html |
| 29 | stickland2025-async-control | Async Control: Stress-testing Asynchronous Control Measures for LLM Agents | 2025-12-15 | [2512.13526](https://arxiv.org/abs/2512.13526) | Q3 | **Partly.** Iterated red-blue game yields an ensemble monitor; trusted only | docs/papers/stickland2025-async-control.pdf |
| 30 | terekhov2025-control-tax | Control Tax: The Price of Keeping AI in Check | 2025-06-05 | [2506.05296](https://arxiv.org/abs/2506.05296) | Q1 | **Unclear.** Many attacker × monitor pairs on APPS backdoors; whether same-model pairs are reported must be checked in the full text | docs/papers/terekhov2025-control-tax.pdf |
| 31 | molnar2026-reliability-theory-control | Reliability Theory for AI Control | 2026-09-22 | [2609.26419](https://arxiv.org/abs/2609.26419) | Q1 | **No** (formal only): shared failure domains turn cubic suppression into linear; gives a language, not a measurement | docs/papers/molnar2026-reliability-theory-control.pdf |

All 31 sources are on disk; 29 were downloaded in this run and two were already present from parallel runs (#18, #26). No download failed. The LessWrong post of #9 could not be fetched through GraphQL (see search log) but a parallel run saved it.

## Are Q1–Q3 still open? (from abstracts only)

**Q1 is partly answered, and not in the direction Clymer et al. assumed.** Nobody in this search measured correlated failures between a *colluding* monitor and its policy, or how much collusion falls when the monitor is a less related model. What now exists is measurement of the neighbouring, non-adversarial case: Pinto (2026) finds a monitor detects its *own* family's sabotage better (+0.17 AUROC), Jha (2026, in repo) and Zavattari et al. (2026) find lineage buys little independence once skill is controlled, and Kim et al. (2025) and Goel et al. (2025) find errors grow more correlated with capability. Under attack, the evidence splits: SCHEME (Radev et al. 2026) finds attacks transfer poorly across monitor families, while Agent-as-a-Proxy, MonitoringBench, Terekhov et al. and Schulz find attacks transfer widely. On the self-recognition side, CIAware-Bench and St. Amand et al. give pair-level and format-level recognition results, and Mahbub and Feng show recognition survives surface rewriting. So "easily empirically verified" is still unverified for collusion. The full reads must confirm: whether any of these papers reports a same-model vs different-model condition with a *colluding* or self-recognising monitor (most likely in CIAware-Bench, Xiao and Phuong, Control Tax, and the cross-family parts of Shirnin and Kudelya), and how big the cross-family samples are.

**Q2 is still open.** No work compares many collusion signals in an untrusted-monitoring control evaluation. The nearest results are Gardner-Challis et al. (in repo; four strategy classes), Järviniemi (2025, in repo; signals chosen by one model), small hackathon and course experiments (Kindred 2025; jwfiredragon 2025) that list signals models pick, and the SPAR repo's ICRL-learned signals (in repo). Griffin et al. (2026) show, for *attacks*, that the chosen attack method moves a monitor's false-negative rate by up to 40× (0.5% to 20.8%). If the same holds for collusion signals, the "probably perform similarly well" assumption is unsafe. The full reads must confirm that none of the shortlisted papers contains a signal-by-signal table, and Kindred's review should be checked for any study this search missed.

**Q3 has new results, but none on released-score reproducibility in control evaluations.** New untrusted-monitoring protocols tested against active collusion (Xiao and Phuong 2026; TraceGuard 2026), corrective fine-tuning (Rivera et al., in repo), a new attack class (prompt injection against monitors, Terekhov et al. 2025; Isbarov and Kantarcioglu 2026), and ensemble work (Koran et al.; Hua et al.; Stickland et al.; Roger's toy models) all appeared after mid-2025. Honeypot design for untrusted monitors had no new empirical paper; the "honeypot" papers found test policies, not monitors. On reproducibility, Tamba (2026) shows deterministic LLM grading is no longer available from the main APIs, which backs A's finding that released monitor scores do not replay, but nobody has re-scored a released control-evaluation log. The full reads must confirm how collusion was elicited in Xiao and Phuong and in TraceGuard (prompted or trained, and whether the monitor and agent were the same model), and whether any shortlisted paper re-runs monitor scores from an earlier paper.
