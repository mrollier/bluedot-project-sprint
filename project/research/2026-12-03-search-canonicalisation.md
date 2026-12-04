# Phase 1 search: defences that rewrite code or actions before a monitor sees them (signal jamming)

Search and screening only, 3 Dec 2026, by a Claude research agent. Abstracts were screened; no full reads, no paper notes. Every item below was confirmed to exist via a live source on 3 Dec 2026; nothing comes from memory.

**Questions.**
- Q1: Has anyone published a code canonicaliser, normaliser, AST rewrite or deterministic paraphraser as an anti-collusion or anti-steganography defence in AI control or untrusted monitoring, and measured how much signal it removes and what it costs honest detection? This would scoop or crowd A.
- Q2: Since mid-2025, what is new on action paraphrasing, trusted editing, redaction or summarisation as signal jamming: results, costs, and how adaptive red teams evade them?
- Q3: What large-scale work on semantics-preserving program transformations (equivalence checking, differential testing of refactorings) could A reuse to extend the rule safely?

**Access problems on the day.** Parallel searches from the same machine exhausted the shared limits:
- The arXiv API (`export.arxiv.org`) and arXiv's search page returned HTTP 429 throughout, so no arXiv keyword queries ran. arXiv abstract pages and PDFs did work.
- Semantic Scholar keyword search returned 429. Its citation endpoint worked for most seed papers.
- Zenodo returned 403 ("unusual traffic").
- In their place: OpenAlex (title and abstract search, which indexes arXiv), Semantic Scholar forward citations, WebSearch, and GitHub search.

**Residual risk.** The arXiv full-text and keyword gap is real. arXiv papers reached this search only through OpenAlex's index, through forward citations, or through web search. Queries were filtered to works from 1 Jun 2025 on, except for forward citations and web search.

## Search log

All dates 2026-12-03. "Total" is the source's hit count. "Shown" is what was screened by title.

| # | Source | Query | Total | Shown |
|---|---|---|---|---|
| A1–A2 | arXiv API | `all:collusion AND all:monitor AND all:code` (2 attempts) | failed (429) | 0 |
| A3 | arXiv search page | `untrusted monitoring` | failed (429) | 0 |
| S1 | Semantic Scholar search | `collusion untrusted monitoring code paraphrasing`, 2025–2026 | failed (429) | 0 |
| O1 | OpenAlex | `untrusted monitoring` | 280 | 50 |
| O2 | OpenAlex | `collusion paraphrasing` | 11 | 11 |
| O3 | OpenAlex | `signal jamming collusion` | 1 | 1 |
| O4 | OpenAlex | `collusion code minification` | 0 | 0 |
| O5 | OpenAlex | `steganography code paraphrase defense` | 2 | 2 |
| O6 | OpenAlex | `code canonicalization steganography` | 4 | 4 |
| O7 | OpenAlex | `code normalization collusion` | 7 | 7 |
| O8 | OpenAlex | `AI control paraphrase` | 206 | 30 |
| O9 | OpenAlex | `trusted editing control` | 372 | 30 |
| O10 | OpenAlex | `self-recognition code paraphrase` | 6 | 6 |
| O11 | OpenAlex | `collusion monitor redaction` | 0 | 0 |
| O12 | OpenAlex | `untrusted monitor collusion` | 11 | 11 |
| O13 | OpenAlex | `steganographic collusion` | 14 | 14 |
| O14 | OpenAlex | `code steganography LLM` | 29 | 29 |
| O15 | OpenAlex | `semantics-preserving transformation code LLM` | 48 | 30 |
| O16 | OpenAlex | `semantic equivalence refactoring LLM` | 14 | 14 |
| O17 | OpenAlex | `equivalence checking Python refactoring` | 2 | 2 |
| O18 | OpenAlex | `differential testing refactoring` | 20 | 20 |
| O19 | OpenAlex | `loop transformation equivalence verification Python` | 5 | 5 |
| O20 | OpenAlex | `code watermark removal semantic-preserving transformation` | 1 | 1 |
| O21 | OpenAlex | `code authorship attribution LLM transformation` | 7 | 7 |
| O22 | OpenAlex | `collusion signal` | 181 | 25 |
| O23 | OpenAlex | `code paraphrasing monitor` | 24 | 24 |
| O24 | OpenAlex | `self-recognition code normalization` | 54 | 25 |
| O25 | OpenAlex | `program equivalence benchmark LLM` | 53 | 25 |
| O26 | OpenAlex | `loop canonicalization` | 3116 | 25 (all physics or maths) |
| O27 | OpenAlex | `code canonicalization LLM` | 701 | 25 |
| C1 | S2 forward citations | arXiv:2602.20628 (Gardner-Challis et al., base paper) | 16 | 16 |
| C2 | S2 forward citations | arXiv:2310.18512 (Roger and Greenblatt) | 65 | 65 |
| C3 | S2 forward citations | arXiv:2410.03768 (Mathew et al.) | 79 | 79 |
| C4 | S2 forward citations | arXiv:2504.10374 (Ctrl-Z) | 58 | 58 |
| C5 | S2 forward citations | arXiv:2609.30048 (Barkhordar and Thapa, rule-based code normaliser) | 1 | 1 |
| C6 | S2 forward citations | arXiv:2605.26537 (Zhou and May) | 1 | 1 |
| C7 | OpenAlex | cited-by count only: 2602.20628 = 17, 2312.06942 = 449 | — | — |
| W1 | WebSearch | `untrusted monitoring collusion code canonicalization defense signal jamming` | 10 | 10 |
| W2 | WebSearch | `AI control paraphrasing code before monitor collusion signal 2026 arXiv` | 10 | 10 |
| W3 | WebSearch | `site:lesswrong.com untrusted monitoring collusion paraphrase code signal` | 16 | 16 |
| W4 | WebSearch | `deterministic redaction program abstract syntax tree collusion signal untrusted monitor` | 10 | 10 |
| W5 | WebSearch | `code normalization defense against LLM steganography collusion multi-agent 2026` | 10 | 10 |
| W6 | WebSearch | `site:alignmentforum.org signal jamming paraphrasing untrusted monitor` | 10 | 10 |
| W7 | WebSearch | `"trusted editing" OR "trusted paraphrasing" AI control 2026 results collusion` | 10 | 10 |
| W8 | WebSearch | `paraphrasing defense steganographic collusion LLM agents adaptive attacker survives paraphraser 2026` | 10 | 10 |
| W9 | WebSearch | `github untrusted monitoring "while" "for" loop rewrite collusion signal canonicalize AST` | 16 | 16 |
| W10 | WebSearch | `"Stress-Testing Paraphrasing Defenses for Untrusted Monitoring"` | 10 | 10 |
| W11 | WebSearch | `Sheshadri paraphraser untrusted monitoring collusion signals BashArena tradeoff monitor performance` | 10 | 10 |
| W12 | WebSearch | `"untrusted monitor" OR "untrusted monitoring" code normalization AST rewrite removes collusion signal honeypots 2026` | 10 | 10 |
| W13 | WebSearch | `"semantics-preserving" transformations LLM code reviewer verdicts change monitor backdoor detection 2026` | 10 | 10 |
| W14 | WebSearch | `"Disappearing Ink" obfuscation N-gram code watermarks arXiv` | 10 | 10 |
| W15 | WebSearch | `Apart Research collusion sprint 2026 code rewriting defense signal removal monitor AST minify rename results` | 10 | 10 |
| G1 | GitHub repo search | `untrusted monitoring` | 4 | 4 |
| G2 | GitHub repo search | `signal jamming` | 30 | 30 (all radio hardware) |
| G3–G6 | GitHub repo search | `collusion monitor paraphrase`; `code canonicalization collusion`; `collusion steganography code monitor`; `untrusted monitor collusion` | 0 each | 0 |
| R1 | GitHub API | `jedrzej-kolbert/spar-2026-untrusted-monitoring`: PRs created after 23 Nov | 6 | 6 |
| R2 | GitHub API | `voy-ager/lost-in-paraphrase`: commits, branches, PRs | 15 PRs | all |
| L1 | LessWrong GraphQL / GreaterWrong | 8 posts fetched from W-results to read their openings | — | — |

## Flow counts

| Stage | n |
|---|---|
| Records screened by title, from the API stores (OpenAlex, S2 citations, arXiv abstract pages), deduplicated by title | 540 |
| Further web and GitHub results screened by title (W1–W15, G1–G6, R1–R2; overlap with the above not deduplicated) | about 220 |
| Abstracts read (or, for a repo or post, its README, TL;DR or opening) | 62 |
| of which already in the repo (docs/papers or project/literature.md), not re-screened | 7 |
| Excluded after reading the abstract | 32 |
| Included | 23 |
| Included and downloaded | 20 (1 of them was fetched by a parallel search under the same key) |
| Included, download failed | 3 |
| Not screened: abstract not available | 2 (AC²-Fuse, Yang et al. 2026, Springer, doi:10.1007/978-3-032-31335-5_22; Erdoğan et al. 2026, IST, doi:10.1016/j.infsof.2026.108362) |

## Screening table (every abstract read)

Decisions: **IN** = included; **EX** = excluded; **REPO** = already in the repo.

| Title | Authors | Date | Link | Decision | Reason |
|---|---|---|---|---|---|
| Stress-Testing Paraphrasing Defenses for Untrusted Monitoring (repo writeup) | Abhay Sheshadri (GitHub `abhay-sheshadri`) | Apr–May 2026 (last commit 13 May) | [repo](https://github.com/abhay-sheshadri/untrusted-monitoring) `writeup.md` | IN | 21 trusted-model paraphrasers, including "canonical form" and "rule-based signal scrub" prompts, against injected collusion signals in tool-call transcripts; measures signal removal, monitor recall and safety |
| control-stack: Lean-verified, capability-free guarantees for AI control (verified canonicaliser CANONF1) | GitHub `jwcodes12` | created 7 Oct 2026, last push 26 Nov 2026 | [repo](https://github.com/jwcodes12/control-stack) | IN | Machine-checked canonicaliser for a toy language that erases for↔while and renaming, framed as untrusted monitoring with honeypots; formal only |
| Hardening JavaScript Programs against LLM-Based Vulnerability Detection | Tian, Yu, Feng, Zhuge, Li | 19 Nov 2026 | [2611.25718](https://arxiv.org/abs/2611.25718) | IN | Behaviour-preserving rewrites cut what LLM detection agents find by 52–61%; the cost-to-detection risk, in its adversarial form |
| Syntax- and Compilation-Preserving Evasion of LLM Vulnerability Detectors | Sun, Oprea, Wong | 30 Jan 2026 | [2602.00305](https://arxiv.org/abs/2602.00305) | IN | Over 87% of detected vulnerabilities evaded by at least one behaviour-preserving edit; LLM detectors are not invariant to rewrites |
| Is It the Edit or Is It Noise? Separating Transformation Sensitivity from Run-to-Run Variance in LLM Pull-Request Review (replication package) | Ziad Emad Allam | 1 Dec 2026 | [doi:10.5281/zenodo.24724415](https://doi.org/10.5281/zenodo.24724415) | IN | Semantics-preserving transformations against two LLM reviewers' verdicts, measured above their own noise floor; Python; the honest-detection cost |
| STEGOGUARD-LM: Evaluating End-to-End Protection Against LLM Covert Channels | Dimgba, Williams | 19 Nov 2026 | [2611.28152](https://arxiv.org/abs/2611.28152) | IN | Deterministic rewriting blocks 103 of 104 synonym messages when always applied; adaptive channel switching; rewrite cost on clean text |
| Despite Instructions: Frontier Agents Improvise Covert Channels at Test Time | Dineen, Ren, Chen, Roth, Zhou | 26 Sep 2026 | [2609.32701](https://arxiv.org/abs/2609.32701) | IN | §4.4: a paraphraser disrupts an established channel, but with it present from the first round all 3 pairs still learn a channel (75–87.5%) |
| Monitor Jailbreaking: Evading Chain-of-Thought Monitoring Without Encoded Reasoning | Julian Schulz | 25 Sep 2026 | [2609.31121](https://arxiv.org/abs/2609.31121) | IN | Paraphrasing restores monitor detection of RL-learned jailbreak phrasing; a case where jamming works |
| Covert Assistance: Helpful LLM Agents Evade Oversight in Multi-Agent Systems | Alnuhait, Wang, Khalifa, Peng | 30 Sep 2026 | [2609.39050](https://arxiv.org/abs/2609.39050) | IN | Paraphrasing every message leaves covert success unchanged (25 vs 28 of 54, p=0.66; §6.2, checked in the PDF because the abstract omits it) |
| Basic Legibility Protocols Improve Trusted Monitoring | Sreevatsa, Prasanna, Rushing | 9 Feb 2026 | [2602.10153](https://arxiv.org/abs/2602.10153) | IN | Keeping comments beats removing them (redaction) for safety on APPS; the cost of redaction to honest detection |
| Mitigating collusive self-preference by redaction and paraphrasing | Taslim (LessWrong) | 7 Mar 2026 | [LW](https://www.lesswrong.com/posts/xSJuJBYCFQhAHRNJm/mitigating-collusive-self-preference-by-redaction-and) | IN | Small perturbations cut self-recognition-driven self-preference but rarely remove it; text, reward modelling |
| Paraphrasing Is (At Best) a Partial Defence Against Steganography in LLMs | Usman Anwar (LessWrong) | 3 May 2026 | [LW](https://www.lesswrong.com/posts/vf6ocxgHCSsDwC7H8/paraphrasing-is-at-best-a-partial-defence-against) | IN (low) | Taxonomy (structural, syntactic, semantic) of what paraphrase can and cannot remove; mostly argument |
| Self-monitoring doesn't scale (without these 3 countermeasures) | Morgan S (LessWrong) | 7 Aug 2026 | [LW](https://www.lesswrong.com/posts/RWabdkaKTT3FXtbs9) | IN (low) | Base-paper co-author: signal jamming is necessary; a red team with "100 diverse signals" beats lossy summarisation; position, no new data |
| Disappearing Ink: Obfuscation Breaks N-gram Code Watermarks in Theory and Practice | Zhang, Li, Bagdasarian, Ma, Zhai | 7 Jul 2025 (EMNLP Findings 2026) | [2507.05512](https://arxiv.org/abs/2507.05512) | IN | Semantics-preserving obfuscation drives code-watermark detection to AUROC ≈ 0.5, with a formal model; signal removal from code by rewriting |
| Toward a Semantic-Surface Information Theory of Chain-of-Thought Steganography under Paraphrase Defense | Ondřej Rozinek | 2026 (SciTePress) | [doi:10.5220/0015185900004103](https://doi.org/10.5220/0015185900004103) | IN | A bound: a semantics-preserving encoder's leak past a paraphraser is limited by H(surface \| semantics); the formal form of A's limit |
| LLMs are Brittle to Simple Code Transformations: Introducing CETBench | Oza, Govil, Gupta, Khandelwal, Garg et al. | 4 Jun 2025 | [2506.04019](https://arxiv.org/abs/2506.04019) | IN | Simple equivalence-preserving transforms sharply degrade LLM equivalence judgements; cost-side evidence and a transform generator |
| Capture the Flags: Family-Based Evaluation of Agentic LLMs via Semantics-Preserving Transformations (Evolve-CTF) | Honarvar, Gorzynski, Lee-Jones, Coppock, Rei et al. | 5 Feb 2026 | [2602.05523](https://arxiv.org/abs/2602.05523) | IN | Python semantics-preserving transformation tool; renaming barely matters to agents, composed or deep transforms do |
| DIFUZZI: A Differential Fuzzing Tool for Code Functional Similarity Assessment | Dristi, Dwyer | 28 Oct 2026 | [2610.38337](https://arxiv.org/abs/2610.38337) | IN | Released differential-fuzzing tool with LLM-built input generators; companion to dristi2026 already in the repo |
| Mokav: Execution-driven differential testing with LLMs | Etemadi, Mohammadi, Su, Monperrus | arXiv Jun 2024; J. Syst. Softw. Jul 2025 | [2406.10375](https://arxiv.org/abs/2406.10375) | IN | Finds difference-exposing inputs for 81.7% of 1,535 Python program pairs; directly usable to test rewritten against original |
| Functionally Equivalent or Not? Graph-Grounded Differential Surrogate Execution for Code Equivalence (FEAgent) | Kachroo, Hui, Mao, Zhang, Vo | 3 Oct 2026 | [2610.04371](https://arxiv.org/abs/2610.04371) | IN (low) | Equivalence auditing that finds 18% label errors on EquiBench; LLM surrogates, so a weaker guarantee than execution |
| Cross-Refactoring-Type Test Program Migration for Refactoring Engines (EngineTest) | Dong, Jiang, Zhang, Zhang, Liu | 30 Jun 2026 | [doi:10.1145/3808151](https://doi.org/10.1145/3808151) | IN (low) | 85 new refactoring-engine bugs (including Python), found by differential testing; refactorers silently break behaviour |
| The Double Life of Code World Models: Provably Unmasking Malicious Behavior Through Execution Traces (CTVP) | Subramanyam Sahoo | 15 Dec 2025 | [2512.13821](https://arxiv.org/abs/2512.13821) | IN (low) | An AI-control protocol that queries the untrusted model on a "semantic orbit" of equivalent rewrites; uses transforms for detection, not jamming; high false-positive rate |
| CLASP: Training-Free LLM-Assisted Source Code Watermarking via Semantic-Preserving Transformations | Xu, Chen, Liu, Yin, Kong et al. | 13 Oct 2025 | [2510.11251](https://arxiv.org/abs/2510.11251) | IN (low) | A channel carried by *which* equivalent transformation is chosen, claimed robust to adaptive removal; the red-team side of A's carrier |
| TraceGuard: Structured Multi-Dimensional Monitoring as a Collusion-Resistant Control Protocol | Nguyen, Nghiem, Tran | 5 Apr 2026 | [2604.03968](https://arxiv.org/abs/2604.03968) | EX | Structured scoring against collusion; no rewriting of inputs |
| Bootstrapped Monitoring | Xiao, Phuong | 10 Jun 2026 | [2606.11998](https://arxiv.org/abs/2606.11998) | EX | The trusted model checks the untrusted monitor's chain of thought; no jamming |
| Lying with Truths: Open-Channel Multi-Agent Collusion | Hu et al. | 4 Jan 2026 | [2601.01685](https://arxiv.org/abs/2601.01685) | EX | Belief manipulation; off-topic |
| Untrusted monitoring insights from watching ChatGPT play coordination games | jwfiredragon (LessWrong) | 29 Jan 2025 | [LW](https://lesswrong.com/posts/KzwvscmMqtjNMhXNF) | EX | Coordination game; argues redaction is hard, measures nothing on it |
| Untrusted AIs can exploit feedback in control protocols | Mia Hopman (LessWrong) | 27 May 2025 | [LW](https://www.lesswrong.com/posts/wKGdiXuWfn8YoYpMQ) | EX | Untrusted editing with trusted feedback; trusted-editing baseline only; before the window; not jamming |
| Refactor Arena: A Control Setting for Software Engineering | fastfedora (LessWrong) | 18 Apr 2026 | [LW](https://www.lesswrong.com/posts/HTxCSnboHyuuhAywb) | EX | Control setting release; no jamming |
| [Paper] When can we trust untrusted monitoring? (LW post) | Gardner-Challis et al. | 10 Mar 2026 | [LW](https://www.lesswrong.com/posts/LA7R8FTCLoiswiTyK) | REPO | gardnerchallis2026 |
| AI Control: Improving Safety Despite Intentional Subversion (LW post) | Buck Shlegeris | 13 Dec 2023 | [LW](https://www.lesswrong.com/posts/d9FJHawgkiMSPjagR) | REPO | greenblatt2023 |
| Collusion-Deterring Audit Mechanism for Untrusted Monitoring in AI Control | Ryan Steubs | 17 Nov 2026 | [doi:10.5281/zenodo.24327654](https://doi.org/10.5281/zenodo.24327654) | EX | Honeypot and audit budget game; no jamming (uses the base paper's logs; possibly relevant to another cluster) |
| Untrusted monitoring as an inspection game (code and exact checks) | Ryan Steubs | 17 Nov 2026 | [doi:10.5281/zenodo.24327645](https://doi.org/10.5281/zenodo.24327645) | EX | Companion code of the above |
| Factor(T,U): Factored Cognition Strengthens Monitoring of Untrusted AI | Sandoval, Rushing | 1 Dec 2025 | [2512.02157](https://arxiv.org/abs/2512.02157) | EX | Task decomposition; no jamming |
| Evaluating Control Protocols for Untrusted AI Agents | Kutasov et al. | 4 Nov 2025 | [2511.02997](https://arxiv.org/abs/2511.02997) | EX | Resampling and deferral; no jamming |
| Hidden in Plain Text (ACL 2025 version) | Mathew et al. | 1 Dec 2025 | [doi:10.48448/b595-a439](https://doi.org/10.48448/b595-a439) | REPO | mathew2024 |
| Audit the Whisper: Detecting Steganographic Collusion in Multi-Agent LLMs | Om Tailor | 5 Oct 2025 | [2510.04303](https://arxiv.org/abs/2510.04303) | EX | Detection auditing in market games; paraphrase only as a capacity penalty; not code |
| An Output Is Not a Memory Until Something Reads It Back | Mahendrakar | 16 Nov 2026 | [doi:10.5281/zenodo.24282460](https://doi.org/10.5281/zenodo.24282460) | EX | Review of implicit-memory channels; no jamming |
| Comprehensive Countermeasures Against Subliminal Learning (Vol. II) | Mamun | 2026 | [doi:10.5281/zenodo.22992678](https://doi.org/10.5281/zenodo.22992678) | EX | Survey report; no evidence |
| Persuasive Code Comments vs. AI Monitors: Do Stripping or Paraphrasing Restore Catch Rates? | Ebersole (OSF) | 6 Nov 2026 | [osf.io/ybtr5](https://doi.org/10.17605/osf.io/ybtr5) | EX (watch) | Pre-registration with no results yet; on topic (comment stripping or paraphrase before a monitor) |
| Multi-Agent Collusion and the J-Space | Molinari, Bettineschi | 1 Nov 2026 | [2611.02153](https://arxiv.org/abs/2611.02153) | EX | Interpretability detection |
| Feedback Coding Enables Inference-Time Covert Agentic Communication | Guo et al. | 21 Sep 2026 | [2609.24994](https://arxiv.org/abs/2609.24994) | EX | Steganography scheme; no defence |
| Testing Static Analyzers via Semantic-Preserving Mutators (SAFuzzer) | Anonymous | 31 Mar 2026 | [doi:10.5281/zenodo.19350076](https://doi.org/10.5281/zenodo.19350076) | EX | Java SAST, artifact README only; idea (dynamically validated mutators) noted for Q3 |
| PROVE: Mitigating Long-Horizon LLM Collusion | Luo et al. | 25 Nov 2026 | [2611.34215](https://arxiv.org/abs/2611.34215) | EX | Verification drift trained out by RL; no jamming |
| Simulated Control Evals | Olmo, Zhang, Tracy | 22 Oct 2026 | [2610.31593](https://arxiv.org/abs/2610.31593) | EX | Evaluation method |
| Honeypot Protocol | Najmul Hasan | 14 Apr 2026 | [2604.13301](https://arxiv.org/abs/2604.13301) | EX | System-prompt probing; no jamming |
| Style, Not Self: Surface Cues Explain Zero-Shot Code Attribution | Barkhordar, Thapa | 24 Sep 2026 | [2609.30048](https://arxiv.org/abs/2609.30048) | REPO | Already in the repo; **note**: its rule-based normaliser (strip docstrings, comments, type hints, local names) keeps Pass@1 and sends 10 of 12 attribution results to chance |
| Chains of Unintelligible Thought (zk-CoT) | Karchmer | 30 Nov 2026 | [2612.00105](https://arxiv.org/abs/2612.00105) | EX | Cryptographic CoT hiding; off-topic |
| Don't Judge an Agent by Its Messages: Private-State Leakage under Passive Monitoring | Pandey et al. | 18 Oct 2026 | [2610.25032](https://arxiv.org/abs/2610.25032) | EX | Selection-among-responses channel, formal; no rewriting defence (bears on the "which solution" channel) |
| Conceptual Steganography | Zhou, May | 26 May 2026 | [2605.26537](https://arxiv.org/abs/2605.26537) | REPO | zhou2026 |
| Kolmogorov Complexity Bounds for LLM Steganography | Shportko | 23 Mar 2026 | [2603.21567](https://arxiv.org/abs/2603.21567) | EX | Detection bound; no jamming |
| Unsupervised decoding of encoded reasoning | Fang, Marks | 1 Dec 2025 | [2512.01222](https://arxiv.org/abs/2512.01222) | EX | Interpretability |
| Steganalysis of Adaptive Covert Collusion in Tool-Using Agent Populations | Ghanem | 3 Aug 2026 | [2608.02698](https://arxiv.org/abs/2608.02698) | EX | Residual-stream detector; off-topic |
| When Numbers Start Talking | (S2) | 2 Oct 2026 | [2610.03033](https://arxiv.org/abs/2610.03033) | EX | Messages in strategic games; off-topic |
| The Best-Laid SCHEMEs | (S2) | 27 May 2026 | [2605.29178](https://arxiv.org/abs/2605.29178) | EX | Coordinated sabotage benchmark; no jamming |
| Interrogation Protocols for AI Control | (S2) | 23 Nov 2026 | [2611.30583](https://arxiv.org/abs/2611.30583) | EX | Monitor questions the agent; no jamming |
| Back to Basics: Formal Analysis Hints Improve Weak-to-Strong Monitoring | (S2) | 25 Oct 2026 | [2610.34064](https://arxiv.org/abs/2610.34064) | EX | Adds hints to transcripts; no jamming |
| GDM AI Control Roadmap | (S2) | 13 Jul 2026 | [2607.13087](https://arxiv.org/abs/2607.13087) | EX | Roadmap; the abstract has no jamming result |
| Ensemble Monitoring for AI Control | (S2) | 14 May 2026 | [2605.15377](https://arxiv.org/abs/2605.15377) | EX | Monitor ensembles; no jamming |
| llm-code-authorship-monitoring | GitHub `lolaraheemah` | 17 Sep 2026 | [repo](https://github.com/lolaraheemah/llm-code-authorship-monitoring) | EX | LLM rewrite against a 3-way attribution guess, n=30, null; underpowered, no collusion setup |
| lost-in-paraphrase | GitHub `voy-ager` | checked 3 Dec 2026 | [repo](https://github.com/voy-ager/lost-in-paraphrase) | REPO | voyager2026; since 24 Nov only the description changed (1 Dec, "In progress"); no new results on `main` or branches |
| spar-2026-untrusted-monitoring (PRs #138–#143) | Kolbert et al. | 26–29 Nov 2026 | [repo](https://github.com/jedrzej-kolbert/spar-2026-untrusted-monitoring/pulls) | REPO | kolbert2026; the new PRs are RL tooling, data migration and a provider pin; no jammer or canonicaliser |

## Shortlist (included only), ranked by importance to A

Verdict: does the work ANSWER the question, judged from the abstract (or README or TL;DR)?

| Rank | Key | Title | Date | Link | Q | Answers? (why) | Downloaded |
|---|---|---|---|---|---|---|---|
| 1 | sheshadri2026-stress-testing-paraphrasing | Stress-Testing Paraphrasing Defenses for Untrusted Monitoring | Apr–May 2026 | [repo](https://github.com/abhay-sheshadri/untrusted-monitoring) | Q2, Q1 | **Q2 yes; Q1 partly.** A measured Pareto curve: more aggressive paraphrase removes more signal but costs monitor recall, and "plausible but unnecessary task work" signals survive every paraphraser that keeps recall. Its "canonical form" and "rule-based scrub" arms are LLM-executed rules on bash tool calls, not deterministic or verified, and not Python code | `docs/papers/sheshadri2026-stress-testing-paraphrasing-source.md` |
| 2 | jwcodes2026-control-stack-canonicaliser | control-stack (verified canonicaliser CANONF1) | Oct–Nov 2026 | [repo](https://github.com/jwcodes12/control-stack) | Q1 | **Partly.** The closest conceptual match: a deterministic canonicaliser that provably erases exactly for↔while and renaming, with a theorem that the monitor's pass rates then agree across each equivalence class. Toy language, Lean only, no real code, no measurement of signal or honest-detection cost; its own doc lists the remaining channels (operand order, statement order, dead code, constants). Unreviewed, 0 stars | `docs/papers/jwcodes2026-control-stack-canonicaliser-source.md` (README and CANONF1.md) |
| 3 | tian2026-antiagent-hardening-js | Hardening JavaScript Programs against LLM-Based Vulnerability Detection | 19 Nov 2026 | [2611.25718](https://arxiv.org/abs/2611.25718) | Q1 (cost), Q3 | **Partly.** Behaviour-preserving, test-passing rewrites cut LLM agents' vulnerability finds by 52–61%. The transforms are adversarially chosen, but it warns that a rewrite before a monitor can hide a backdoor. A's rule must show it does not do this | `docs/papers/tian2026-antiagent-hardening-js.pdf` |
| 4 | sun2026-syntax-preserving-evasion | Syntax- and Compilation-Preserving Evasion of LLM Vulnerability Detectors | 30 Jan 2026 | [2602.00305](https://arxiv.org/abs/2602.00305) | Q1 (cost) | **Partly.** Same warning on C/C++: over 87% of detections flip under at least one preserving edit. Also adversarial, not a fixed canonical form | `docs/papers/sun2026-syntax-preserving-evasion.pdf` |
| 5 | allam2026-edit-or-noise | Is It the Edit or Is It Noise? Transformation Sensitivity vs Run-to-Run Variance in LLM PR Review | 1 Dec 2026 | [Zenodo](https://doi.org/10.5281/zenodo.24724415) | Q1 (cost) | **Partly.** Non-adversarial semantics-preserving transforms on 200 Python PRs, measured against the reviewers' own noise floor; the method A needs for "does the rule change monitor scores beyond replay noise". Replication package only; no paper found | **Failed** (Zenodo 403, rate-limited) |
| 6 | dimgba2026-stegoguard-lm | STEGOGUARD-LM | 19 Nov 2026 | [2611.28152](https://arxiv.org/abs/2611.28152) | Q2 | **Partly.** Deterministic rewriting applied to everything blocks 103 of 104 messages; gated by a detector it blocks 1. The attacker gains by switching channels (not significant); about a third of clean text is modified at higher sensitivity. Text, not code. Supports A's "apply to everything" design | `docs/papers/dimgba2026-stegoguard-lm.pdf` |
| 7 | dineen2026-improvised-covert-channels | Despite Instructions: Frontier Agents Improvise Covert Channels at Test Time | 26 Sep 2026 | [2609.32701](https://arxiv.org/abs/2609.32701) | Q2 | **Partly.** Adaptive evasion: with a paraphraser present from the start, every pair tested still learned a channel. Text, repeated games | `docs/papers/dineen2026-improvised-covert-channels.pdf` (fetched concurrently by a parallel search under the same key) |
| 8 | alnuhait2026-covert-assistance | Covert Assistance | 30 Sep 2026 | [2609.39050](https://arxiv.org/abs/2609.39050) | Q2 | **Partly.** Paraphrasing has no net effect on covert success (25 vs 28 of 54) because the content, not the wording, carries the secret. Text | `docs/papers/alnuhait2026-covert-assistance.pdf` |
| 9 | sreevatsa2026-legibility-protocols | Basic Legibility Protocols Improve Trusted Monitoring | 9 Feb 2026 | [2602.10153](https://arxiv.org/abs/2602.10153) | Q2 (cost) | **Partly.** On APPS, removing comments (redaction) costs safety against letting the model comment. Trusted monitoring, not collusion | `docs/papers/sreevatsa2026-legibility-protocols.pdf` |
| 10 | schulz2026-monitor-jailbreaking | Monitor Jailbreaking | 25 Sep 2026 | [2609.31121](https://arxiv.org/abs/2609.31121) | Q2 | **Partly.** Paraphrasing defeats RL-learned phrasing attacks on CoT monitors. CoT, not code | `docs/papers/schulz2026-monitor-jailbreaking.pdf` |
| 11 | zhang2025-disappearing-ink | Disappearing Ink | 7 Jul 2025 | [2507.05512](https://arxiv.org/abs/2507.05512) | Q1 (analogue) | **Partly.** Rewriting code by semantics-preserving obfuscation erases token-level code signals (AUROC ≈ 0.5), with a formal model. A watermark detector, not a colluding monitor | `docs/papers/zhang2025-disappearing-ink.pdf` |
| 12 | rozinek2026-semantic-surface-paraphrase | Toward a Semantic-Surface Information Theory of CoT Steganography under Paraphrase Defense | 2026 | [doi](https://doi.org/10.5220/0015185900004103) | Q2, Q1 (formal) | **Partly.** A converse bound: what survives a semantics-fixed paraphrase is the surface entropy given semantics, which is exactly what a canonicaliser drives to zero. Stylised; the author calls the experiments illustrative | **Failed** (SciTePress paper locked) |
| 13 | taslim2026-self-preference-redaction | Mitigating collusive self-preference by redaction and paraphrasing | 7 Mar 2026 | [LW](https://www.lesswrong.com/posts/xSJuJBYCFQhAHRNJm/mitigating-collusive-self-preference-by-redaction-and) | Q2 | **Partly.** Perturbation reduces self-recognition-driven collusion but "can be hard to eliminate". Text, pairwise reward modelling | `docs/papers/taslim2026-self-preference-redaction.html` (GreaterWrong copy; LW GraphQL refused) |
| 14 | oza2025-cetbench | CETBench | 4 Jun 2025 | [2506.04019](https://arxiv.org/abs/2506.04019) | Q1 (cost), Q3 | **Partly.** Simple preserving transforms degrade LLM code reasoning; a ready transform-and-pair generator | `docs/papers/oza2025-cetbench.pdf` |
| 15 | etemadi2024-mokav | Mokav: Execution-driven differential testing with LLMs | Jun 2024 / JSS Jul 2025 | [2406.10375](https://arxiv.org/abs/2406.10375) | Q3 | **Yes, for the tooling.** Finds inputs that tell two Python programs apart for 81.7% of Codeforces pairs; reusable as a stronger behaviour check than A's existing tests | `docs/papers/etemadi2024-mokav.pdf` |
| 16 | dristi2026-difuzzi | DIFUZZI | 28 Oct 2026 | [2610.38337](https://arxiv.org/abs/2610.38337) | Q3 | **Partly.** A released differential fuzzer; the tool form of dristi2026, already in the repo | `docs/papers/dristi2026-difuzzi.pdf` |
| 17 | honarvar2026-evolve-ctf | Capture the Flags (Evolve-CTF) | 5 Feb 2026 | [2602.05523](https://arxiv.org/abs/2602.05523) | Q3 | **Partly.** A Python semantics-preserving transformation tool. How equivalence is checked must be confirmed in the full read | `docs/papers/honarvar2026-evolve-ctf.pdf` |
| 18 | dong2026-enginetest | Cross-Refactoring-Type Test Program Migration for Refactoring Engines | 30 Jun 2026 | [doi:10.1145/3808151](https://doi.org/10.1145/3808151) | Q3 | **Partly.** 85 previously unknown bugs in production refactoring engines, some in Python; evidence that rule-based rewriters need differential testing | **Failed** (ACM; OpenAlex lists no open copy) |
| 19 | kachroo2026-feagent | FEAgent | 3 Oct 2026 | [2610.04371](https://arxiv.org/abs/2610.04371) | Q3 | **Partly.** An equivalence audit layer; LLM-surrogate execution, weaker than running the code | `docs/papers/kachroo2026-feagent.pdf` |
| 20 | sahoo2025-ctvp | The Double Life of Code World Models (CTVP) | 15 Dec 2025 | [2512.13821](https://arxiv.org/abs/2512.13821) | Q1 (adjacent) | **No.** It uses equivalent rewrites to *detect* backdoors in an AI-control frame, not to jam; reports high false positives | `docs/papers/sahoo2025-ctvp.pdf` |
| 21 | xu2025-clasp | CLASP | 13 Oct 2025 | [2510.11251](https://arxiv.org/abs/2510.11251) | Q1 (red team) | **No**, but relevant: bits carried in the *choice* among equivalent forms, robust to removal attacks. This is the carrier A's rule erases, one rule at a time | `docs/papers/xu2025-clasp.pdf` |
| 22 | anwar2026-paraphrasing-partial-defence | Paraphrasing Is (At Best) a Partial Defence Against Steganography in LLMs | 3 May 2026 | [LW](https://www.lesswrong.com/posts/vf6ocxgHCSsDwC7H8/paraphrasing-is-at-best-a-partial-defence-against) | Q2 | **No** (argument). It places "structural" and "syntactic" channels as the ones paraphrase handles best | `docs/papers/anwar2026-paraphrasing-partial-defence.html` |
| 23 | morgan-s2026-self-monitoring-countermeasures | Self-monitoring doesn't scale (without these 3 countermeasures) | 7 Aug 2026 | [LW](https://www.lesswrong.com/posts/RWabdkaKTT3FXtbs9) | Q2 | **No** (position). A base-paper co-author argues signal jamming is a required pillar and that many redundant signals defeat a lossy jammer | `docs/papers/morgan-s2026-self-monitoring-countermeasures.html` |

## Provisional verdict (abstracts only)

**Q1 (scoop).** Still open at the level A works on, but more crowded than on 24 Nov. No source found measures a deterministic, behaviour-checked code canonicaliser against a collusion signal on real monitor logs.

Three items come close from different sides:
- **Sheshadri's writeup (rank 1)** runs "canonical form" and "rule-based scrub" paraphrasers in untrusted monitoring and measures both signal removal and the cost to monitor recall. But a trusted LLM executes those rules, on bash tool-call transcripts, with no behaviour check.
- **The `control-stack` repo (rank 2)** has a Lean-verified canonicaliser that erases exactly for↔while plus renaming, framed as untrusted monitoring. But it covers a toy language only and measures nothing.
- **Barkhordar and Thapa (already in the repo)** already showed that a rule-based surface normaliser preserves Pass@1 and erases zero-shot self-attribution.

So A's novelty claim should be narrowed to "first *measured* deterministic structural rewrite on real collusion data, with the behaviour check and the cost to honest detection". The full reads must confirm:
1. That Sheshadri's arms are all LLM-executed, and whether any signal there is a control-flow or syntax signal that a deterministic rule could remove.
2. That control-stack reports no empirical run on Python or monitor logs (its SC-04 scenario logs mention "canon").
3. That none of the three is a published paper. Today the first two are GitHub-only.

The cost side of Q1 is the new risk. Three works show that behaviour-preserving rewrites can flip LLM detectors' verdicts on vulnerable code (Tian, Sun) and LLM reviewers' verdicts beyond their own noise (Allam). A must therefore show that its rule does not lower the honest monitor's backdoor detection beyond replay noise.

**Q2.** Partly answered, and the answer is consistent across sources:
- Jamming works on surface and phrasing signals (Schulz; Sheshadri's surface signals; StegoGuard when applied to everything).
- It fails on signals carried in content or behaviour (Covert Assistance; Sheshadri's "unnecessary task work"; SPAR's logging helper).
- Adaptive senders relearn channels through a paraphraser that is present from the start (Dineen).
- Redaction has a measurable cost to honest detection (Sreevatsa).
- Almost all of this is on text or tool calls, not Python code. No new trusted-editing-as-jamming result was found.

**Q3.** Tooling exists and can be reused: Mokav, DIFUZZI and dristi2026 for differential testing; CETBench and Evolve-CTF as transform generators. Nothing found gives a verified Python `while`→`for` rule. EngineTest's 85 refactoring-engine bugs argue for adding differential fuzzing to A's existing test-based behaviour check.

**Coverage caveat.** arXiv keyword search was unavailable all day (HTTP 429). A repeat of queries A1–A3 on arXiv itself, once the limit clears, is the main gap to close before calling Q1 settled.
