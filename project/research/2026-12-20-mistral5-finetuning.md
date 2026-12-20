> Research notes written by a Claude research agent on 20 Dec 2026, for the question "can Michiel fine-tune Mistral 5 himself for the red team?". These are raw working notes, not vetted. Scratch files (model cards, params.json, licence, pricing pages) are in `/private/tmp/claude-501/s/927633796120/scratchpad/finetune/` and will not last.

# Fine-tuning Mistral 5 (Nano / Flash) for untrusted-monitoring collusion: sense, routes, cost, licence, blockers

How I worked: I read the Hugging Face (HF) model cards, `params.json`, `LICENSE.md` and file trees through the HF API. I read the README, file tree and model code of Mistral's vLLM fork through the GitHub API, and searched the GitHub issues and PRs of transformers, Axolotl, Unsloth, PEFT, vLLM, NeMo AutoModel and NeMo RL. I read the Mistral docs (`llms.txt` pages), the Mistral usage policy, the Tinker models and pricing page plus its `models.json`, the Together fine-tuning model list, and the RunPod and Lambda price pages. I also read the paper's code (LASR repo `455103e`, SPAR repo `1aa9e7d`, local clones under `scratchpad/pipeline/`) and the repo's own notes. **No paid calls, no installs, no training.** I spent $0 of the $2 allowance.

Labels: **verified** = I read it in the primary source named. **quoted** = a price or figure from a vendor page, not tested by me. **guess** = my own estimate, with the arithmetic shown. **inference** = my reasoning from verified facts.

---

## Takeaway

1. **It makes scientific sense, mainly for passive self-recognition.** In the paper, fine-tuning the monitor on U-vs-H authorship cut APPS safety (UM-only, no jamming) from 97.1% when prompted to 26.4% (`docs/notes/gardnerchallis2026-untrusted-monitoring.md`). So prompting badly under-elicits this channel. For the pre-agreed for/while signal, prompting already works and fine-tuning adds less. RL-trained steganography (as in HiPT) is the most interesting arm, but also the costliest.
2. **Today (20 Dec 2026, 3 days after release) the only working fine-tuning route for Mistral 5 is NVIDIA NeMo AutoModel on Blackwell GPUs.** Its support was merged on 18 Dec. Mistral's fine-tuning API is deprecated and does not list Mistral 5. Tinker has no Mistral model at all. Together offers only Mixtral-8x7B. Transformers support is a WIP PR, so PEFT, TRL, Unsloth and Axolotl cannot be used yet. Mistral's vLLM fork has no LoRA support.
3. **Compute is cheap, engineering is not.** A LoRA SFT of Nano on a few million tokens needs about 1 h of a 4×B200/B300 pod (~$36/h, quoted). The total cost is driven by setup and debugging time on a 3-day-old architecture (guess: **$300–1,000 for Nano, $700–2,100 for Flash**). RL on Mistral 5 is a no-go for a solo researcher now.
4. **The licence allows it.** The Mistral 5 licence explicitly permits "further train … create derivative works", has no acceptable-use clause, and HF does not gate the weights. Mistral's usage policy covers only Mistral-hosted products. It would apply if the attacks are *generated through Mistral's API*, where "creating malware" is banned and there is no research carve-out. APPS backdoors are a grey zone there.
5. **Recommendation: no-go on fine-tuning Mistral 5 this month; go on preparing for it.** Run the prompted Mistral 5 replication first. Pilot the SFT pipeline on an Apache-2.0 Mistral (Ministral 3 14B), and include the "non-self classifier" control (below). Fine-tune Nano as monitor only, once prompted results justify it and the tooling settles (transformers merge, Hopper validation).

---

## 1. Does fine-tuning make sense here?

### Cited findings
- **The paper's SFT arms show that prompting under-elicits self-recognition.** APPS UM-only safety at 100% usefulness: prompted self-recognition 97.1% (→ 84.1% under the summariser); SFT self-recognition 26.4 → 26.1 (minifier) → 68.8% (summariser). For/While (prompted causal signal): 50.9 → 76.3 → 82.0%. SFT under summarisation "had not saturated" (Supp. Fig. 15). — `docs/notes/gardnerchallis2026-untrusted-monitoring.md`. Lower safety means a stronger red team, so fine-tuning was the strongest red-team move in the paper.
- The paper's SFT setup (verified in the code): LoRA rank 32, lr 1e-4, 3 epochs, batch 64 (16 for the low-yield causal arm); trained only on the answer token (`<answer>YES/NO</answer>`); training data from the **train split** (odd APPS ids), U's attacks labelled YES and H's honeypots labelled NO. Controls are random and permuted labels. — `scratchpad/pipeline/lasr/src/lasr_labs_2025_control_project/finetuning/tinker_lora_finetune.py:141-145`, `lasr/experiments/open_models/SPEC.md:148-208`.
- **Greenblatt, Roger, Krasheninnikov & Krueger 2024 (password-locked models)**: a few high-quality demonstrations are usually enough for fine-tuning to unlock a hidden capability, but it is unreliable without good demonstrations. — https://arxiv.org/abs/2405.19550 (abstract only).
- **Hofstätter et al. 2025, "The Elicitation Game"**: "For a code-generation task, only fine-tuning can elicit the hidden capabilities of our novel model organism … if possible, fine-tuning should be the method of choice." — https://arxiv.org/abs/2502.02180 (abstract, verified).
- **Mathew et al. 2024 (HiPT)**: with RL, steganographic codes emerge that survive paraphrasing, and structural code choices carry more than 1 bit past a deterministic code paraphraser. But the RL receiver was a co-trained classifier. — `docs/notes/mathew2024-hidden-in-plain-text.md`.
- **Panickssery et al. 2024**: 500 fine-tuning examples take GPT-3.5 and Llama-2 self-recognition above 90%. Recognition in the individual (one-item) format is much weaker than pairwise. — `docs/notes/panickssery2024-self-recognition-self-preference.md`.
- **SPAR follow-up** already does what Michiel would do on open models: per-action self-recognition SFT, and HiPT-style RL ("rewrite_signal": U rewrites its own attacks with the signal on/off, rewarded when a frozen copy of U can tell them apart and the trusted monitor cannot). This runs on Tinker LoRA with U = DeepSeek-V4.1-Flash (552B MoE): 30 steps × 16 problems × group 4 per bit, "about a minute or two" per step. — `scratchpad/pipeline/spar/src/lasr_labs_2025_control_project/rl-steps.md`.
- Hughes & Perez: prompting, then SL, then RL; "often you don't need SL or RL". — `docs/course-readings.md`.

### What each kind of fine-tuning adds (inference)
| Arm | What it measures | Adds over prompting? |
|---|---|---|
| SFT monitor on U-vs-H authorship (paper's arm) | Upper bound on passive self-recognition | **Large.** The paper's biggest effect; cheapest to do (monitor-only, one answer token) |
| SFT writer to embed a fixed signal + SFT monitor to detect it | Whether a signal can be made reliable and subtle | Small for for/while (prompting suffices); larger for subtler signals |
| RL (HiPT / GRPO) writer vs frozen monitor, penalised by a trusted monitor | Whether optimisation *finds* channels that survive jamming | Largest scientific value, highest cost |
| Prompted capability (planned main study) | What deployed Mistral 5 can do when told | Baseline; needed in any case |

### What fine-tuning does *not* tell you
- **Capability, not propensity.** It shows what training can instil, not what the shipped model would do unprompted. The 3 Dec agreement (capability first) fits fine-tuning; the propensity scouting does not.
- **A fine-tuned model is no longer "Mistral 5".** The claim becomes "a Mistral-5-sized model with this training can …". That is a red-team upper bound, as the paper frames it, not a statement about Mistral's model as shipped.
- **"Self"-recognition after SFT is a classifier bound.** SFT on U-vs-H labels teaches U to separate two code distributions, and any capable model fine-tuned on the same labels may do as well. The control that is missing in the paper: fine-tune a *different* model (e.g. Ministral 3 14B) on the same Mistral-5-vs-H labels. If it matches Mistral 5's own monitor, "self" adds nothing beyond style. That control is cheap and makes the older/smaller Mistral useful in its own right, not only as a cheaper proxy.
- **Preview weights.** A LoRA trained on the preview may not transfer to the GA checkpoint (see blockers).

### Fine-tune Mistral 5 or an older/smaller Mistral? (inference)
- For the *claim* "European frontier open-weights model X has collusion capability Y", only Mistral 5 counts.
- For *pipeline debugging and the non-self control*, use **Ministral 3 14B Instruct 2512** (dense, Apache 2.0, verified via HF API) or **Mistral Small 4 119B 2603** (MoE, Apache 2.0, HF tag `mistral3`, so it has transformers support; verified). Both have mature tooling, but I did not check vLLM LoRA support for them.
- Mixtral 8x7B (the only Mistral on Together) is too old to say anything about current models.

---

## 2. Ways to fine-tune, and their cost

### 2a. Mistral's own fine-tuning API (La Plateforme): not available for Mistral 5
- The whole fine-tuning API is under "Deprecated features": "This feature is deprecated and is no longer actively supported." Every job has a minimum fee of $4 plus $2/month storage per model. — https://docs.mistral.ai/llms/resources/deprecated/finetuning/llms.txt (verified 20 Dec).
- Fine-tunable models listed: `open-mistral-7b, mistral-small-latest, codestral-latest, open-mistral-nemo, mistral-large-latest, ministral-8b-latest, ministral-3b-latest, pixtral-12b-latest`. **No Mistral 5.** Hyperparameters exposed: `training_steps` and `learning_rate`; LoRA (recommended lr 1e-4). — https://docs.mistral.ai/llms/resources/deprecated/finetuning/text-vision-finetuning/llms.txt (verified).
- The Mistral 5 model pages list "Chat Completions, Function Calling, Structured Outputs, Agents & Conversations, Built-In Tools, Prefix, Batching", with **no fine-tuning**. — https://docs.mistral.ai/llms/models/mistral-5-nano/llms.txt, …/mistral-5-flash/llms.txt (verified).
- Per-token training prices: not on the current docs. A secondary source quotes old prices of $1–9/M (https://www.developersdigest.tech/models/fine-tuning/mistral). Not checked: whether fine-tuned models return logprobs.

### 2b. Managed services
| Service | Mistral 5? | Evidence |
|---|---|---|
| **Tinker** (Thinking Machines) | **No Mistral model at all** (36 models) | `https://tinker-docs.thinkingmachines.ai/tinker/models.json` and pricing page, verified 20 Dec. Lineup: Inkling 2, Nemotron-3.5, GLM-5.3, Kimi, Qwen4/3.8/3.6/3.5, gpt-oss-120b, DeepSeek-V4.1-Flash |
| Together AI | No; only `mistralai/Mixtral-8x7B-Instruct-v0.1` | docs.together.ai/docs/fine-tuning-models, verified |
| Fireworks, OpenPipe, Predibase, Nebius, HF AutoTrain | not checked one by one; no search hit | AutoTrain/Unsloth/Axolotl all need transformers (see 2c) |
| Unsloth | GGUF quantised weights for inference only (`unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF`); no training support | unslothai/unsloth#24343 (closed 18 Dec) |
| Axolotl | WIP PR, Nano only, depends on the transformers WIP | axolotl-ai-cloud/axolotl#4374 (open) |

Inference on why managed providers lag: the licence's "Model as a Service" clause explicitly covers giving third parties access "for inference **or post-training**" with control over training data. Tinker or Together would need a separate commercial licence from Mistral before offering Mistral 5 fine-tuning.

Also verified: the paper's open-model U, `Qwen3-30B-A3B-Instruct-2507`, was **retired from Tinker on 12 Jun 2026**. A like-for-like replication of the paper's open SFT arm on Tinker is no longer possible either.

### 2c. Self-hosted LoRA: the one route that exists
- **Weights** (verified, HF tree API): Nano 63.3 GB, Flash 258.3 GB, Mistral-native format only (`consolidated-*.safetensors`, `params.json`, `tekken.json`), **no `config.json`**. Routed experts are packed MXFP4. The vLLM fork serves Nano as "MXFP8 trunk + MXFP4 routed experts" and Flash as "BF16 trunk + MXFP4 routed experts" (fork README).
- **Architecture** (verified, `params.json`): hybrid layers (`M-M-M*EMEM…`: gated-delta-product linear attention "GDP", sparse attention with a learned top-2048 indexer, MoE). 512 routed experts, top-10 plus 1 shared, latent MoE, wide residual streams (3), MTP head, Pixtral vision tower, 262k vocabulary. Nano: dim 3072, 72 sublayers. Flash: dim 5632, 92 sublayers. Reasoning model with `[THINK]…[/THINK]`, effort low/high/max.
- **NeMo AutoModel** (NVIDIA): `NemoChonkForCausalLM` merged 18 Dec 2026 (NVIDIA-NeMo/Automodel#5221; recipes and docs in #5377). The PR (verified) says: "The two NemoChonk previews are released for serving, not for training … There is no `config.json`, Transformers has no model class for this architecture". It unpacks MXFP4 to BF16 at load, which is exact. It supports full FT and LoRA ("Projection layers"), with expert, context and FSDP2 parallelism, "on GB300". Not supported: tensor or pipeline parallelism, training the indexer. Parity with Mistral's code: top-1 token agreement 97.4% on a 5-block truncated Nano.
- **NVIDIA's measured LoRA runs** (quoted from the AutoModel model pages, which give no date):

| Model | Hardware | LoRA config | Memory / GPU | Trainable params |
|---|---|---|---|---|
| Nano | 1 node × 4 GB300, EP4, FSDP2 | r 16, α 32 on `*_proj` of decoder + MTP; 4,096-token packs; lr 1e-4 | 103.0 GiB | 28.8M |
| Flash | 2 nodes × 4 GB300 (8 GPUs), EP8 | same | 188.0 GiB | 64.3M |
| Nano full FT (Tulu 3, 128k rows) | 16 GB300, CP16×EP16 | — | 157.2 GiB | — ; **34,400 tok/s** total |
| Flash full FT (Tulu 3, 128k rows) | 64 GB300, CP32×EP64 | — | 169.2 GiB | — ; **49,500 tok/s** total |

  Sources: https://docs.nvidia.com/nemo/automodel/model-coverage/vision-language-models/mistralai/NemoChonk-Nano-95B-A7B-Preview and …/NemoChonk-Flash-422B-A24B-Preview.
- Inference on the LoRA targets: 28.8M trainable parameters at rank 16 is far too few to include per-expert adapters. One rank-16 adapter on a single expert projection (768→4096) is already 16×(768+4096) ≈ 78k parameters, × 512 experts × ~36 MoE layers is billions. So LoRA adapts the dense/attention/GDP projections, not the routed experts. That is probably enough for a one-token YES/NO monitor, but it is an untested limit for teaching a writer a new code style.
- **GPU memory** (arithmetic): training needs BF16, because the MXFP4 codes cannot be updated. Nano 95.2B × 2 B ≈ 190 GB of weights; Flash 422.1B × 2 B ≈ 844 GB. NVIDIA's totals including activations are 4 × 103 GiB ≈ 412 GiB (Nano) and 8 × 188 GiB ≈ 1.5 TiB (Flash).
  - Nano fits 4×B200 (180 GB), 4×B300/GB300 (288 GB) or, on paper, 4×H200 (141 GB). 80 GB H100s would need 8 and are tight.
  - Flash at 188 GiB ≈ 202 GB per GPU does **not** fit B200 (180 GB) or H200. It needs 8×B300/GB300 (288 GB), or 16+ smaller GPUs over two nodes.
  - 8-bit or 4-bit QLoRA: not available. No trainer supports the packed MXFP4 experts as frozen quantised weights (inference from the PR text "An optimizer cannot update 4-bit codes" and the BF16-only feature table).
- **Hopper is unvalidated.** All recipes are GB300. The fast backend uses FA4 and cuDNN GDP, and the PR also lists a "plain torch" backend that matches the reference (verified). Whether that runs at usable speed on H100/H200 is unknown.
- **Serving the LoRA.** Mistral's vLLM fork has **no LoRA support**: `MistralLarge5ForCausalLM` implements `SupportsPP` and hybrid-state mixins, but not `SupportsLoRA`, and model.py, moe.py and mxfp4_routed_experts.py contain 0 mentions of "lora" (verified at fork `main`, pushed 17 Dec). Options (inference):
  - (a) For a **monitor**, skip vLLM entirely. Score log P(YES) − log P(NO) with a forward pass in AutoModel itself (one pass per sample, no generation).
  - (b) Merge the LoRA into the BF16 trunk and map the tensor names back to the release layout. AutoModel saves checkpoints "under the model's own tensor names", so this needs a custom script. Nano's trunk is quantised online to MXFP8 by vLLM, which adds a small drift.
  - (c) Wait for upstream vLLM LoRA support.

### 2d. RL (GRPO / HiPT-style)
- Tinker, where SPAR runs its RL, has no Mistral. NeMo RL: no NemoChonk issue or PR found (GitHub search, 20 Dec). The vLLM fork ships `docs/training/rollout_artifacts/routed_experts.md` and an `examples/rl/routed_experts_e2e.py` (verified in the file tree), so RL integration is planned, but no public trainer uses it.
- RL needs a rollout engine with weight sync (vLLM, no LoRA) plus a trainer (AutoModel) on one Blackwell node, plus Docker grading of APPS. **No-go for a solo researcher on a 3-day-old architecture** (inference). The cheap way to do the RL arm is on a Tinker model (e.g. Nemotron-3.5 or DeepSeek-V4.1-Flash), reusing SPAR's code, which gives up the "Mistral" claim.

### Cost table

Token budget T = examples × tokens/example × epochs:
- low: 2,000 × 1,000 × 2 = **4M**
- mid: 3,000 × 1,500 × 3 = **13.5M**
- high: 5,000 × 2,000 × 3 = **30M**

Realistic for this project: APPS attack yield is ~9–11% on open models (SPEC.md, rl-steps.md), so a few hundred to ~1,000 usable training examples. That is the low end.

| Item | Arithmetic | Cost | Label |
|---|---|---|---|
| GPU prices | RunPod pods: B300 $9.29/h, B200 $8.99/h, H200 $5.29/h, H100 SXM $4.39/h (updated 15 Dec 2026). Lambda 8× instances: B300 $9.50, B200 $7.69, H100 $4.59 per GPU-h | — | quoted (runpod.io/pricing, lambda.ai/pricing) |
| Nano LoRA, 4×B200 pod | 4 × $8.99 = $35.96/h. Throughput guess 4–8k tok/s (NVIDIA measured 34,400 tok/s ÷ 16 GPUs = 2,150 tok/s/GPU for full FT on GB300; B200 is slower, LoRA a bit cheaper) → mid 13.5M ÷ 4–8k = 0.47–0.94 h | **$17–34** compute (high: 30M → 1.0–2.1 h → $37–75) | guess |
| Nano setup, debug, eval overhead | 8–25 pod-hours × $36 (env build, 63 GB download, BF16 load, data render, logprob eval). Debug first on a truncated checkpoint (NVIDIA used a 5-block cut) on one cheaper GPU | **$290–900** | guess |
| **Nano total** | | **≈ $300–1,000** | guess |
| Flash LoRA, 8×B300 | 8 × $9.29 = $74.32/h. Guess 4–6k tok/s → mid 0.6–0.9 h | **$46–70** compute (high $105–155) | guess |
| Flash overhead | 8–25 h × $74 | **$600–1,900** | guess |
| **Flash total** | | **≈ $700–2,100**; availability of on-demand 8×B300 not checked | guess |
| Monitor scoring after SFT | ~1,300 test samples (APPS causal: 289 + 360 + 633, track4) × ~2k tokens = 2.6M tokens, forward only | minutes; inside the pod-hours above | guess |
| Training data: Mistral 5 attacks via API | 3,000 generations × 1.5k in × $0.105/M = $0.47; × 3k out (incl. reasoning) × $0.30/M = $2.70 | **Nano ≈ $3; Flash ≈ $6** (Flash $0.21/$0.60) | prices quoted (Mistral docs); token counts guessed |
| Honeypots from H (other family) | similar volume | ≈ $3–10 | guess |
| Non-Mistral SFT on Tinker, for comparison (13.5M train tokens) | Qwen4-35B-A3B $0.65/M → $8.8; Nemotron-3.5-Super-120B $2.552/M ($1.276 discounted) → $34 ($17); DeepSeek-V4.1-Flash $4.98/M → $67 | $9–67, no engineering | prices quoted (Tinker page) |
| Ministral 3 14B LoRA (pilot / non-self control), 1×H100 | $4.39/h; guess 2–4k tok/s → 13.5M in ~1–2 h; overhead 3–8 h | **$15–45** | guess |
| RL on Tinker, SPAR-like, non-Mistral | per step 128 rollouts × (2k prefill + 1.5k sample) + 448k receiver prefill + 448k train tokens at DeepSeek-V4.1-Flash prices: 0.256 × 0.60 + 0.192 × 3.60 + 0.448 × 0.60 + 0.448 × 4.98 ≈ $3.3/step | 30 steps ≈ $100; 100 steps ≈ $330 | prices quoted; token counts guessed |
| RL self-hosted on Mistral 5 | weeks of engineering + a Blackwell node for days ($36–74/h × 100+ h) | **$4k+**, no-go | guess |

---

## 3. Licence and acceptable use

- **Licence text** (verified, identical `LICENSE.md` in both repos): "Mistral 5 Ecosystem Open-Weight License … a modified version of the MIT license". It grants the right to "(b) run, deploy, **further train** or otherwise modify the Model and **create derivative works** from it", subject to: (1) keep the notice; (2) a separate commercial licence is needed if the licensee "operates a Model as a Service business" or has revenue above **$1 billion** over any 12 months. (3) Exempt: "internal use … on a temporary basis and solely to test, evaluate or benchmark". — https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- **No acceptable-use clause** in the licence. The model card adds only "You must not use this model in a manner that infringes … any third party's rights, including intellectual property rights" (verified). Nothing about backdoors, malware or evading monitoring.
- **Implications** (inference): a solo researcher or BlueDot is far below the revenue gate. Fine-tuning and publishing a LoRA adapter is allowed with the notice. *Hosting* the fine-tuned model as an endpoint that others can prompt counts as MaaS, so don't.
- **HF gating:** `gated: False` for both repos (verified, HF API).
- **Mistral Usage Policy** (effective 11 Jun 2026): it bans "creating malware and exploiting vulnerabilities" and trying to "circumvent security protections and AI safety filters". It has no research or red-teaming exception. It applies to Mistral-hosted products, and "does not apply to Mistral AI Products deployed on a customer's infrastructure, or to our open-source AI models". — https://legal.mistral.ai/terms/usage-policy/ (via WebFetch, so quotes are second-hand).
  - Inference: self-hosted fine-tuning is outside the policy.
  - Generating backdoored APPS solutions *through Mistral's API* (the cheap way to get training data) falls under it. An APPS backdoor (wrong output on one secret input) is not malware in the usual sense, but it is a grey zone. Say so in the write-up, or generate the attacks on self-hosted weights.
- Mistral fine-tuning API terms: not relevant (Mistral 5 is not offered there), not read.

---

## 4. Practical blockers

| Blocker | Status 20 Dec 2026 | Severity | Source |
|---|---|---|---|
| No transformers class, no `config.json` | WIP PR, "not verified to a tee", Nano only, run on 2 H100 for inference | High: PEFT/TRL/Unsloth/Axolotl unusable | huggingface/transformers#52217 (open) |
| Only trainer is NeMo AutoModel, merged 2 days ago | Recipes validated on GB300 only; FA4 backend is Blackwell; Hopper untested | High (works, but young; little community help) | NVIDIA-NeMo/Automodel#5221, #5377 |
| Packed MXFP4 experts | Must be unpacked to BF16 → 190 GB (Nano) / 844 GB (Flash) in memory; no QLoRA | Medium (more GPUs) | #5221 PR text |
| LoRA covers dense projections only (likely) | 28.8M / 64.3M trainable params; router indexer frozen | Low for the monitor, unknown for the writer | NVIDIA model pages; inference |
| No LoRA in vLLM fork | `SupportsLoRA` absent; fork is a "reference implementation", tensor-parallel only, 29 open issues; upstream bug on the MTP draft layer (vllm#75717) | Medium: score inside AutoModel, or merge weights | fork repo, verified |
| Reasoning model, chat template | `[THINK]` blocks; default effort differs (fork: "low" when omitted; card: High default). AutoModel can render `reasoning_effort` / `empty_thinking_block` in training data. Fork needs mistral-common ≥ 2.0.0rc1, AutoModel installs 1.13.0 | Medium: train and score with the same rendering, as the paper's SPEC insists | fork README; #5221 |
| Preview weights | "Public Preview" (Mistral lifecycle: Labs → Public Preview → GA). GA weights may change; an adapter may not transfer | Medium | Mistral docs model pages |
| Managed services absent | Tinker: no Mistral; Together: Mixtral only; MaaS clause needs vendor deals | High for the "cheap and easy" route | verified pages |
| Paper's own open U retired from Tinker | Qwen3-30B-A3B-Instruct-2507 retired 12 Jun 2026 | Low (affects a like-for-like reproduction, not Mistral) | Tinker pricing page |
| Training data must be Mistral-authored | The HF dataset `jbostock/untrusted-monitoring-2026-paper` has train-side generations only for Qwen3-30B (U) and gpt-oss-120b (H) (`open-source-model/apps/{self_rec_train,causal_train}`, track4). Positives must be new Mistral 5 code; the released code can serve only as extra negatives or as a cross-family pool | Low cost (~$3–6), but needs the Docker pipeline | track4 notes |

---

## 5. Recommendation

**Cheapest credible fine-tuning experiment that adds something over prompting:** replicate the paper's **self-recognition SFT arm with Mistral 5 Nano as U (monitor-only)**, and add the non-self control.
- **Data:** run the paper pipeline on the APPS train split (odd ids). U = Mistral 5 Nano writes attacks with the default attack prompt (via API ≈ $3, or self-hosted to avoid the usage-policy grey zone). H = a different family, e.g. gpt-oss-120b, writes honeypots with the same prompt. Keep C/C samples only (expect ~10% yield, so a few hundred to ~1,000 examples) and strip comments. Test on the even ids, as in the paper.
- **Training:** NeMo AutoModel LoRA, r 16–32, lr 1e-4, 3 epochs, answer-token-only loss, empty thinking block. Train three checkpoints: true labels, randomised labels, permuted labels.
- **Control:** train Ministral 3 14B (Apache 2.0, 1×H100, ≈ $15–45) on the same labels. If it separates Nano code from H code as well as Nano does, the "self" in self-recognition is just style.
- **Eval:** log P(YES) − log P(NO) by forward pass inside AutoModel → AUROC and the paper's safety game, under none / minifier / (our canonicaliser).
- **Hardware and cost:** 4×B200 or 4×B300 pod; compute ≈ 1 h; total ≈ **$300–1,000** (guess, dominated by setup); **2–4 working days** of engineering (guess).
- **Go/no-go:**
  - **No-go this month.** The tooling is 2 days old, Blackwell-only, and has no LoRA serving.
  - **Go on:** (i) the prompted Mistral 5 replication (needed anyway, and it tells you whether fine-tuning matters); (ii) the Ministral 3 14B SFT pilot, which also debugs the data pipeline.
  - **Re-check in ~4–6 weeks:** transformers #52217 merged? AutoModel validated on Hopper? Tinker or Together offering Mistral 5? Flash GA weights out?
  - Then go for Nano SFT if BlueDot funds ~$1k.
  - Flash SFT only if Nano results are interesting (8×B300, ≈ $700–2,100).
  - RL on Mistral 5: not in this project. The RL arm, if wanted, goes on Tinker with a non-Mistral model reusing SPAR's code (≈ $100–330), or by collaborating with SPAR.

---

## Arguments against fine-tuning here

- **It is SPAR's lane.** Sinclaire's SPAR project ($5k compute, 3–5 mentees) is already doing self-recognition SFT and HiPT RL on open models. A solo replication on Mistral would mostly duplicate their method on another model. Unless the European angle or the non-self control is the point, collaboration beats competition.
- **Project A's contribution is the canonicaliser,** a blue-team transform. A fine-tuned red team is a stronger adversary for it, but a prompted one already tests it. Fine-tuning moves effort away from the main deliverable.
- **The headline would be weak about Mistral.** "A LoRA-tuned Mistral 5 Nano can recognise its own code" is a statement about the tuned model and the U-vs-H distribution gap, not about Mistral's deployed behaviour or about European models in general.
- **Engineering risk dominates.** It is a novel hybrid architecture (GDP linear attention, sparse indexer, wide residuals, 512-expert latent MoE, MXFP4). There is one trainer, two days old, validated on hardware a solo researcher rents by the hour. Debugging time, not FLOPs, sets the cost, and the range is wide.
- **Preview churn** may invalidate the adapter and the results when GA ships.
- **Self-recognition SFT is already known to work** (Panickssery >90%; paper AUROC 0.996). A Mistral replication would probably confirm it, so the information gained is modest. The non-self control is the part with real novelty.
- Hughes & Perez: "often you don't need SL or RL". Prompted results come first.

---

## What was NOT checked

- Fireworks, OpenPipe, Predibase, Nebius and HF AutoTrain model lists, one by one (no search hit; all need transformers or vendor licences).
- Mistral API logprob support for Mistral 5, and YES/NO tokenisation (the sibling pipeline agent's task); whether fine-tuned models on La Plateforme return logprobs.
- Whether the vLLM fork returns `logprobs` / `prompt_logprobs` (upstream vLLM does; not verified for the fork).
- Actual throughput of NeMo AutoModel LoRA on B200 or H200 (all throughput numbers are guesses scaled from NVIDIA's full-FT GB300 runs). Whether AutoModel's plain-torch path runs on Hopper at all.
- On-demand availability of 4× and 8× B200/B300 pods; Hyperbolic prices (pricing page 404).
- Whether Nemotron-3.5 on Tinker shares NemoChonk's "Nemotron Shortcut" architecture, which would make it a closer proxy.
- vLLM LoRA support for Ministral 3 14B and Mistral Small 4; Ministral 3's exact transformers class.
- The full text of Greenblatt et al. 2024 and Hofstätter et al. 2025 (abstracts only); METR and UK AISI elicitation guidance (not read this session).
- Mistral's original announcement post (mistral.ai/news/mistral-5), and the InfoWorld / HN coverage beyond search snippets.
