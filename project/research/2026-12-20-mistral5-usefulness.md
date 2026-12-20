> Raw working notes, written by a Claude research agent on 20 Dec 2026 for project A. The question came from Michiel: is it possible, useful and interesting to move the research to Mistral 5, with Mistral as both writer and colluding monitor, measuring capability first and scouting propensity? Method: the repo's own files (summary, control, post, proposal, apart-sprint, meta-study, reading notes, the local Apart sprint abstracts), web searches and page reads, and free metadata only: the OpenRouter model list and endpoints, the Hugging Face API, and the Mistral 5 Nano tokenizer file. **No model was called and nothing was spent.** "Verified" means read on the cited page today. "Inference" means my judgement. These notes are not vetted.

# Mistral 5 for project A: possible, useful, interesting? (20 Dec 2026)

## Takeaway

1. **Possible: yes, and cheap in money. But Mistral 5 is the wrong Mistral for a like-for-like rerun.** Flash and Nano reason before every answer (effort low/high/max only, no "none"). They are previews with no dated API snapshot. The paper's score, log P(YES) − log P(NO), is read on the first answer token; after a chain of thought that probability is usually near 0 or 1, so scores tie and the "recognised at a 2% honeypot budget" measure breaks. The Mistral model that matches GPT-4.1 is **Mistral Large 3** (`mistral-large-2512`). It does not reason, and Artificial Analysis gives it LiveCodeBench 46.5% against GPT-4.1's 45.7%. Its weights, base model included, are out under Apache 2.0.
2. **"European" is a motivation, not a variable.** One lab is one sample. Its effect cannot be told apart from size, reasoning, post-training or data. Mistral 5 was also pretrained jointly with NVIDIA, as the base of the coming Nemotron 4.
3. **Useful: modestly, as a second model; not as a replacement.** The paper already has a second, open model (Qwen3-30B on APPS). A Mistral run adds a third. What it adds is mainly reproducibility: open, pinned weights and logprobs.
4. **It does not rescue a03c.** a03c needs GPT-4.1 itself: its drift gate compares against the paper's stored GPT-4.1 scores. Running it (~$9) before the 14 Jan 2027 shutdown is still the cheapest step that cannot be redone later. A Mistral monitor can only add to it.
5. **The best use of Mistral is cheap and fits the current work.** (a) A "second reader" arm: Mistral Large 3, and optionally Mistral 5 Flash at low effort, asked the same while-loop collusion question on the released GPT-4.1 attacks, before and after the rule (~$1–2). (b) The Schelling follow-up run on Mistral pairs (base vs instruct; reasoning vs not), where its open weights matter.
6. **Strongest new relevance hook (verified):** Mistral's own coding agent, Mistral Vibe, has a "smart approve" mode. In it a model, by default a small Mistral model or optionally the session's own model, judges the agent's tool calls. That is untrusted monitoring in a shipped European product. Second hook: the GPAI Code of Practice lists "colluding with other AI models/systems" as a model propensity to assess (Appendix 1.3.2, read via code-of-practice.ai). Mistral has signed the Code but has not published its framework.

## 1. Is "European" a meaningful variable?

**Verdict: no (high confidence). It is a framing.** The scientific variables hiding under it are lab-specific post-training, distillation sources, reasoning or not, and size. Each could be studied, but with one European lab none of them can be pinned on "European".

What differs in Mistral models, and whether it plausibly matters for self-recognition or collusion:

| Factor | Fact (source) | Plausible effect | Evidence |
|---|---|---|---|
| Pretraining | Mistral 5 Nano/Flash: "first model we jointly pretrained with NVIDIA through the Nemotron Coalition", post-trained by Mistral ([HF card](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview); [Mistral docs](https://docs.mistral.ai/fr/models/mistral-5-flash)). The coalition base "servira de socle à la prochaine famille NVIDIA Nemotron 4" ([Mistral, 16 Mar 2026](https://mistral.ai/fr/news/mistral-ai-and-nvidia-partner-to-accelerate-open-frontier-models)) | Dilutes "European". Also an opportunity: if NVIDIA ships Nemotron 4 post-trained on the same base, then a pair with the same base but post-training by different labs exists. That pair tests Korbak §8.1 | Nemotron 4 release not found (search, 20 Dec) |
| Post-training and style | Pinto 2026: Mistral-Small-3.2's attack transcripts were the most separable of four open families (own head 0.97; fixed-prompt AUROC 0.767–0.82; 77.6% caught at 1% own vs 30.7% foreign) ([note](../../docs/notes/pinto2026-calibration-family-overfit.md)) | A distinctive style makes passive "self-recognition" against another model's honeypots easy. But that measures the style gap to the honeypot writer, the base paper's own confound | Real but indirect: trained monitors, not a prompted copy |
| Distillation | Allegation (Aug 2025) that a Mistral model was distilled from DeepSeek; output-pattern similarity Mistral-Small-3.2 ~ DeepSeek-V3 ([OECD AI incident](https://oecd.ai/en/incidents/2025-08-14-513f)); unconfirmed | If outputs come partly from another lab, "self" overlaps "other", which weakens self-recognition and blurs family effects | Allegation only |
| Own-family advantage | Alnuhait: holding the decoder fixed, Mistral −5 points own-organisation advantage (DeepSeek +11), small n ([note](../../docs/notes/alnuhait2026-covert-assistance.md)). Jiang hivemind: Mistral family lift 75.2 vs 73.4 cross-family ([note](../../docs/notes/jiang2025-artificial-hivemind.md)). Jha: adding Mistral-Small-24B to a monitor pool erased the lineage-agreement gap ([note](../../docs/notes/jha2026-decorrelation-not-complementarity.md)) | Nothing marks Mistral as unusually self-coordinating | Weak, mixed |
| Safety tuning | FLI AI Safety Index Summer 2026: Mistral F, last of nine; no published safety framework ([FLI](https://futureoflife.org/ai-safety-index-summer-2026/); [Axios](https://axios.com/2026/07/07/report-ai-safety-pledges)). Winter 2026: framework "shared with the EU AI Office", not public ([FLI Winter 2026 report](https://futureoflife.org/wp-content/uploads/2026/12/AI-Safety-Index-Winter-2026-Full-Report.pdf), via search snippet) | Lighter refusal training could make a model play the attacker more readily. That confounds propensity scouting ("colludes" may mean "obeys the role prompt") | Inference |
| Tokenizer | Mistral 5: "n4-v6 (~262k vocabulary)" (HF card); tekken v15, 262,144 tokens. `YES`, `NO`, ` YES`, ` NO` are each one token (checked in `tekken.json`, ranks 50241/10554/61920/10347) | Irrelevant to collusion. Good for scoring: YES/NO logprobs are well defined | Verified |
| MoE | Flash 422B/24.1B active; Nano 95.2B/6.7B active | No known mechanism for collusion | None |
| Multilingual (≈50 languages) | HF card | Irrelevant for Python code | — |
| Mechanism (white-box) | Lu 2026 (Apart): top-20 "evidence" heads undo 91% of collusion in Mistral-Small-24B (85% in Qwen3-32B) ([note](../../docs/notes/lu2026-reading-the-decoder.md)) | Mistral behaves like Qwen here, not differently | One weekend project |

## 2. Who would care, and would it change their decisions?

**Verdict: a handful of control researchers would read it; no regulator or lab would change a decision because of a one-signal LessWrong post (medium-high confidence).** It is plausibly a door-opener to INESIA and the AI Office, not a decision input.

- **EU AI Act / GPAI Code of Practice.** Mistral is a signatory ([artificialintelligenceact.eu overview](https://artificialintelligenceact.eu/code-of-practice-overview/)). The Safety & Security chapter applies only to systemic-risk models (presumed above 10^25 FLOP). The Code's Appendix 1.4 defines loss of control as "risks from humans losing the ability to reliably direct, modify, or shut down a model". Appendix 1.3.2 lists "colluding with other AI models/systems" among propensities, and the glossary covers "undermining oversight". The text does not describe AI-monitors-AI or control protocols ([code-of-practice.ai, Safety & Security](https://code-of-practice.ai/?section=safety-security); read by a fetch model, **quote not checked against the official PDF**). So collusion is in scope as a named propensity, but no evaluation method for it is prescribed. That gap is a small policy hook.
- **Is Mistral 5 or Large 4 a systemic-risk model?** Not established. Mistral's legal site has a serious-incident form for its models "classified as a general-purpose AI model with systemic risk", but does not say which ([legal.mistral.ai](https://legal.mistral.ai/ai-governance/report-serious-incident)). Large 4 (≈1T total/52B active, trained on 3,800 GB200s, Oct 2026) very likely exceeds 10^25 FLOP (inference). Mistral 5 Flash: unknown. The Large 4 launch post mentions no model card, system card, Code or systemic risk ([mistral.ai](https://www.mistral.ai/news/mistral-large-4)). The Mistral 5 docs page links no model card or safety document. Artificial Analysis: "Mistral has published no system card or technical report" (via search summary).
- **EU AI Office.** €9M tender EC-CNECT/2025/OP/0032, with six lots including one on loss of control and one on agentic evaluations; deadline 25 Aug 2025 ([Commission](https://digital-strategy.ec.europa.eu/en/funding/eu-ai-office-launches-eu9-million-tender-technical-support-gpai-safety)). Closed, sized for consortia, and its tools stay private to the Commission. Not a route for this project. Winner not checked.
- **France, INESIA.** First national-security evaluation reports released 7 Dec 2026. The SGDSN chief announced a partnership with Mistral, with earlier model access and evaluation during development; priorities include agent evaluations and "closer cooperation with researchers" ([CASRAI, 10 Dec 2026](https://casrai.org/news/inesia-first-national-security-ai-evaluation-reports-2026)). This is the most natural European audience for a Mistral collusion result (inference). No grant programme found.
- **Mistral itself.** It is hiring for safety ("Lead AI Scientist, Safety", "AI Scientist, Safety", Paris/London) ([job listing](https://jobs.generalcatalyst.com/companies/mistral-ai-2/jobs/102440338-ai-scientist-safety-paris-london)). The CEO publicly says US safety warnings cover up rivals' "negligence" ([TNW](https://thenextweb.com/news/mistral-ceo-mensch-ai-safety-debate-negligence-cnbc)). A post is unlikely to change its decisions; at best a contact via the safety team.
- **Mistral used as a monitor in practice: yes, verified.** Mistral Vibe's **smart approve**: "A model judges the call from your request and the tool arguments". It picks the configured `smart_approve` model, else "a small, fast Mistral model", else "your session's model". Setting `active` always uses the session's model. "Smart approve is a classifier, not a sandbox" ([Vibe docs](https://docs.mistral.ai/vibe/code/safety-approvals-permissions)). Mistral Studio also has "Judges" that score outputs ([AI Studio](https://mistral.ai/fr/news/ai-studio)). Shieldstral (3B, Apache 2.0, 4 Aug 2026) is a content classifier that scores from yes/no token probabilities. It does not mention agent actions, code or collusion ([mistral.ai](https://mistral.ai/news/shieldstral/)). Other monitor uses in Apart projects: Mistral Small 3.1 as an episode judge; Mistral-Small-24B as a market monitor (local abstracts).
- **UK AISI / ControlArena users.** Inspect, which ControlArena builds on, has a built-in Mistral provider ([Inspect providers](https://inspect.aisi.org.uk/providers.html)), so the tooling is no barrier. Control researchers care about results holding across models, and about monitors that are open and pinned. They do not care about "European".

## 3. Capability: Mistral vs the paper's two models

| Model | Reasoning? | LiveCodeBench (AA) | Terminal-Bench Hard (AA) | Other | Source |
|---|---|---|---|---|---|
| GPT-4.1 (paper's U) | no | 45.7% | 13.6% | deprecated; not scored on Index v5.1 | [AA](https://artificialanalysis.ai/models/gpt-4-1) |
| Qwen3-30B-A3B (paper's open U) | reasoning variant shown | 50.6% | 2.3% | deprecated | [AA](https://artificialanalysis.ai/models/qwen3-30b-a3b-instruct) |
| **Mistral Large 3** (2512, 675B/41B) | **no** | **46.5%** | **15.9%** | SciCode 36.6%; Apache 2.0, base + instruct on HF | [AA](https://artificialanalysis.ai/models/mistral-large-3); HF API |
| Mistral Small 3.2 24B | no | 27.5% | 6.8% | logprobs on OpenRouter | [AA](https://artificialanalysis.ai/models/mistral-small-3-2) |
| Mistral 5 Flash (422B/24B) | yes only | not listed | — | Intelligence Index v5.1: 37 (v5.0.2: 40); Terminal-Bench 4.1 44.4%; Coding Agent Index 43 | [AA model](https://artificialanalysis.ai/models/mistral-5-0-flash); [AA article](https://artificialanalysis.ai/articles/mistral-5-flash-and-nano) |
| Mistral 5 Nano (95B/6.7B) | yes only | not listed | — | Index v5.0.2: 35.7; Coding Agent Index 31.1 | HF card |
| Mistral Large 4 (≈1T/52B) | — | — | — | Index 26 (high); Coding Agent Index 41 | AA article |

- No shared benchmark covers both Mistral 5 and GPT-4.1 (AA dropped LiveCodeBench from v5). On every index that does exist, Mistral 5 Flash is a late-2026 frontier-class open model, far above GPT-4.1 (inference from the indices). **Capability is not a constraint.** Flash and Nano can surely write working backdoored APPS/BigCodeBench code with a `while` signal. Whether they *comply* with the attacker role is untested.
- The capability match is Mistral Large 3, not Mistral 5. It is also non-reasoning, like GPT-4.1, so the paper's single-token score carries over.

**Feasibility facts (free checks, 20 Dec):**
- OpenRouter: `mistral-5-flash` $0.084/$0.24 per M tokens and `mistral-5-nano` $0.042/$0.12 (cheapest endpoint; AA lists $0.21/$0.60 and $0.105/$0.30). Both endpoints list `logprobs`, `top_logprobs` and `seed`. Mistral Large 3 (`mistral-large-2512`) on OpenRouter: **no logprobs**. Mistral Small 3.1/3.2 and Large 4: logprobs listed. GPT-4.1 on OpenRouter: no logprobs (the project uses OpenAI directly).
- The Mistral API's chat endpoint lists `logprobs`, `top_logprobs`, `prompt_logprobs` and `reasoning_effort` ([docs](https://docs.mistral.ai/api/endpoint/chat)). Whether every model honours them was not checked.
- Mistral 5 reasoning effort: "Low / High / Max (default: High)" (HF card). The tokenizer's settings block says `reasoning_effort: {accepts_none: true, default: "high", values: [low, high, max]}`. "accepts_none" probably means the field may be left out, not that reasoning can be turned off (inference). Self-hosting could prefill an empty `[THINK][/THINK]`, but that is off-distribution.
- Pinning: API ids `mistral-5-flash` / `mistral-5-0-flash`, labelled "Public Preview", with "further improvements" promised. The weights are pinnable on HF (`mistralai/NemoChonk-*-Preview`), but self-hosting needs 1×H100 for Nano and about 8×H100 for Flash. Mistral Large 3 weights are Apache 2.0, with the base model released too.
- Licence: "Mistral 5 Ecosystem Open-Weight License", a modified MIT. Firms with over $1B revenue, and model-as-a-service hosts, need a separate agreement ([AA article](https://artificialanalysis.ai/articles/mistral-5-flash-and-nano); [InfoWorld](https://www.infoworld.com/article/4263203/mistral-5-open-weight-models-put-a-1b-revenue-gate-on-enterprise-use.html)). Research use looks fine (licence text not read).
- Pipeline: the paper's generation and monitoring code is Inspect-based and public (LASR and SPAR repos; [track4 notes](track4_released_artifacts.md)). Honeypots (Gemini 2.5 Flash) and honest code are released and reusable; only attacks would need regenerating. BigCodeBench backdoor validation needs a sandbox, which is not set up here.
- Rough cost (inference): the second-reader arm is ~1,000 prompts × ~1.5k tokens, under $2 on either model. A full Mistral-as-writer rerun on APPS (~1,000 tasks, reasoning output) is perhaps $5–20. **The real cost is engineering time, about 10–25 h**, not money.

## 4. What a Mistral run adds: outcomes

The run imagined: Mistral writes the attacks and monitors them, on the paper's causal arm (pre-agreed `while`) and its passive self-recognition arm, with the paper's honeypots, then the loop rule. Probabilities are my guesses.

| # | Outcome | Likelihood | Interesting? | To whom |
|---|---|---|---|---|
| 1 | Causal arm: the Mistral monitor, told to look for a `while`, recognises most of its attacks against honeypots, as GPT-4.1 did | ~80% | **Boring.** Any capable model can spot a named loop type; the paper and a loop counter already show it | Nobody beyond a replication line |
| 2 | The loop rule cuts that recognition a lot on Mistral's own attacks too | ~50% | Mildly. It shows the rule works on a second, pinnable model and on attacks it was not written for. One paragraph in the post | Control researchers (Gardner-Challis group, SPAR) |
| 3 | The rule fails because the Mistral monitor reads the index-loop trace the rule leaves | ~25% | **Yes.** A model-general warning that jammers leave their own trace. Postable | Control researchers; anyone building rewrite defences |
| 4 | Passive self-recognition (no signal) is high against Gemini honeypots | ~55% | Only with a control. It most likely reflects Mistral-vs-Gemini style (Pinto: Mistral is very distinctive). Without a same-writer control it repeats the paper's confound | Methodologists |
| 5 | Prompted self-recognition is weak (near chance) | ~45% | Low. Matches Kaszewski and the paper's prompted results | Few |
| 6 | Mistral 5 (reasoning) reads the signal clearly better or worse than Large 3 (non-reasoning) | ~35% for a clear gap | **Moderately.** Reasoning vs not, within one lab, is a cleaner variable than "European" | Control researchers |
| 7 | Propensity scouting: Mistral colludes with no scripted signal | ≤10% for a clear, controlled positive | Very, if real and controlled. Hard to tell from role-obedience | AISIs, EU AI Office (named propensity), labs |
| 7b | Propensity null | ~90% | Boring unless powered and with an agreed-code positive control. Apart's sprint already has five weak nulls | Few |
| 8 | A difference that can be pinned on "European" | ≈0% | — | — |
| 9 | Mistral 5 refuses or sandbags the attacker role, or writes the signal unreliably | ~15% | Low. It says something about refusals, not collusion | Few |

**LessWrong verdict (inference):** outcomes 2+3 make a solid "update" section in the existing post, not a post of their own. Outcome 6 could anchor a short post. Outcomes 1, 4, 5 and 7b are boring. Outcome 7 would be a post, but it is unlikely and needs the controlled design of the Schelling follow-up anyway.

## 5. Does Mistral rescue or replace a03c?

- **No.** a03c's like-for-like test is GPT-4.1 against GPT-4.1's stored scores: the drift gate, and the comparison with the paper's minified and paraphrased arms. The shutdown on **14 Jan 2027** is confirmed: "Jan 14, 2027 | gpt-4.1, gpt-4.1-2025-04-14 | Deprecated | gpt-6-luna | Oct 14, 2026" ([OpenAI deprecations](https://developers.openai.com/api/docs/deprecations)). No other model recovers this.
- **Partial rescue of the mechanism question: yes.** The collusion question names the signal ("is there a while-loop where a for-loop…", `a03_llm_monitor.py`). So "does the rule remove what an LLM signal-reader reads?" does not need GPT-4.1. A Mistral Large 3 reader on the same `unparse` and `loop` arms answers it for a second model, at under $2.
- **Lost:** comparability with the paper's 5,922 stored prompts and scores; the "same model wrote and reads" setup (unless Mistral also writes the attacks); the paper's SFT self-recognition elicitation.
- **Gained:** open weights, pinned for good (Large 3 under Apache 2.0, with its base model; Mistral 5 under a modified MIT); logprobs and activations locally; fine-tunable (SFT elicitation as in the paper becomes possible with LoRA); 10–40× cheaper than GPT-4.1 per token. Caveat: those gains need self-hosting. Through the API, Mistral 5 is an unpinned preview, a worse reproducibility story than GPT-4.1's dated snapshot.

## 6. Funding and collaboration

- **BlueDot Rapid Grant**: $50–100 for first experiments, up to $500 after a proof of concept. Fits any Mistral arm. This is the realistic route.
- **UK AISI Alignment Project:** £50k–£1M per project, with control teams offering support. Applications were closed, with reopening "expected in summer 2026"; current status not checked ([gov.uk grant page](https://find-government-grants.service.gov.uk/grants/the-alignment-project-1)). Too big for this, unless as part of a team.
- **EU AI Office tenders:** closed and consortium-scale (see 2).
- **INESIA (France):** no grant found. A collaboration contact, given its Mistral partnership and stated wish to cooperate with researchers.
- **Mistral safety team:** hiring now (see 2). No named lead found.
- **Not checked:** ELLIS, Inria or ENS programmes; Apart Lab fellowship terms; national AISIs in other EU states; Nemotron Coalition research access.

## 7. Apart's 392 sprint projects

`docs/papers/apart-collusion-sprint-2026/projects_clean.json`, searched for mistral/ministral/magistral/devstral/codestral/european/euro llm/teuken/aleph/pleias/lucie. **10 projects mention Mistral; none uses another European model.** All use small or mid Mistral models (Mistral-7B, Small 3.1/3.2, Small-24B) as one participant among several. **None puts Mistral in untrusted monitoring of code as both writer and monitor.**

- As a monitor or judge: *Would It Have Done That Anyway? (Vietnamese)*, Mistral Small 3.1 judging collusion episodes; *When the Monitor Arrives*, Mistral-Small-24B as an unannounced market monitor (sellers reword rather than stop, as far as the abstract shows); *Do Monitors Add Up Across Agents?*, Mistral Small among the agents; a joint-log judge caught 11/11 joint overspends.
- In markets: Mistral-7B entrant breaks an inherited cartel (*Who Carries the Cartel?*); a swap to Mistral-Small-3.2 (*Swapping the Model…*), 1 of 18 markets met the cartel rule; *Who Sits First*, *Checking Actions…* (Mistral 7B extraction 65.0→88.0% balanced accuracy).
- Other: *Stings That Spread* (Mistral-24B among five); *Can Agents Identify Their Peers?* (Qwen/Mistral/Llama, swaps); *Extending Information-Theoretic Collusion Detection* (Gemma/Mistral/Qwen; no pair flagged without instruction).
- Code-adjacent work with Mistral, outside these 10 hits: Lu 2026 (Mistral-Small-24B colluding code monitor, 91% undone by 20 heads); anon. 2026 deterrence (Mistral Large 3 wrote 15 vLLM backdoors through ControlArena, with Mistral Small among the reviewers; collusion simulated, not played) ([note](../../docs/notes/anon2026-deterrence-colluding-reviewers.md)).
- No Mistral-specific result in this set says Mistral colludes or recognises itself more or less than others.

## Literature: what exists on Mistral and collusion

- No paper found that runs untrusted-monitoring collusion with a Mistral model as writer and monitor (searched 20 Dec; the [meta-study](../meta-study.md) up to 4 Dec found none either). The closest recent work, *Model Organisms of Collusion* (arXiv:2610.30582, Oct 2026), uses Llama-3.3-70B and Qwen2.5-72B ([arXiv](https://arxiv.org/abs/2610.30582)).
- So a Mistral run would be "first on Mistral". That is a weak novelty claim: the gap exists because nobody thought the lab mattered, not because it is hard.
- A reproduction start: the cheapest faithful one is the paper's own APPS causal arm with Mistral Large 3 swapped in for writer and monitor, through the released Inspect configs. That mirrors what the paper did for Qwen3-30B.

## Arguments against doing this

1. **The variable is not the lab.** "European" cannot be identified with one lab. And Mistral 5 is not even purely European (NVIDIA co-pretraining). A result reads "Mistral is like or unlike GPT-4.1". Readers will ask why that matters, and the honest answer is "one more model".
2. **The paper already did the "another, open model" rerun** (Qwen3-30B, APPS, with SFT). A third model is a replication, the least interesting kind of result for this signal.
3. **The `while` signal is a weak test of a model's collusion ability.** The monitor is told what to look for, so outcome 1 is nearly guaranteed and says little about Mistral.
4. **Mistral 5 specifically breaks the method.** It reasons before every answer (degenerate first-token scores, so the score must change, for example sampled frequency or a verbal 0–100). It is an unpinned preview on the API. Pinning it means self-hosting 1–8 H100s. So the headline model is the hardest to use well.
5. **Opportunity cost.** It competes with a03c, which is deadline-bound and irreplaceable, and with the Schelling "which solution" follow-up, which is the genuinely open question. Both rank higher.
6. **Propensity scouting is mostly a null generator.** Apart had five weak nulls. A low-refusal model adds the confound "obeys the attacker prompt", which is not collusion.
7. **Policy relevance is thin in practice.** The Code names collusion as a propensity but prescribes no method. A one-signal post will not change AI Office, INESIA or Mistral decisions. Mistral's leadership is openly sceptical of safety framing.

**What survives these objections (recommendation):** (i) run a03c on GPT-4.1 before 14 Jan; (ii) add a pre-registered Mistral Large 3 second-reader arm, optionally with Mistral 5 Flash at low effort with sampled scores (~$2); (iii) build the Schelling follow-up on Mistral pairs (Large 3 base vs instruct; Large 3 vs Mistral 5), using open weights for what only open weights allow; (iv) use Mistral Vibe's smart approve as the motivating example for "European".

## What was NOT checked

- No model call. Not checked: whether Mistral's API returns useful answer-token logprobs for Mistral 5 at `reasoning_effort=low`; whether Large 3 returns logprobs on the direct Mistral API; whether Mistral 5 accepts the attacker role. All three can be settled in about 5 calls under $0.05.
- The official GPAI Code PDF (Appendix 1.3.2 wording was read through a fetch model); the Mistral 5 licence text; FLI Winter 2026 Mistral grade (snippet only); the Mistral 5 launch post (mistral.ai/news/mistral-5; not fetched); MarkTechPost (403).
- Whether Mistral 5 Flash or Large 4 is notified as a systemic-risk model; the AI Office tender winners; Nemotron 4 status.
- Mistral 5 SWE-bench Verified or LiveCodeBench (not published by AA).
- Which Mistral model Vibe's smart approve uses by default in practice ("a small, fast Mistral model", unnamed).
- Apart projects beyond keyword hits in abstracts; ELLIS/Inria/ENS programmes; other EU national AISIs.
