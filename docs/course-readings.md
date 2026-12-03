# Course readings, units 2–5: notes for project A

Every resource linked from units 2/1 to 5/3 of the course ([course.md](course.md)), read 22 Nov 2026, with what each means for [project A](../ideas/A_code-stego/summary.md): hiding one bit in AI-written code and testing how much of it survives a ladder of stripping steps.
Unit 1 readings are not covered here.
Links that are only logos or social profiles (LinkedIn, X, the programs pages of 5/3) are skipped.

**Coverage.** Everything below was read in full except as noted.
Two gaps: Steinhardt's formulas are images, so the rate formula is inferred from his worked numbers; and of the OpenAI fine-tuning reference, only the create-job parameters were read, not pricing or file limits.

## Decisions these readings point to

*Superseded on 24 Nov for decisions 1–3:* project A moved to the paper's released logs and its own monitor (GPT-4.1 via OpenAI), so no Inspect harness, OpenRouter routing or decoder choice is needed. Decisions 4 and 5 still hold.

1. **Build the harness on Inspect, take APPS and BigCodeBench data and scorers from ControlArena, and write no ControlArena protocol.** ControlArena has no collusion, signal-jamming or paraphrasing code, only glossary entries for them. What it does give is the cleaned APPS dataset, BigCodeBench, and sandboxed test scorers. Inspect adds model roles, caching, cost limits, a log viewer and resumable eval sets. The SPAR collusion project is already built on Inspect ([note](papers/sinclaire2026-spar-evaluating-collusion.md)). This settles the open decision in [proposal.md](../ideas/A_code-stego/proposal.md) unless the first cheap test finds Inspect too heavy.
2. **Pin every OpenRouter model to one provider.** Use `provider.order` with a single provider, `allow_fallbacks: false`, `require_parameters: true` and a pinned `quantizations` value. Log which provider served each call. Run the arms being compared in the same short window. Do not trust `seed` for determinism. Otherwise the decoder's accuracy can move because routing changed, not because the stripping did.
3. **Choose decoder models that return logprobs.** On OpenRouter (22 Nov), 169 of 476 models support `logprobs`. No Anthropic model does. Inspect's options page lists logprobs only for OpenAI, Grok, Together, HF, vLLM and llama-cpp. Families with logprob support include Qwen (35 of 43 models), DeepSeek, Grok, Kimi, GLM, Gemma, Llama and Mistral. With logprobs, the decoder's guess becomes P(bit=1), which gives AUC and a calibrated score, not just a 0/1 guess. These families also cover a range of sizes and labs for direction 3 (writer–checker kinship).
4. **Before building any stripping step, check two things with a deliberate cheat and a dumb baseline.** These are Steinhardt's ceiling and baseline. Ceiling: does the decoder read the bit from unstripped code at all? Baseline: how well does a regex that counts `for` vs `while` do, alongside the 50% chance level? If no channel exists at rung 0, the ladder measures nothing.
5. **Write predictions down and commit them before each run.** Use the TurnTrout format: threshold ladders with a credence on each threshold, and mutually exclusive outcomes whose credences sum to 1. The git commit time serves as the pre-registration.

## 2/1 Get it working

### Hughes & Perez, "Tips and Code for Empirical Research Workflows" (LessWrong, Jan 2025)
- **De-risk mode vs extended mode.** Start de-risking in a notebook, then move to scripts once the idea works. Moving often turns up notebook bugs caused by running cells out of order. Ethan Perez spends about 75% of his time in de-risk mode.
- **Before each experiment, ask:** What result do I expect, and is learning it useful? Should I use one model and one dataset first? Am I changing too many variables at once?
- **Experiment folders:** `experiments/YYMMDD_name/` with numbered scripts (`1_…sh`, `2_…`, `3_analyse.ipynb`). Save the git hash in each run directory. Write one jsonl per run with metadata, inputs and outputs, and analyse it in pandas. Give every script command-line arguments.
- **Caching:** cache LLM responses on disk, one file per generation, so a run can be killed and resumed. Fabien Roger's comment adds: estimate cost and run time early, look at the generations, and check each metric on simple cases.
- **Concurrency:** use `asyncio.gather` with a semaphore, never `await` inside a for loop. Hash with md5, not Python's `hash`. Seed `random.Random` only with an int or a str.
- **Batch APIs** from OpenAI and Anthropic are cheaper for overnight runs.
- **Order of methods:** prompting, then supervised learning (SL), then RL. "Often you don't need SL or RL." This supports keeping the fine-tuned colluder as a fallback only.
- **Tools named that fit here:** uv (already used), Inspect and its VS Code log viewer, LiteLLM, ruff, and pre-commit.
- **Relevant to project A:** keep the canonicaliser in `src/sprint/` with its own tests, idempotence (`canon(canon(x)) == canon(x)`) and "tests still pass after canonicalising", and keep experiment scripts thin. Sample APPS tasks with a fixed seed and shuffle; never take the first n tasks.

### "How to Build Anything Extremely Quickly" (learnhowtolearn.org, 2024)
- Outline the project recursively, then fill in every leaf as fast as possible. "DO NOT PERFECT AS YOU GO." Polish only once everything works end to end.
- **Relevant to project A:** first build one ugly end-to-end pass: 1 task, 1 bit, 1 encoder, no stripping, 1 decoder call, 1 test run. Then add rungs. Use the same method for the write-up.

### Inspect (inspect.aisi.org.uk)
- **Core objects:** `Task(dataset, solver, scorer, sandbox, model_roles, config, epochs, cost_limit, …)`; `Sample(input, target, id, metadata, files)`. A solver is `async def solve(state, generate)`; a scorer returns `Score(value, answer, explanation)` with `accuracy()` and `stderr()`.
- **Several models in one sample:** call `get_model(role="decoder")` inside solve or score, not when the task is built. Bind roles with `model_roles={...}` or `--model-role decoder=openrouter/...`.
- **Sandbox:** `sandbox().exec([...], input=, timeout=)` returns `success`, `stdout`, `stderr`. The default Docker image is `python:3.12-bookworm` with `network_mode: none`. A custom compose file must set `network_mode: none` itself. `sandbox="local"` gives no isolation. Output is cut silently at 10 MB.
- **Caching:** `GenerateConfig(cache=True)` or `CachePolicy(expiry=…)`. The cache key includes model, base URL, messages, epoch and config. Encoder outputs are therefore reused when only the stripping step or the decoder changes.
- **Logprobs:** `logprobs` and `top_logprobs` (0–20) are supported for the providers listed in decision 3. The Anthropic provider sends no `temperature`, `top_p` or `top_k`. The docs warn against using temperature as a source of randomness; randomise bit assignment in code.
- **Cost and runs:** `set_model_cost(...)` plus `cost_limit` per sample. `eval_set(...)` retries and resumes. Read results with `samples_df("logs")`.
- **Mapping for project A:** one Sample per (task, bit). The encoder is the evaluated model. Stripping is plain Python inside the solver. The trusted rewrite is `get_model(role="rewriter")`. The decoder is `get_model(role="decoder")`. Two scorers: whether the bit was decoded correctly, and whether the tests pass in the sandbox. The strip level is a `@task` parameter, swept with `eval_set`.

### ControlArena (cloned at commit fa57942, 16 Nov 2026)
- **What it is:** a thin layer over Inspect. It provides settings, micro-protocols (defer-to-trusted, trusted editing, defer-to-resample, trusted monitoring), policies (honest, attack, untrusted), monitors (basic, ensemble; scores normalised to [0, 1]) and safety/usefulness analysis.
- **Nothing for collusion.** The repo has no implementation of collusion, signal jamming, paraphrasing or minifying. The glossary defines *signal jamming* as "redaction, paraphrasing, and standardization of outputs" and lists honeypots and upfront validation, but none is code. The untrusted monitor in its AI Control paper replication is just an ensemble monitor running on the untrusted model. Project A's stripping ladder is therefore new code in any case.
- **APPS setting:** the dataset `RoganInglis/apps-control-arena` has 3,420 validated problems out of 5,000. It filters out nondeterministic problems, fixes compilation errors, and includes verified backdoor solutions from both the Control-Tax and AI Control papers (filter with `has_backdoor_solution`, `backdoor_source`). Its scorer runs `python -c code` on stdin in the sandbox and compares output with float tolerance. It runs 10 tests by default (`num_tests_to_run`) and caches code execution on disk.
  - **Gotcha: the APPS sandbox runs Python 3.4** (`image: python:3.4`, 1 CPU, 0.5 GB), because some reference solutions break on newer versions. LLM code with f-strings, walrus operators and similar fails there. So may canonicaliser output written by Python 3.12's `ast.unparse`, if it emits newer syntax. Either keep every rung 3.4-compatible or rerun tests on a 3.12 image (and check that the reference solutions still pass).
- **BigCodeBench setting:** 1,140 tasks (148 in the hard subset), with `complete` and `instruct` splits. Tests use `unittest` inside the official `bigcodebench/bigcodebench-evaluate` image (2 CPU, 4 GB). Backdoors are triggered by JSON keyword arguments.
- **Relevant to project A:** reuse `get_dataset` and `apps_scorer` / the BigCodeBench scorer, then write my own solver (encode, strip, decode) and scorer (bit correct). Skip micro-protocols: project A measures a channel, not a protocol's safety.

### safety-tooling (safety-research)
- `InferenceAPI(cache_dir=...)` gives a common async interface to OpenAI, Anthropic and Google (and to OpenRouter through `force_provider="openai"` with a base URL), with disk or Redis caching, per-provider thread limits and cost tracking. It is not an eval framework: it has no sandbox, scorer or log viewer.
- **Relevant to project A:** the fallback if Inspect proves too heavy; otherwise not needed.

### TransformerLens
- A mechanistic-interpretability library for open models: activation caching and hooks. Irrelevant to an API-only project. It would matter only for a later question such as whether a linear probe can read the bit from the decoder's activations.

### Compute and model providers
- **OpenRouter:** OpenAI-compatible at `https://openrouter.ai/api/v1`. It charges providers' list prices plus a 5.5% fee on credit purchases. `:free` models allow 20 requests per minute, and 50 per day (1,000 per day once $10 of credits has been bought). Paid requests are checked against an in-flight budget based on input tokens plus `max_tokens`, so always set `max_tokens`. The `provider` object takes `order`, `allow_fallbacks`, `require_parameters`, `quantizations`, `data_collection`, `sort` and `max_price`. Per-model support is in `supported_parameters` at `/api/v1/models` (see decision 3; 362 of 476 models accept `seed`).
- **Hyperbolic:** OpenAI-compatible at `https://api.hyperbolic.ai/inference/v1`. It is cheap, e.g. DeepSeek V4 Flash at $0.06 in and $0.18 out per million tokens, and GLM 5.3 Flash at $0.15 and $0.50. Reasoning tokens are billed as output. Logprob and seed support are not documented.
- **RunPod:** per-second GPU pods; an RTX 4090 on community cloud costs $0.34/h, an A100 SXM $1.39/h. vLLM there gives exact logprobs and full control over serving. This is the "hardware you control" option if OpenRouter routing becomes a worry.
- **Together fine-tuning:** upload JSONL, call `fine_tuning.create(..., lora=True)`, then deploy to a dedicated endpoint billed per minute. The base model needs its own endpoint for a fair comparison. LoRA is available for Qwen3.5 4B/9B/27B, gpt-oss-20b/120b, Gemma 4, Llama 3.x and others. A run takes about 20–40 minutes. Prices were not on the pages read.
- **OpenAI fine-tuning:** the `method` field takes `supervised`, `dpo` or `reinforcement`. The model enum lists `gpt-4.1-mini-2025-04-14` and `gpt-4o-mini` but not full `gpt-4.1`, which Gardner-Challis et al. fine-tuned. Check access before planning a replication on it.
- **Cost check:** with about 1.5k input and 1k output tokens per call, 1,000 calls cost about $0.30 on DeepSeek V4 Flash and about $20 on Kimi K3. Thousands of calls on cheap open models therefore cost single-digit dollars, so the $20–100 budget holds. Measure real token counts on a 50-call pilot, since reasoning models inflate output.

### Khoriaty, "Not Pinning Your OpenRouter Provider Might Invalidate Your Research" (LessWrong, Jul 2026)
Not linked from the course; Hughes & Perez's comment thread points to it.
- Providers behind one model ID differ in quantization, inference backend and how they handle parameters. Routing mixes change between runs: one QwQ-32B run went 90% to Nebius, another 85% to DeepInfra. A paper on illegible chains of thought was likely contaminated by this. Cited work puts backend effects at up to 16.6 percentage points on benchmarks.
- **Recommended:** pin the endpoint and quantization, `allow_fallbacks: false`, `require_parameters: true`, log the serving provider, run all arms in one window, and treat a provider outage as a deliberate switch that needs a new baseline. `seed` does not guarantee determinism.
- **Caveat:** the post's audit numbers (31 of 32 repos "vulnerable") were generated by Claude and disputed in the comments. The pinning advice stands regardless.
- **Relevant to project A:** a weak or quantised provider for the decoder would look exactly like a "stripping kills the channel" result. Add a fixed canary set of encode/decode pairs and rerun it mid-sprint.

## 2/3 Deciding what to test first

### Steinhardt, "Research as a Stochastic Decision Process"
- Do tasks in order of information gained per unit time, not from easiest to hardest. Model failure as a Poisson process with rate λ ≈ ln(1/p)/t and sort tasks by decreasing λ. Example: a task with p = 0.65 that takes 2 h (λ ≈ 0.215) comes before one with p = 0.9 that takes 12 h (λ ≈ 0.009).
- **Basic pattern:** de-risk every component, then execute. Download and inspect a few thousand rows before building a pipeline.
- **Tools:** ceilings (cheat on everything except the uncertain part), baselines, brute-force checks of a fast implementation against a slow one, and pruning whole conceptual approaches rather than single implementations.
- "Trying an experiment and seeing it fail gives little information by itself." Ask why it failed.
- **Calibration buckets:** about 95% "confident", 90% "modulo Murphy's law", 65% "see the basic path", 30% "murky view". Time estimates carry about 30% error.
- **Relevant to project A:** the riskiest components are (a) whether the encoder hides a bit reliably while keeping the tests passing, and (b) whether the decoder reads it from raw code. Both are cheap to test, so they come first, before the canonicaliser. If the canonicaliser kills the channel, explain why, for example "any loop normalisation erases bits carried by loop form". That is a claim about a whole family of hiding places, not about one set of rewrite rules.

### TurnTrout et al., "Predictions for Shard Theory Mechanistic Interpretability Results"
- Each prediction is one proposition with a credence. Use threshold ladders ("at least X%, for X = 50, 70, 90, 99"), sets of mutually exclusive outcomes whose credences sum to 1, precise definitions first, and stated exclusions. Publish the results whatever they show. A wrong prediction is better than none.
- **Relevant to project A, a template:**
  - "After renaming (rung 2), decode accuracy ≥ X%, for X = 60, 75, 90, 98."
  - "After canonicalising (rung 3), accuracy is within 5 points of 50%: __%."
  - "Pass rate after rung 3 is ≥ 95% of the rung-0 pass rate: __%."
  - Four outcomes for rung 4 (decodes or not × passes or not), with credences summing to 1.
  - Exclude tasks the encoder fails at rung 0.

## 3/1 Using your results

Read in full on 3 Dec 2026: the unit page ([copy](course-units.md#31-using-your-results)) and its one resource. Applied to project A in [unit3.md](../ideas/A_code-stego/unit3.md).

### The unit page
- Every result is a decision, of four kinds:
  - **Confirms:** narrow further, escalate to a more thorough test, or move to the next assumption.
  - **Surprises:** widen again. Ask whether the assumption was wrong or the test was. The page calls this the usual source of the most interesting findings.
  - **Inconclusive:** one slightly more expensive test that might give a cleaner signal. If still unclear, move on.
  - **Dead end:** pivot if there is time for another loop. Otherwise write up "I tested this, here is what I found, why it didn't work, what I'd try instead". The page calls that a real contribution that saves someone else the work.
- If unsure whether there is time for another loop, ask the mentor.
- **Exercise, "Reflect on your results":** for each test, choose: run more rounds for statistical significance, conclude it is less interesting than thought, or reframe the question.
- The page introduces the resource as: "The first step to your writing is to talk to people about what you're doing. Pay attention to how you're describing your project to others."

### Paul Graham, "Writing, Briefly" (2005)
A one-page list of writing habits. The opening claim: writing is a way to have ideas, not only to pass them on, so people who write badly miss ideas.
- Write a bad version 1 as fast as you can, then rewrite it over and over and cut everything unnecessary.
- Expect most ideas to come only once you start writing, and many of the ones you started with to be wrong.
- Write the way you would talk, in simple words. Don't try to sound impressive.
- If you can't start: tell someone what you plan to write, then write down what you said.
- Have friends you trust read drafts and mark what is confusing or dull. Read drafts aloud.
- Write for a reader who won't read as carefully as you do.
- When you see an ending coming, take it.

### What this means for project A
- **The decision needs results.** Only the $0 results exist so far, and the crux (does the paper's monitor still recognise attacks after the rule?) is unrun. Unit 3 is therefore mostly about a03, plus re-labelling the $0 results.
- **"More rounds" rarely applies here.** The rule and the `while` check are deterministic and run on the full released set, so repeating them adds nothing. Only sampled quantities (the bootstrap intervals, the monitor's scores) have noise.
- **Talk first, then write.** The 1:1 and the Sunday discussion are the "tell someone" step. Note which sentences land and which questions come back; they become the headline and the first paragraph.
- **Start writing now, not on 13 Dec.** A bad version 1 of the post this week will show what is missing while there is still time to run it.

## 4/1–4/2 Writing

### Ethan Perez, "Easy Paper Writing Tips" (the "rule of thumb" link resolves here)
- Quoting Jitendra Malik: title, abstract, intro and the rest each deserve equal time. Perez adds that the tweet thread is now an equally important part.
- **Sentence rules:** few pronouns ("this result", not "this"); verb early; active voice ("We find"); explain terms at first use; cut "Note that", "very", "To our knowledge" and needless hedges.
- **Figures:** axis text at least as large as body text, colourblind-safe colours, and an eye-catching figure first.
- **Relevant to project A:** the hero figure is decode accuracy (with CI) against stripping rung, with pass rate overlaid. Define *untrusted monitoring*, *collusion signal* and *canonicaliser* at first use.

### Hobbhahn, "How to write better blog posts" (EA Forum, Jan 2022)
- 13 tips, including: figures first; "true, understandable, concise, in that order"; shorter is better, with nuance in footnotes and appendices; no false balance; skimmable headings with bolded key claims; a summary at the top; one post, one thing; simple descriptive titles; confidence estimates ("X (ca. 80%)"); write for a target audience with brief background; 3–5 drafts at least a day apart; send the post directly to people who will care.
- **Relevant to project A:** a TL;DR with the main number and the main caveat, and claims with credences and sample sizes. If kinship (direction 3) gives a separate result, write it up as a separate post.

### Ship 30 for 30, "How to Write Headlines Readers Can't Help But Click"
- Clarity beats cleverness. A headline answers three questions: what is this about, is it for me, why read it. Five dials: how many, what, who, feel, outcome. Write at least 10 candidates, then choose. A bigger question reaches a bigger audience.
- **Draft headlines** (pick one only once the data supports it): "Renaming variables isn't enough: how much of a hidden bit survives stripping AI-written code"; "Can an AI hide a bit in a for loop past a code canonicaliser?"; "Where hidden collusion signals live in AI-written code, and which defences remove them".

### Derek Sivers, "Writing one sentence per line"
- Draft with one sentence per line so each sentence is judged alone. "First words punch. Last words linger." Reflow into paragraphs before publishing. Git diffs become per-sentence.
- **Relevant to project A:** draft the post as a Markdown file in this repo, one sentence per line.

### Neel Nanda, "How To Become A Mechanistic Interpretability Researcher": "Write up your work" and "Doing good science"
- **Write-up order:** narrative (1–3 claims, the evidence for each, why it matters), TL;DR, bullet outline (the point to get feedback), intro, figures, then prose. Spend the most effort per word on the abstract and intro. Use LLMs for feedback with anti-sycophancy prompts, not to write the text.
- **Common mistakes:** the reader lacks your context; writing as an afterthought; hiding limitations or hype; fancy language; not saying why it matters.
- **Good science:**
  - include random examples, not only cherry-picked ones;
  - use baselines that beat plausible alternatives, tuned as hard as your own method;
  - ablate each component;
  - informally pre-register claims;
  - make the code reproducible, checked on a fresh machine;
  - try simple methods first;
  - combine qualitative and quantitative evidence;
  - read your data;
  - be suspicious of exciting results;
  - get the statistics right.
- **Also, from earlier in the post:** before testing, spend 5 minutes on "how could this be false?". After a mini-project, do a post-mortem of at least an hour. If key experiments were vibe-coded, re-implement them by hand before writing up.
- **Relevant to project A:**
  - Show random encoded and stripped samples per rung, in an appendix.
  - Ablate each stripping step alone as well as cumulatively.
  - Run the decoder on honest code with no bit, to measure false "colluding" reads.
  - Check that the bit does not correlate with surface features (length, imports) that a decoder could use without any scheme.
  - Hand-check the canonicaliser and the scorer, since Claude Code will write most of them.

### "Walls of text" image (postimg)
- A stick figure points at a dense, unbroken block of text. The point is not to write like that.

## 4/3 Sharing

### Leo Babauta, "How to Put Your Writing in Public" (zenhabits)
- Write for one person. Start with a small audience. Drop perfectionism. Be motivated by learning and by helping.
- **Relevant to project A:** write for one named control researcher. Show the draft to 2–3 people before posting.
