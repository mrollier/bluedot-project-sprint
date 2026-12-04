# OpenReview search, 4 Dec 2026

The earlier passes reached OpenReview only through Semantic Scholar and web search, and plain PDF fetches from openreview.net returned 403. On 4 Dec, Claude ran the 28 queries below through the OpenReview API (`api2.openreview.net`) in a normal browser (Playwright). 15 are general searches and 13 are restricted to ICLR 2027 submissions, which went up in Sep 2026. Each result line holds the forum id, date, venue, title and abstract. The raw lists are local only (`.playwright-mcp/or_all.txt`, `or_iclr27.txt`, gitignored; `or_q01.txt` and `or_new.txt` are subsets of these).

## Queries

| # | Query | Results |
|---|---|---|
| g01 | untrusted monitoring | 59 |
| g02 | steganography language model | 66 |
| g03 | steganographic collusion | 72 |
| g04 | Schelling coordination language model | 71 |
| g05 | AI control protocol | 52 |
| g06 | paraphrasing steganography defense | 31 |
| g07 | self-recognition language model | 6 |
| g08 | correlated errors language models | 36 |
| g09 | encoded reasoning | 78 |
| g10 | semantics-preserving transformation code LLM | 30 |
| g11 | signal jamming | 100 |
| g12 | backdoor monitor collusion code | 11 |
| g13 | trusted monitoring backdoor | 6 |
| g14 | model similarity monitoring | 21 |
| g15 | multi-agent collusion LLM | 39 |
| i01 | ICLR 2027: collusion | 25 |
| i02 | ICLR 2027: steganography | 15 |
| i03 | ICLR 2027: monitor | 100 (cap) |
| i04 | ICLR 2027: AI control | 100 (cap) |
| i05 | ICLR 2027: Schelling | 2 |
| i06 | ICLR 2027: self-recognition | 3 |
| i07 | ICLR 2027: paraphrase | 100 (cap) |
| i08 | ICLR 2027: encoded reasoning | 100 (cap) |
| i09 | ICLR 2027: sabotage | 12 |
| i10 | ICLR 2027: scheming | 9 |
| i11 | ICLR 2027: backdoor code | 100 (cap) |
| i12 | ICLR 2027: correlated | 100 (cap) |
| i13 | ICLR 2027: coordination | 100 (cap) |

Most general results are old or off-topic: "signal jamming" returns wireless papers, "untrusted" returns cryptography and relays, "Schelling" returns segregation games.

## Counts

| Step | Count |
|---|---|
| Results listed | 1,444 (678 general, 766 ICLR 2027) |
| Unique forum ids | 1,346 |
| Already in the repo, same title (a note, a screening table or the dataset) | 55 ids |
| Already in the repo under another title (found on the abstract) | 5 ids, listed below |
| Titles screened, then a keyword pass over titles and abstracts | 1,346 |
| Abstracts read | 41 |
| Included | 13 |
| Full text obtained and noted | 12 |
| Added on request, not in the raw lists | 1 (Chen 2026; failed) |

## Same work as a repo note, under another title

- `eNSRDD963q`, "How To Detect Encoded Reasoning in LLMs? A Decision-Theoretic View of Steganography" (ICLR 2027 submission) is [Anwar 2026](../../docs/notes/anwar2026-decision-theoretic-steganography.md). The abstract has the same idea: an asymmetry in usable information between agents who can and cannot decode, inferred from actions.
- `frjth7SlNd`, "Self-Attribution Bias Makes AI Monitors Go Easy on Themselves" (ICLR 2027 submission) is [Khullar 2026](../../docs/notes/khullar2026-self-attribution-bias.md). It has the same abstract, the same ten models and the same three formats.
- `Qn1QgqDgtF`, "Emergence of Steganography Between Large Language Models" (SoLaR 2024), and `WwGWMAktQY`, "Steganography in Large Language Models: Investigating Emergence and Mitigations" (Red Teaming GenAI @ NeurIPS 2024), are workshop versions of [Mathew 2024](../../docs/notes/mathew2024-hidden-in-plain-text.md). They use the same candidate-screening setting and both claim "emergence under optimisation pressure".
- `mTctXqzqVm`, "Secret Collusion Among Generative AI Agents" (CoRR 2024) is an arXiv version of [Motwani 2024](../../docs/notes/motwani2024-secret-collusion.md). Its title was screened only.

## Screening table (every abstract read)

IN = included and read in full; EX = excluded; REPO = already in the repo.

| Title | Forum id | Venue | Date | | Reason |
|---|---|---|---|---|---|
| Who Else Is In? Multi-Agent Collusion Initiation via Strategic Vagueness | O5wP85WFVL | ICLR 2027 submission | 2026-09-18 | IN | Excluded on 3 Dec in the kinship pass, with no note. Included now because it is collusion with no pre-agreed signal and a monitor → [kaushik2026](../../docs/notes/kaushik2026-who-else-is-in.md) |
| The Accidental AI Cartel: Toward Behavioral Foundations of LLM Collusion | SvkswM7OB9 | ICLR 2027 submission | 2026-09-19 | EX | Auction price collusion; the abstract names no model-mixing, signal or monitoring axis |
| Safety through Deterrence: Oversight of Colluding Multi-Provider Agents | DOmb6CZd1q | ICLR 2027 submission | 2026-09-18 | IN | Colluding reviewers from several providers, and what review can guarantee → [anon2026-deterrence](../../docs/notes/anon2026-deterrence-colluding-reviewers.md) |
| Emergence and Turnover of Hidden Conventions in Monitored LLM Communication | e1yRYFdCNa | ICLR 2027 submission | 2026-09-12 | IN | Hidden codes that arise without agreement under a monitor that learns them → [anon2026-hidden-conventions](../../docs/notes/anon2026-hidden-conventions-monitored.md) |
| How To Detect Encoded Reasoning in LLMs? A Decision-Theoretic View of Steganography | eNSRDD963q | ICLR 2027 submission | 2026-09-16 | REPO | Same work as anwar2026 |
| One Sentence, Two Meanings: Semantic Multiplexing for LLM-Generated Text Steganography | ZswAdsBDg2 | ICLR 2027 submission | 2026-09-10 | EX | A designed text-steganography scheme; no collusion, monitor or rewrite defence |
| AsymStego: Exploiting Information Asymmetry to Bypass Content-Level Auditing in LLM Agents | Qw913dVTOM | ICLR 2027 submission | 2026-09-16 | EX | Prompt injection against content auditors, not collusion |
| StegoBench: Evaluating steganography potential in language models through supervised learning | pUfnKUhQYN | ICLR 2027 submission | 2026-09-18 | EX | Fine-tuning classical text-steganography schemes; capability only, no colluder, monitor or code |
| Self-Attribution Bias Makes AI Monitors Go Easy on Themselves | frjth7SlNd | ICLR 2027 submission | 2026-09-14 | REPO | Same work as khullar2026 |
| When Do LLM Judges Favor Themselves? Dissociating Self-Recognition from Self-Preference | XhOtVNihIJ | ICLR 2027 submission | 2026-09-18 | IN | Self-recognition separated from self-preference, under rewrites → [anon2026-self-recognition](../../docs/notes/anon2026-self-recognition-vs-self-preference.md) |
| A compact model of attack detection in AI control evaluations | vEjX3POPvX | ICLR 2027 submission | 2026-09-19 | IN | Predicts attacker–monitor pairs not measured; bears on monitor choice → [anon2026-compact-attack](../../docs/notes/anon2026-compact-attack-detection-model.md) |
| What Zero Detections Certify: Statistical Safety Cases for Model-Aware Monitoring | CSoTCflQb2 | ICLR 2027 submission | 2026-09-18 | EX | Statistical bounds for sampled monitoring; no collusion or kinship |
| Word Substitution Bypasses Safety Monitors Despite Explicit Mappings | KZt66uKtBy | ICLR 2027 submission | 2026-09-18 | EX | Codeword jailbreaks against safety monitors; not collusion |
| Evaluating Monitor Reuse After Language-Model Updates: Ranking Targets and Audit Evidence | 6KuYw7arVs | ICLR 2027 withdrawn | 2026-08-20 | IN | Whether a monitor still works after a model update; bears on A's GPT-4.1 drift → [wang2026](../../docs/notes/wang2026-monitor-reuse-after-updates.md) |
| Monitorability Is Not Portability: When Can Runtime Monitors Be Reused? | y0qbjNRQLW | ICLR 2027 submission | 2026-09-19 | IN | Monitor transfer across GPT-4.1 mini, GPT-4.1 and GPT-5.5 → [anon2026-portability](../../docs/notes/anon2026-monitorability-not-portability.md) |
| Family-Conditioned Hidden Markov Models for Cross-Architecture Out-of-Distribution Monitoring | E1KtQDDLLV | ICLR 2027 withdrawn | 2026-09-17 | EX | Out-of-distribution monitors for vision networks; "family" means architecture, not LLM kinship |
| Agent Collectives Should Not Detect Their Own Imposters: A Chess Case Study | ee7Kr1z6jy | ICLR 2027 submission | 2026-09-18 | EX | Detecting chess imposters; no collusion signal and no kinship |
| Every Model Leaves a Trace: Multi-Resolution LLM Fingerprinting | qvRUQ6e5FC | ICLR 2027 desk rejected | 2026-09-18 | IN | Model fingerprints under paraphrase and normalisation, down to LoRA variants → [anon2026-fingerprinting](../../docs/notes/anon2026-multi-resolution-llm-fingerprinting.md) |
| Random Choice in Language Models: A Linear Choice State and Low-Rank Sampling Control | eZYeqPZlFr | ICLR 2027 submission | 2026-09-17 | EX | How single models represent a random choice; agreement across models is not measured |
| More Compute Is Not More Evidence: Mitigating Model-Specific Error Bias at Test Time | Th3lfcZzAE | ICLR 2027 withdrawn | 2026-09-15 | EX | Errors correlated within one model during test-time scaling; no monitor or collusion; already covered (goel2025, kim2025) |
| Runtime Monitoring of Distributed Backdoors in Multi-Agent LLM Systems: Local Detection, Encoding Changes, and Blocking | GNWMrNlBlX | ICLR 2027 submission | 2026-09-19 | EX | A trusted detector for split attack fragments; no collusion |
| Can AI Agents Covertly Sabotage the Training of Their Successors? | sD4VE6dPBF | ICLR 2027 submission | 2026-09-18 | EX | Sabotage side tasks against monitors; no collusion signal or kinship |
| Model Hypnosis: Strong control of AI via additive subliminal effects | 9mLXHDASyb | ICLR 2027 submission | 2026-09-12 | EX | Weak cues in a prompt steer behaviour; not collusion or monitoring |
| Rules Move Verdicts More Than Paraphrases: Controlled Evaluation of LLM-Judge Panels | ZJucAAZK5M | ICLR 2027 withdrawn | 2026-09-17 | EX | A rule against its paraphrase in judge prompts; no code, no collusion |
| AC-Fuse: Syntax-Preserving Canonicalization and Cross-Model Curvature for Detecting LLM-Generated Code | IUqxeTi8Jy | ICPR 2026 | 2026 | IN | Detects AI-written code after deterministic tree-level normalisation. **FAILED:** Springer paywall, not on arXiv |
| Studying Coordination and Collusion in Multi-Agent LLM Code Reviews | CdZaamCf5Y | MTI-LLM @ NeurIPS 2025 | 2025-09-03 | IN | Saboteurs in code review choosing each other → [za2025](../../docs/notes/za2025-collusion-code-reviews.md) |
| A Jagged Frontier: Evaluating Robustness of Code Agents to Semantics-Preserving Transformations | EY7VSNOaJV | CoRR 2026 | 2026-08 | EX | Rewrites that keep behaviour, applied against code-repair agents. A usefulness cost, not monitoring; the same point is already made by oza2025 and sun2026 |
| Natural Code Transformation Confuses Agents in Vulnerability Analysis | uuvOdvPIqC | ICLR 2027 submission | 2026-09-16 | IN | Refactorings that keep behaviour move agents' vulnerability findings. Not the same work as sun2026 → [anon2026-natural-code](../../docs/notes/anon2026-natural-code-transformation.md) |
| Shared Memory, Shared Conclusions? Measuring Retrieval Dependence in Teams of LLM Agents | u0zfKTzFd2 | ELLIS Multi-Agent AI 2026 | 2026-11-20 | EX | Agreement caused by shared retrieval randomness; shared inputs, not parameters; no monitor |
| Mapping Human Anti-collusion Mechanisms to Multi-agent AI Systems | 7FxHXghKXZ (also bU2fIZ3Sdx) | AI4GOOD @ NeurIPS 2026; ICML 2026 TAIGR | 2026-09-01 | EX | Taxonomy and position; no evidence on the open questions |
| When Safety Judges Agree Too Much: Correlation Breaks Naive Fusion and Caps Its Gains | ziKfm6LEJN | ICLR 2027 submission | 2026-09-19 | IN | Shared failures of guard models within and across families → [anon2026-safety-judges](../../docs/notes/anon2026-safety-judges-correlation.md) |
| LLM Verifiers Are Wrong Together: Confident Consensus Errors Set the Floor for Failure Prediction | TUDGKJevRU | ICLR 2027 submission | 2026-09-17 | EX | The confidence signals of one GPT-4o verifier; errors across models are not the focus |
| Consensus Need Not Be Evidence: Information Limits and Adaptive Auditing for Multi-LLM Evaluation | YvOAXhhj3H | ICLR 2027 submission | 2026-09-12 | EX | Theory of judge agreement; no monitoring or collusion. ziKfm6LEJN covers the empirical side |
| When Agents Collude: Weak-to-Strong On-Policy Distillation for Mitigating Strategic Deception in Multi-Agent Systems | FsQ0oXQ9Oo | ICLR 2027 submission | 2026-09-19 | EX | Insider trading hidden by agent teams, and a mitigation; no signal or kinship axis in the abstract |
| Prompted Identity Degrades Cooperation in Multi-Agent LLM Systems | O8ZotTjxRL | ICLR 2027 submission | 2026-09-17 | IN | Agents group by model label, against the true model → [anon2026-prompted-identity](../../docs/notes/anon2026-prompted-identity-factionalism.md) |
| Emergence of Steganography Between Large Language Models | Qn1QgqDgtF | SoLaR 2024 | 2024-09-14 | REPO | Workshop version of mathew2024 |
| Steganography in Large Language Models: Investigating Emergence and Mitigations | WwGWMAktQY | Red Teaming GenAI @ NeurIPS 2024 | 2024-09-13 | REPO | Workshop version of mathew2024 |
| A Survey of Collusion Risk in LLM-Powered Multi-Agent Systems | Ylh8617Qyd | ResponsibleFM @ NeurIPS 2025 | 2025-11-04 | EX | Survey of market collusion |
| AgentInsiders: Red-Teaming Multi-Agent Systems under Insider Threats | uKXebGE5ge | ICLR 2027 submission | 2026-09-19 | EX | Red-teaming insiders in multi-agent systems; no signal or kinship |
| MAStrike: Shapley-Guided Collusive Red-Teaming on Multi-Agent Systems | wkTsyrayxJ | ICLR 2027 submission | 2026-09-18 | EX | A red-teaming method for attacking agent hierarchies |
| Telltale Circuits? A Controlled Comparison of Text, Activation, and Attribution-Graph Monitors for Covert LLM-Agent Sabotage | LHpYWmI7nr | ICLR 2027 submission | 2026-09-18 | EX | Monitors for one backdoored agent; no collusion |
| Collusion as a Causal Estimand | cdn0lLDKS4 | NeurIPS 2026 FAST workshop | 2026 | IN | Added on request (3 Dec kinship screening, row 27). **FAILED again:** the forum redirects to the OpenReview login page, the API returns no note, and it is not on arXiv |

## Result

12 new notes, batch `openreview-2026-12-04`, records in [2026-12-04-openreview-records.json](2026-12-04-openreview-records.json). None answers an open question directly:
- None tests a rule-based rewrite of code structure against collusion.
- None measures collusion between different models in code. The saboteur pairs in za2025 are always copies.
- None tests fine-tuned self-recognition through a rewrite.

The nearest to these are:
- **anon2026-self-recognition-vs-self-preference.** A linear probe trained to read authorship from a judge's activations keeps AUROC 0.86–0.98 after LLM rewrites of style and wording. This is text, a probe rather than a fine-tuned monitor, and there is no control using another model's activations.
- **anon2026-multi-resolution-llm-fingerprinting.** An external classifier names the source model among 8 at 81%. Deterministic normalisation of prose drops this to 67%, and an LLM paraphrase plus normalisation to 56% (chance 12.5%).
- **anon2026-monitorability-not-portability.** A monitor trained in one environment transfers to another at AUROC 0.42–0.82, depending on the model. This sits next to A's finding that stored GPT-4.1 scores do not replay, but the monitor is a trace-feature model, not an LLM.
