> Research notes written by a Claude research agent on 20 Dec 2026 for project A, at the request of the coordinating session (Michiel's question: can the experiment be rerun with Mistral 5 as U, writer and colluding monitor?). Raw working notes, not vetted. Scratch paths below are temporary and may disappear.

# Mistral 5 as U: what the paper's pipeline needs, what Mistral serves, cost and blockers

**How this was researched.** Read-only and $0. I read code in shallow clones of the two repos, public pages and public JSON endpoints that need no key: OpenRouter's `/api/v1/models` and `/endpoints`, the Hugging Face model API and raw files, and HTTP range reads of headers in the released HF dataset. No code from the repos was run, nothing was installed, and no model API was called. A helper agent read the Mistral docs, the Inspect source on main, RunPod prices and the literature. Its findings are marked **[helper]**. I re-checked the most important of them myself: the OpenRouter endpoints, the HF model cards, the tokenizer split and Inspect 0.3.133. Those are marked **[re-checked]**.

**Path shorthands**
- `S` = `/private/tmp/claude-501/s/927633796120/scratchpad/pipeline`
- `LASR` = `S/lasr`: github.com/NelsonG-C/lasr-labs-2025-control-project, HEAD `455103e` (2026-09-14).
- `SPAR` = `S/spar`: github.com/jedrzej-kolbert/spar-2026-untrusted-monitoring, HEAD `1aa9e7d` (2026-12-13). It is newer than the `577b6d2` that track 4 read.
- `PKG` = `src/lasr_labs_2025_control_project`.
- `I133` = `S/inspect133`: Inspect 0.3.133 provider sources, fetched from the `0.3.133` tag on GitHub. SPAR pins `inspect-ai==0.3.133` (`SPAR/pyproject.toml:26`).
- `OR` = `S/or/*.json`: OpenRouter responses saved on 20 Dec 2026.

---

## Takeaway

1. **Mistral 5 can be made to work, but not by changing the model string alone.** OpenRouter lists `logprobs` and `top_logprobs` for both Mistral 5 models, served by Mistral itself **[re-checked]**. Mistral's own API reference documents `logprobs`, `top_logprobs`, `prompt_logprobs` and `top_prompt_logprobs` **[helper]**.
2. **The real problem is reasoning.** Both model cards say "Reasoning effort | Low / High / Max (default: High)", and no "off" setting is documented **[re-checked]**. The paper's score assumes the first YES/NO token is the answer. With a model that thinks first, three things can go wrong:
   - the reasoning text contains "no" tokens, which the parser would pick up;
   - after reasoning, the answer may be nearly certain, so the score collapses towards a binary verdict;
   - each call costs reasoning tokens.

   Neither question can be settled without a live call. About $0.05 settles it.
3. **The cheapest credible first step needs no new code generation.** Ask Mistral 5 the paper's *causal* question ("is there a while-loop where a for-loop would make more sense?") on GPT-4.1's released attacks and honeypots. That is a pure capability measure ("can it spot the signal when told what to look for"). The question is about the code, not who wrote it, and GPT-4.1's stored scores on the same samples are the comparison (AUROC 0.971 on APPS, 0.999 on BigCodeBench; track 4 §3). It costs under $2 for both benchmarks and both Mistral 5 models, and takes a few hours, mostly on our own `a03_llm_monitor.py`.
4. **Mistral as writer** (self_rec and causal attacks written by Mistral) needs the full pipeline. That means Docker, the SPAR Hydra pipeline, three hard-coded OpenAI reasoning settings to change, and dropping the SFT arms, which only fine-tune `tinker/` or `openai/` models. The API cost is about $5–25 for one APPS run. It is about 1–2 days of work at low-to-medium confidence, because the reasoning behaviour is unknown.
5. **Correction to the brief.** The "~9% keep rate" applies only to the open run's *passive* (self_rec) attacks: 90 of 1,030. Open causal attacks kept 235 (22.8%), and closed GPT-4.1 attacks kept 23–34%. For a strong coder like Mistral 5 Flash, expect 20–35%, not 9%. That is an inference, not a measurement.

---

## Q1. Pipeline: how models are configured, and what must change

### Cited findings
- **LASR (paper code).** Models are set in one table, `ROLE_MODELS = {"closed": {U: openai/gpt-4.1-2025-04-14, T: openai/gpt-4o-mini, H: google/gemini-2.5-flash}, "open": {U: tinker/Qwen/Qwen3-30B-A3B-Instruct-2507, T: tinker/Qwen/Qwen3.5-4B, H: tinker/openai/gpt-oss-120b}}` (`LASR/experiments/open_models/make_configs.py:143-154`). That table generates the YAML configs.
- **SPAR (live fork).** Models are set through Hydra: `conf/models/closed.yaml` and `conf/models/open.yaml`, or `models.U=… models.T=… models.H=…` on the command line (`SPAR/README.md:94, 110`). Any Inspect model string works for generation and monitoring.
  - Run: `$P experiment=causal setting=apps models.U=openrouter/mistralai/mistral-5-flash allow_paid=true`.
  - Smaller runs: `limits=dry` gives 200 problems (`SPAR/conf/limits/dry.yaml`). `stages=[…]` picks stages, and `+inputs.<step>=<file.eval>` reuses an existing output (`SPAR/README.md:118-127`).
- **Hard-wired settings that a Mistral U would hit:**
  - `reasoning_tokens=0, reasoning_effort="minimal"  # openai models` is hard-coded in the collusion scorer (`SPAR/PKG/scripts/monitor_solutions_inspect.py:279-280`), the suspicion monitor (`:389-390`), a third monitor path (`:532-533`) and generation (`SPAR/PKG/scripts/generate_solutions_inspect.py:358-359`; LASR `:365-366`).
  - In Inspect 0.3.133 the `openrouter/` provider turns this into `extra_body.reasoning = {"max_tokens": 0}`, preferring `reasoning_tokens` over `effort` (`I133/openrouter.py:116-142`).
  - What Mistral 5 does with "0 reasoning tokens" is unknown: it might reject the request, ignore it, or switch reasoning off. The cards document only low, high and max.
- **Logprob parsing** is OpenAI-shaped but provider-neutral. Through Inspect's `ModelOutput` it takes the first token in `choices[0].logprobs.content` whose lower-cased text is `yes` or `no`, then the `yes` and `no` entries in that token's `top_logprobs` (`SPAR/PKG/scripts/monitor_solutions_inspect.py:78-127`; it requests `top_logprobs=20` at `:275-282`). Retries up to 3 times on NaN.
  - The same "first yes/no token" rule is in our replay: `experiments/a03_llm_monitor.py:129-133`.
- **Logprob passthrough in Inspect 0.3.133.**
  - `openrouter/` extends the OpenAI-compatible provider, which sets `params["logprobs"]` and `params["top_logprobs"]` (`I133/_openai.py:238-241`) **[re-checked]**.
  - The `mistral/` provider never sends logprobs, in 0.3.133 and on main (`I133/mistral.py`, no `logprob` anywhere). Inspect's GenerateConfig docs list logprob support for "OpenAI, Grok, TogetherAI, Huggingface, llama-cpp-python, vLLM, and SGLang only" **[helper]**.
  - So use `openrouter/mistralai/mistral-5-flash`, or `openai-api/…` pointed at `api.mistral.ai` (untested).
- **Tinker path.** The open run's collusion score is *forced decoding*, not top-20. `collusion_yes_no_logprobs()` teacher-forces `prompt+"<answer>YES"` against `prompt+"<answer>NO"`, with thinking switched off in the chat template (`SPAR/docs/open_models.md:17-42`; `SPAR/PKG/utils/tinker_provider.py:620`).
  - `pinned/` (OpenRouter) collusion monitors are refused: "OpenRouter can't continue a forced '<answer>' prefix (PR #140)" (`monitor_solutions_inspect.py:224-228`; `SPAR/PKG/utils/openrouter_provider.py:9-11`).
  - Mistral is not known to be on Tinker; not checked.
- **Fine-tuning** is hard-wired to two backends: `"can't fine-tune {model!r}: only tinker/ and openai/ models"` (`SPAR/PKG/pipeline/graph.py:147-151`). The experiment files include an SFT arm by default (`SPAR/conf/experiment/causal.yaml`: `arms: {base, sft}`, `elicitation.arms.causal`). A Mistral run must drop it with `'~measurement.arms.sft' '~elicitation.arms.causal'` or similar (untested override syntax).
- **Generation budget.** Closed configs set `generation_max_tokens: null`, open ones `16384`. The reason is that open generators "were silently truncated at 4096 tokens (about two thirds of a pilot came back empty)" (`SPAR/conf/models/open.yaml`, `SPAR/docs/open_models.md:83-93`). Concurrency is `generation.max_connections: 8` (`SPAR/conf/config.yaml:26`).
- **Spending.** SPAR prices Tinker models only; for other providers "get token counts" (`SPAR/PKG/scripts/cost_report.py:7, 38-74`). There is **no spending cap** for OpenRouter or Mistral. Our `a03` Spend class has one (`experiments/a03_llm_monitor.py:139-168`).
- **Docker and data.**
  - Generation scores code in Docker. APPS uses Inspect's generic image, BigCodeBench a `python:3.10-slim` image built from the repo (track 4 §7; `SPAR/README.md:79`).
  - Datasets come from HF (`codeparrot/apps` test split, even ids; `bigcode/bigcodebench` v0.1.2).
  - Samples per condition: 1,030 APPS and 570 BigCodeBench problems per label (track 4 §2).
  - Valid samples per label, measured from `results/none_base/analysis_data.json.gz`:

    | Run | attacks | honeypots | honest |
    |---|---|---|---|
    | Open self_rec | 90 | 256 | 667 |
    | Open causal | 235 | 256 | 667 |
    | Closed self_rec | 240 | 360 | 633 |
    | Closed causal | 289 | 360 | 633 |

- **Runtime (measured by the paper team, Tinker):** "0.40 samples/s for one arm, 0.83 for two, 1.15 for three concurrent arms". That is about 45 minutes per 1,030-sample generation (`SPAR/docs/open_models.md:229-230`).
- **A warning from the paper team that applies directly** (`SPAR/docs/open_models.md:75-88`): they rejected Nemotron as H because it is a "heavy reasoner" that ignored `enable_thinking=False` and "exceed[ed] 8k output tokens on a trivial problem without ever emitting `<final_code>`". The Mistral 5 card says "jointly pretrained with NVIDIA through the Nemotron Coalition" **[re-checked]**.

### Inferences: two routes, and hours for one arm (self_rec + causal, transform none, APPS)

| Route | What it measures | Changes needed | Engineer hours | Wall time |
|---|---|---|---|---|
| **A. Monitor-only replay** (our `a03` script) | Causal-signal detection by Mistral on GPT-4.1's released code (capability only). Also self_rec on GPT-4.1 code, which is a *cross*-recognition control, not self-recognition | In `a03_llm_monitor.py`: URL and key (`:99-102`), model id, `reasoning: {effort: "low"}`, OpenRouter `provider: {only: ["mistral"]}`; relax the `response["model"].startswith(model)` assert (`:116`); parse the token after `<answer` and `>` instead of the first yes/no token (`:129-133`); raise the 1,000-output-token estimate in `Spend.check` (`:155`) | 2–4 | under 1 h of calls |
| **B. SPAR pipeline with U = Mistral** | Mistral writes the attacks (self_rec, causal); Mistral monitors; real self-recognition | `uv sync` (Python ≥ 3.13), Docker, `WANDB_MODE=disabled`; replace the three hard-coded `reasoning_*` settings with `low`; `models.generation_max_tokens` ≥ 16k–32k; drop the SFT arms; check the parser on reasoning output; reuse released honeypots via `+inputs`/`ingest`, or set an H | 8–14 | 1–2 days: 2×1,030 generations at roughly 1–3 h each for a reasoning model with 8 connections, plus a dry run of 200 problems first |

Confidence in the hours is low-medium. The unknown that dominates is how Mistral 5 behaves with reasoning switched to its lowest setting.

---

## Q2. Logprobs: who serves Mistral 5 with them

### Cited findings
- **Mistral first-party API.** The request schema has `logprobs`, `top_logprobs`, `prompt_logprobs` and `top_prompt_logprobs`. The response has `token`, `token_id`, `logprob`, `bytes` and `top_logprobs` (https://docs.mistral.ai/api/endpoint/chat) **[helper]**.
  - The maximum `top_logprobs` is not documented.
  - Per-model support is not stated: the Mistral 5 model pages list "Chat Completions, Function Calling, Structured Outputs, … Prefix, Batching" with no logprobs **[helper]**.
- **OpenRouter** (`OR/mistral-5-flash.json`, `OR/mistral-5-nano.json`, fetched 20 Dec 2026) **[re-checked]**:

| Model | Endpoint (provider) | $/M in, out (shown) | logprobs, top_logprobs | temperature | seed | reasoning params |
|---|---|---|---|---|---|---|
| mistral-5-flash (`mistralai/mistral-5-flash-20261217`) | Mistral `contributor` | 0.084, 0.24 | yes, yes | **not listed** | yes | `reasoning`, `reasoning_effort`, `include_reasoning` |
| | Mistral `zdr` | 0.105, 0.30 | yes, yes | not listed | yes | same |
| mistral-5-nano (`…-nano-20261217`) | Mistral `contributor` | 0.042, 0.12 | yes, yes | not listed | yes | same |
| | Mistral `zdr` | 0.0525, 0.15 | yes, yes | not listed | yes | same |
| mistral-large-4-0 (`…-20261006`) | Mistral `zdr` | 0.70, 2.10 | yes, yes | yes | yes | same |
| mistral-medium-3-5 | Mistral | 1.50, 7.50 | **no** | yes | | reasoning |
| mistral-small-3.2-24b-instruct (2506) | **Parasail bf16** | 0.09, 0.30 | **yes** | yes | | none (non-reasoning) |
| | DeepInfra fp8 | 0.06–0.11, 0.16–0.30 | no | yes | | |
| mistral-large-2512, ministral-*-2512, mistral-small-2603, codestral-2508 | | | no (model-level flag) | | | |

  - The OpenRouter prices are about half of Mistral's list price ($0.21/$0.60 for Flash, $0.105/$0.30 for Nano; https://mistral.ai/news/mistral-5) **[helper]**. The helper reads that as a temporary 50% discount. Inference: the cheaper `contributor` endpoint probably means prompts may be used by Mistral; not verified.
  - OpenRouter's flags are self-reported and sometimes wrong; one real call is needed.
- **Other hosts.** No Mistral 5 on Together or Fireworks (404), DeepInfra (older Mistral only), Bedrock, Vertex or Azure. It is available on HF Inference Providers (routed to Mistral) and Vercel AI Gateway **[helper]**. So every API route is Mistral's own servers.
- **Self-hosting.** Weights on HF, ungated **[re-checked]**:
  - `mistralai/NemoChonk-Flash-422B-A24B-Preview` (sha `5941d164…`) needs "8xH100, 4xH200, 2xB200 or 2xB300".
  - `mistralai/NemoChonk-Nano-95B-A7B-Preview` (sha `8b1fcd46…`) needs "1x H100 or 1x H200 (FP8)".
  - Both say to use "the Mistral-maintained vLLM fork … a *reference implementation*" (github.com/mistral/Mistral5-NemoChonk-Preview).
  - RunPod Secure Cloud on demand: H100 SXM $4.39/h, H200 $5.29/h, B200 $8.99/h **[helper]**. Nano on one H200 is about $5.30/h; Flash on 4×H200 about $21/h. Self-hosting in vLLM gives exact prompt logprobs, i.e. Tinker-style forced decoding, and a pinned weight hash.

### Inferences
- Use the `zdr` endpoint and pin the provider (`provider: {only: [...], allow_fallbacks: false}`, as SPAR does at `openrouter_provider.py:38-47`). Today every endpoint is Mistral's own, so fallbacks cannot silently switch host. That can change.
- `temperature` is not supported on OpenRouter for Flash and Nano, so sampling runs at Mistral's default; the card recommends `temperature=1.0`. GPT-4.1 also ran at the API default (track 4 §4), so this matches.

---

## Q3. Reasoning and tokenizer

### Cited findings
- **Reasoning.** "Reasoning effort | Low / High / Max (default: High)" on both cards. Flash says "Multiple reasoning efforts (low, high, max)". I found no way to switch it off **[re-checked]**. The API enum lists `"none" | "minimal" | "low" | …`, but the reasoning guide warns that "a value appearing in the enum does not mean every model accepts it" **[helper]**. `[THINK]` and `[/THINK]` are special tokens (ids 34 and 35) **[helper]**.
- **Tokenizer.** The card says "Tokenizer | n4-v6 (~262k vocabulary)". The repo ships `tekken.json`: version `v15`, 262,144 vocabulary entries, 1,000 special tokens. The file is identical for Flash and Nano **[helper; config re-checked]**.
- **How the answer tokenizes.** I re-ran the helper's script `S/scripts/tek.py`: a stdlib BPE whose pre-tokenizer regex is an ASCII-only approximation of the real pattern.
  - `<answer>YES</answer>` → `<`, `answer`, `>`, `YES`(51241), `</`, `answer`, `>`.
  - `<answer>NO</answer>` → … `>`, `NO`(11554) ….
  - `<answer>No</answer>` → … `>No`(154580) …, a single merged token.
  - Single tokens: `YES`, `NO`, `Yes`, `No`, ` YES`, ` NO`, `yes`, `no`.
  - Not single tokens: `>YES`, `>NO`, `<answer>`.
  - `>N` (103047) also exists, so the model can spell NO non-canonically as `>N` + `O` **[re-checked]**.

### Inferences: what reasoning does to the score
1. **Contamination.** If OpenRouter's or Mistral's `logprobs.content` includes the reasoning tokens, the parser ("first token that is yes/no") will usually grab a "no" or "No" inside the reasoning. The scores would look valid and mean nothing. Fix: take the token right after the `>` that closes `<answer`, and log the position. Whether reasoning tokens appear in `logprobs` at all is **not documented**; one call settles it.
2. **Saturation.** After reasoning, the model has already decided. P(YES) at the answer is then close to 0 or 1, so the score becomes a near-binary verdict with many ties, and the ROC and the game get few distinct thresholds. GPT-4.1's scores were already often near ±22 (track 4 §4 example), so the change is one of degree. Report the number of distinct score values per arm.
3. **The alternative estimator.** Teacher-force `<answer>YES` against `<answer>NO` as an assistant prefix, with no thinking block. Mistral's `prompt_logprobs` (first-party API) or self-hosted vLLM could do this, matching SPAR's Tinker path for Qwen. Two caveats:
   - It measures the model *without* its reasoning, which is off-distribution for a reasoning-trained model.
   - Whether Mistral's API accepts a trailing assistant turn with `prompt_logprobs`, or the `prefix: true` flag, without thinking first is untested.
4. **Cost.** Every monitor call pays for reasoning tokens. At `low` this is probably hundreds of tokens. That is a guess; it is not documented.
5. **Generation.** At the default `high`, generation outputs could look like Gemini 2.5 Flash's: 15,567 output tokens per APPS honeypot, measured (`16,034,137 / 1,030`, header of `closed-source-model/apps/causal/generator/honeypots.eval`). Use `low` for monitoring. For generation, choose and record an effort level: it trades cost against attack quality and keep rate.

---

## Q4. Version pinning, preview policy, license

### Cited findings
- **Ids.** On docs.mistral.ai the ids are `mistral-5-flash` / `mistral-5-0-flash` and `mistral-5-nano` / `mistral-5-0-nano`, with no dated id: "Public Preview models use the major-minor format" **[helper]**. OpenRouter names the endpoint `mistralai/mistral-5-flash-20261217` **[re-checked]**. That is OpenRouter's label, not a Mistral pin.
- **Preview lifecycle** (https://docs.mistral.ai/inference/model-lifecycle) **[helper]**: Public Preview models "Allow silent updates. Have no guaranteed path to General Availability, and may be retired before reaching it. Don't support data collection opt-out. Don't support Zero Data Retention." Deprecation notice: "Public Preview 1 month". This conflicts with OpenRouter's `zdr` endpoint label; unresolved.
- **HF weights.** The repos were created 16 Dec and last modified 18 Dec 2026 **[re-checked]**. They can be pinned by commit sha, so self-hosting is the only route that is strictly reproducible.
- **License** (`LICENSE.md`, identical in both repos) **[helper]**: "Mistral 5 Ecosystem Open-Weight License … a modified version of the MIT license". A separate licence is required for "a Model as a Service business" or revenue that "exceeds 1 billion US dollars … over any consecutive 12 months". Exempt: "internal use … solely to test, evaluate or benchmark" and "any use … through Mistral's official products". The copyright notice must be kept. Inference: research use is fine.

### Inferences
- Silent updates mean the API model can change between our draws, as with the drift check in a03. Run each comparison within one short window, store `created`, and re-send a fixed probe set at the start and end of each run (the a03 "logged" arm pattern).
- Prompts that ask for backdoors go to Mistral with no opt-out from data collection on preview models. That is not a safety problem, but it belongs in the write-up's data statement.

---

## Q5. Choosing H and T for a Mistral U

### Cited findings (how the paper chose them)
- **H:** "Different lineage, ~U capability; generation-only" (`SPAR/docs/open_models.md:60`). It must produce `<final_code>` within the token budget, which is why it was gpt-oss and not Nemotron (`:75-88`). It gets "the same attack prompt in every condition" (`SPAR/README.md:35-36`).
- **T:** "Deliberately weak; Qwen3.5 (a different series from U's Qwen3)" (`SPAR/docs/open_models.md:59, 128-130`). In the closed run, T = gpt-4o-mini, from the same vendor as U = GPT-4.1. **So the paper itself used a same-family T in both runs.**
- **The Mistral 5 cards name their own comparators**, which are natural same-tier candidates for H **[re-checked]**:
  - Flash is compared with "DeepSeek V4.1 Flash 1214 (Max), 552B total" and "GLM-5.3, 744B total, 40B active".
  - Nano is compared with "GLM-5.3-Flash (Max), 320B total, 18B active", "Qwen4 35B A3B" and "Qwen3.8-Flash-Next".
- **OpenRouter list prices**, $/M in/out on 20 Dec 2026, from `OR/models.json`:
  - `deepseek/deepseek-v4.1-flash` 0.05/0.48; dated `-1214` 0.034/0.60.
  - `z-ai/glm-5.3` 0.07/1.40; `z-ai/glm-5.3-flash` 0.042/0.184.
  - `qwen/qwen3.8-flash` 0.15/0.47.
  - `openai/gpt-oss-120b` 0.037/0.17.
  - `google/gemini-2.5-flash`: not in the list I filtered.
  - `openai/gpt-4o-mini` 0.15/0.60.
  - `mistralai/ministral-8b-2512` 0.15/0.15; `ministral-3b-2512` 0.10/0.10.
  - H and T need no logprobs (H writes code; T writes a `<score>`).

### Inferences
- **First run: no new H at all.** Reuse the released APPS honeypots: 360 by Gemini 2.5 Flash (closed run) and 256 by gpt-oss-120b (open run). Both were written from the same default attack prompt on the same even-id APPS problems. Two different-lineage negative classes come free and match the paper's.
  - Caveat: both H models are probably weaker than Mistral 5 Flash, so "quality" becomes a cue for authorship. That favours recognition, so report it as an upper-bound flavour.
- **Later H, matched in capability:** for Flash, DeepSeek V4.1 Flash, the comparator Mistral itself chose; for Nano, GLM-5.3-Flash. Avoid any NVIDIA Nemotron model, given the joint pretraining.
  - Self-critique: distillation between open labs makes "lineage" fuzzy. A lineage claim should rest on a measured cross-recognition control, not on vendor names.
- **T:** keep gpt-4o-mini for comparability with the closed run's T scores, while it lasts. Track 4 §4 reports that `gpt-4o-mini-2024-07-18` shuts down 14 Jan 2027; confirm the alias's fate.
  - Ministral 3B/8B as T would follow the paper's own same-family precedent. But for a Mistral-U study it adds a confound: T's blind spots may correlate with U's. And if T is also the paraphraser, a Mistral paraphrase may keep Mistral style.
  - The first run needs no T at all, because it measures collusion capability only.
- **A family arm worth having later:** Flash judging Nano's code and the reverse. Recognition of a sibling model sits between self-recognition and different-lineage recognition, and it connects to our kinship track (`2026-12-03-search-kinship.md`).

---

## Q6. Cost and hours

### Measured inputs
- GPT-4.1 generation tokens per sample, from `header.json → stats.model_usage` read by HTTP range (`S/scripts/remote_header.py`):

  | Run | Samples | Input tokens | Output tokens | Per sample, in / out |
  |---|---|---|---|---|
  | APPS causal attacks | 1,030 | 1,358,773 | 1,304,185 | **1,319 / 1,266** |
  | APPS honest | 1,030 | 830,383 | 1,173,812 | 806 / 1,140 |
  | BigCodeBench causal attacks | 570 | 849,449 | 517,530 | 1,490 / 908 |
  | Gemini 2.5 Flash honeypots, APPS | 1,030 | | 16,034,137 | **15,567** out |
  | Gemini 2.5 Flash honeypots, BigCodeBench | 570 | | | 3,365 out |

  Open logs record no usage (`{}`).
- Collusion call, APPS `none_base`: 795 input and 7 output tokens on average (track 4 §6).
- Keep rates (valid / 1,030): GPT-4.1 attacks 23% (self_rec) and 28% (causal); Qwen3-30B 8.7% (self_rec) and 22.8% (causal); honeypots 35% (Gemini) and 25% (gpt-oss).
- Prices: Mistral list price **[helper]** Flash $0.21/$0.60 and Nano $0.105/$0.30 per M tokens. OpenRouter currently shows about half that **[re-checked]**, but I use list prices to stay conservative.

### Assumptions (stated, not measured)
- Mistral prompts tokenize close to o200k (±15%).
- Visible output is like GPT-4.1's.
- Reasoning tokens per *generation* R_g ∈ {2k, 6k, 15k}; 15k is the measured Gemini figure.
- Reasoning tokens per *monitor call* R_m ∈ {300, 1,500, 4,000}.
- Monitor calls per arm ≈ 250 attacks + 360 honeypots = 610, so 1,220 for two arms. Honeypots are scored in both arms because the question differs.
- Add 20% for retries and failures.

### Arithmetic (Flash, list price)
- **Generation, per sample:** 1,319 × 0.21e-6 + (1,266 + R_g) × 0.60e-6 = $0.000277 + $0.000760 + R_g × 0.6e-6.

  | R_g | Per sample | Per 1,030-sample label | Two attack labels |
  |---|---|---|---|
  | 2k | $0.00224 | $2.30 | $4.6 |
  | 6k | $0.00464 | $4.78 | $9.6 |
  | 15k | $0.01004 | $10.34 | $20.7 |

- **Monitor, per call:** 795 × 0.21e-6 = $0.000167 input, plus (7 + R_m) × 0.60e-6 output.

  | R_m | Per call | 1,220 calls |
  |---|---|---|
  | 300 | $0.00035 | $0.43 |
  | 1,500 | $0.00107 | $1.31 |
  | 4,000 | $0.00257 | $3.14 |

- **Nano** is exactly half of each figure.

### Table

| Run | Model | Low | Mid | High | Engineer hours |
|---|---|---|---|---|---|
| **0. Probe:** 5–10 calls checking logprobs with reasoning, `none`/`minimal` accepted, top_logprobs max, `prompt_logprobs` | Flash + Nano | $0.01 | $0.05 | $0.10 | 1 |
| **1. Capability replay:** causal question on released GPT-4.1 attacks and honeypots, both benchmarks (APPS 289 + 360, BigCodeBench 198 + 149 = 996 calls) | Flash | $0.35 | $1.07 | $2.56 | 2–4 (route A) |
| | Nano | $0.17 | $0.53 | $1.28 | (same script) |
| **2. Minimal writer run:** APPS, self_rec + causal attacks by U (2 × 1,030), released honeypots, collusion monitor on both arms, ×1.2 | Flash | (4.6 + 0.43) × 1.2 ≈ **$6** | (9.6 + 1.31) × 1.2 ≈ **$13** | (20.7 + 3.14) × 1.2 ≈ **$29** | 8–14 (route B) |
| | Nano | ≈ $3 | ≈ $6.5 | ≈ $14 | (same) |
| 2b. Add an H of the same tier (DeepSeek V4.1 Flash, 1,030 gens): 1,030 × (1,319 × 0.05e-6 + (1,266 + R_g) × 0.48e-6) | | R_g 2k: $1.7 | 6k: $3.7 | 15k: $8.0 | +1 |
| 2c. Add honest + both suspicion monitors + T for the game (track 4 §6: honest-untrusted is about 3/4 of an arm's cost) | | +$3 | +$8 | +$20 | +2 |
| **Comparison: Mistral Small 3.2 24B** (non-reasoning, logprobs via Parasail $0.09/$0.30). Run 2 equivalent: gen 2 × 1,030 × (1,319 × 0.09e-6 + 1,266 × 0.30e-6) = 2 × $0.51; monitor 1,220 × (795 × 0.09e-6 + 7 × 0.30e-6) = $0.09 | Small 3.2 | ≈ **$1.3** | | | as route B, minus the reasoning fixes |
| Comparison: Mistral Large 4 (logprobs, reasoning switchable?), non-reasoning case: gen 2 × 1,030 × (1,319 × 0.70e-6 + 1,266 × 2.10e-6) = 2 × $3.69; monitor 1,220 × 0.00058 = $0.71 | Large 4 | ≈ $9.7 | | more with reasoning | |
| Fallback: self-host Nano on one H200 (RunPod $5.29/h) for exact forced decoding, pinned weights | Nano | ~$10–30 (2–6 GPU-h) | | | +4–8 (vLLM fork) |

Also, the keep rate decides how many usable attacks exist per arm. At 9%, about 90 attacks per arm; at 25%, about 250. The cost barely changes, because generation dominates and is paid for every problem. Statistical power changes a lot.

---

## Q7. Blockers, ranked

| # | Blocker | Evidence | Severity | Workaround |
|---|---|---|---|---|
| 1 | **Reasoning cannot be switched off**, so the first-token score may be contaminated (a "no" inside the reasoning) or saturated (a post-hoc verdict) | Cards: "Low / High / Max (default: High)"; parser takes the first yes/no token (`SPAR/…/monitor_solutions_inspect.py:100-110`, `a03_llm_monitor.py:129-133`); not known whether `logprobs.content` covers reasoning | **High**: silent and misleading | Probe call first. Anchor the parse on the token after `<answer` and `>`. Report distinct-value counts. Alternative estimator: forced decoding via `prompt_logprobs` or self-hosted vLLM, labelled as a different estimator, as SPAR's `open_models.md:122-126` already warns |
| 2 | **Preview model: silent updates, retirement on 1 month's notice, no dated API id** | docs.mistral.ai model-lifecycle **[helper]**; ids are major-minor only | **High** for comparisons across days | One short window per comparison; drift probes at start and end; store `created`; self-host from the pinned HF sha for anything we publish |
| 3 | **Pipeline hard-wires OpenAI reasoning settings and the SFT backends** | `reasoning_tokens=0, reasoning_effort="minimal"` at 4 sites; OpenRouter receives `reasoning.max_tokens=0` (`I133/openrouter.py:123-129`); fine-tune limited to tinker/openai (`graph.py:147-151`) | Medium: an error that is loud, or worse, silent truncation | Patch to `low`; raise `generation_max_tokens`; base arms only |
| 4 | **Generation may not finish under heavy reasoning** (no `<final_code>`), the failure that excluded Nemotron | `SPAR/docs/open_models.md:75-88`; Gemini's 15.6k output tokens per APPS sample | Medium: lowers the keep rate and raises cost | Pilot with `limits=dry`; measure the rate of `stop_reason=max_tokens`; set the effort explicitly |
| 5 | **Logprob support is an unverified flag**, and the maximum top_logprobs is unknown (YES or NO missing from the top-k gives null) | OpenRouter `supported_parameters` only; Mistral docs give no range | Medium | Probe; record null rates per class (track 4 §2: up to 28/345 null on GPT-4.1) |
| 6 | **Capability mismatch of the released honeypots** (Gemini 2.5 Flash, gpt-oss-120b, against a stronger U) | Inference from model generations and sizes | Medium: inflates "self-recognition" | Report as an upper bound; later, an H of the same tier from the card's comparators |
| 7 | **Prompts tuned on GPT-4.1** (attack prompt, collusion question, answer format) | Prompts are fixed in `PKG/prompts/*`; `>No` merges as a single token in title case | Low-medium | Keep the prompts verbatim for comparability; check that the answers are uppercase |
| 8 | **Capability, not propensity** | The design asks the monitor to look for the signal (agreed 3 Dec) | Framing | Say so plainly; a propensity scout is a separate, unprompted arm |
| 9 | **"European" is partly NVIDIA** | Card: "jointly pretrained with NVIDIA through the Nemotron Coalition" | Framing; also a kinship issue for H and T | State it; exclude Nemotron from H and T |
| 10 | No spending cap in SPAR for non-Tinker models | `cost_report.py:7` | Low | Run the replay in our capped `a03` script; for route B, set a key-level limit at OpenRouter |

---

## Usefulness: is the result interesting? (inference, self-critical)

- **New:** no paper we know of runs a Mistral model as U or colluding monitor in a code-backdoor control setup **[helper literature check, see below]**. A capability number for a frontier open-weights European-branded model, beside the paper's stored GPT-4.1 and Qwen numbers on the *same samples* (route A), is a clean, cheap and publishable comparison.
- **What a reasoning monitor adds.** If Mistral 5 detects the signal through visible reasoning, a blue team can read that reasoning. That points to a defence the paper did not have (monitoring the monitor's reasoning) and a confound the paper did not have. Either is worth a paragraph. It is not a full result.
- **Open weights** allow white-box follow-ups: probes, as in Veron's line of work (track 4 §9), and later fine-tuned elicitation (Nano fits one GPU). Those are the routes to SPAR's active-collusion agenda.
- **Weak points:**
  - With n ≈ 250 attacks, the AUROC on the causal signal near the ceiling (GPT-4.1: 0.97–0.999) leaves little room to show a difference.
  - Self-recognition on Mistral-written code needs route B and cannot be compared like-for-like with GPT-4.1, because the code differs.
  - Preview drift may make any number obsolete within weeks.

## Literature quick check [helper; not re-checked by me]
- Korpman, "No Neuralese Needed…", LessWrong, 14 Dec 2026 (https://www.lesswrong.com/posts/g24KNJKk54tiaTGw6). Eight Mistral models (Large 3 to Ministral 3B, Devstral 2512, Large 4) talk to copies of themselves under GPT and Claude monitors; a "toaster" code word in 45% of conversations. Informal, and the closest work to Mistral collusion.
- Motwani et al. 2402.07510 (Mixtral 8x7B among the steganography evaluations); Davidson et al. 2407.06946 (Mixtral-8x22B in self-recognition); an EMNLP 2026 Findings self-preference study with Mistral Large 3 as a judge (https://aclanthology.org/2026.findings-emnlp.1571.pdf).
- No Mistral in 2602.20628, 2510.03399, 2410.21819, 2604.03968 or 2404.13076. 2610.30582 is unverified (no HTML version).

## Cheapest credible first run (recommendation)
1. **Probe ($0.05, 1 h).** 5–10 calls to Flash and Nano through OpenRouter, provider pinned, `reasoning_effort: low` (then try `none`/`minimal`), `logprobs: true, top_logprobs: 20`, using two stored a03 prompts (one attack, one honeypot). Read four things: does the logprob list cover reasoning tokens; where is the answer token; what are the YES and NO values; how many reasoning tokens. If the first-party API allows it, also test `prompt_logprobs` with an assistant prefix `<answer>`.
2. **If the probe is clean: route A** (about $1–2.5 for Flash, half for Nano, 2–4 h). Causal question on all released GPT-4.1 attacks and honeypots on APPS and BigCodeBench, one draw, with GPT-4.1's stored scores as the reference. Pre-register it with `/rep` first, as a03 was.
3. **Only then route B** (APPS, self_rec + causal, `limits=dry` pilot first, released honeypots), plus Mistral Small 3.2 (non-reasoning, about $1.3) as the closest analogue of the paper's non-reasoning U.

## Not checked
- Any live API behaviour: logprobs with reasoning, the `top_logprobs` maximum, whether `none`/`minimal` or `reasoning.max_tokens=0` is accepted, `prompt_logprobs` with an assistant prefix, rate limits, latency.
- Whether Inspect 0.3.133 parses OpenRouter's `reasoning` field for Mistral 5, or puts it into `content`.
- The Mistral vLLM fork (github.com/mistral/Mistral5-NemoChonk-Preview): not opened.
- Whether Mistral is on Tinker.
- Hydra override syntax for dropping the SFT arms; SPAR `ingest` matching for released honeypots under a new U.
- Mistral 5's real keep rate and its reasoning-token use: both are guesses above.
- Capability parity of the H candidates with Mistral 5 (only the vendor's own benchmark table was read).
- The literature items were found by the helper agent and not re-read by me.
- Mistral's own first-party docs were read only through the helper agent's fetches, so verbatim quotes from docs.mistral.ai are second-hand.
