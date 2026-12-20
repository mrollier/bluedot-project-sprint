# Mistral 5 Flash and Nano (preview): launch post and Hugging Face model card
Mistral AI (17 Dec 2026), company launch post and model card (not peer reviewed). https://mistral.ai/news/mistral-5 ; model card https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview ; API docs https://docs.mistral.ai/models/mistral-5-flash. Source: [mistral2026-mistral-5-preview.html](../papers/mistral2026-mistral-5-preview.html), [mistral2026-mistral-5-flash-hf-card.html](../papers/mistral2026-mistral-5-flash-hf-card.html)

## Summary
Mistral released two open-weight preview models, built with NVIDIA ("Nemotron Coalition"). Mistral 5 Flash is a 422B mixture-of-experts model with 24B active parameters; Mistral 5 Nano is 95B with 7B active and runs on one Hopper GPU. Both have a 1M-token context window, three reasoning-effort levels (low, high, max; high by default) and API ids `mistral-5-flash` / `mistral-5-nano`. The Hugging Face repo is named `NemoChonk-Flash-422B-A24B-Preview`; the card is headed "Mistral 5 Flash Preview". The licence is the "Mistral 5 Ecosystem Open-Weight License", a modified MIT licence: free use, but large companies and model hosters need a separate agreement; the post says "testing and benchmarking are permitted". The safety content is limited to refusal rates on malicious cyber requests and a statement that external red-teaming is ongoing. There is no system card, no alignment or scheming evaluation, and nothing on sabotage, collusion or monitoring.

## Key numbers
- Size and price: Flash 422B (24B active), $0.21 input / $0.025 cached / $0.60 output per M tokens; Nano 95B (7B active), $0.105 / $0.0125 / $0.30 (launch post).
- Refusal on malicious cyber requests, Large 4 / Nano / Flash (launch post chart): CyberSecEval 4 71.1% / 81.8% / 82.3%; StrongREJECT cyber subset 96.4% / 97.7% / 98.4%; JailbreakBench cyber subset 100% / 100% / 100%. Comparators: DeepSeek V4.1 Flash 54.5% (CyberSecEval 4), Kimi K3.1 Pro 66.2%.
- Model card: "refusal rates of 97.7% to 100% on malicious cyber request benchmarks (StrongREJECT, JailbreakBench, and AgentHarm cyber subsets)"; "External red teaming is ongoing, and we will publish results when they are available"; "not best in class on offensive cyber capabilities".
- Capability: Artificial Analysis Intelligence Index 40.4 for Flash (company-reported); internal coding eval on 200 held-out merged PRs, Flash solves 77%.
- Serving: Mistral's vLLM fork with `--tokenizer-mode mistral --reasoning-parser mistral --tool-call-parser mistral`; recommended sampling temperature 1.0, top_p 1.0, min_p 0.005 (model card).
- API: the chat endpoint documents `logprobs` and `top_logprobs` parameters, `prefix` for assistant messages, `reasoning_effort` and `random_seed` (docs.mistral.ai/api/endpoint/chat, read 20 Dec 2026). Whether logprobs are returned for Mistral 5 was not tested.

## Critique
- Every number is the company's own and is labelled preliminary. Secondary coverage reports a chart/card mismatch on one coding benchmark (26.7% against 24.9%); not checked here.
- The refusal benchmarks are cyber subsets only. A high refusal rate on prompts that look malicious says nothing about whether the model will plant a subtle backdoor when told it is a red-team exercise, which is the request a control study makes.
- "Preview" means checkpoints, API behaviour and serving may still change. A study that must be reproducible should pin the open weights (Hugging Face revision), not the API alias.
- No third-party safety evaluation existed three days after release (searches on 20 Dec 2026).

## Relevance
For moving project A to Mistral. Two practical points and one risk. (1) Open weights plus a cheap API make it possible to run U and the monitor on one pinned checkpoint and, later, to fine-tune or probe it, which GPT-4.1 does not allow. (2) If `logprobs` really works, the base paper's YES/NO scoring can be replayed as probabilities. (3) The heavier cyber-refusal training may raise refusals when U is asked to write backdoors. Mistral Large 3 did write 57 vLLM backdoors in a ControlArena study ([anon2026-deterrence-colluding-reviewers](anon2026-deterrence-colluding-reviewers.md)), but Mistral 5 is untested, so a small refusal pilot should come first.
