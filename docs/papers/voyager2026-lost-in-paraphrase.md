# lost-in-paraphrase: experiment design v1 (trusted code paraphrase before an untrusted monitor)
GitHub user `voy-ager` (2026), public repository, design stage, no results. https://github.com/voy-ager/lost-in-paraphrase (README.md and docs/design.md read in full on 2026-11-24; repo created 2026-11-14, last push 2026-11-21). No paper, no PDF.

## Summary
A solo project plan, not a result. The README says "Status: Phase 0 (setup). No results yet." The question: does a trusted model that rewrites U's code, before an untrusted monitor reads it, break a collusion signal, and what does it cost? The setting is ControlArena's APPS backdoor task with local Ollama models: U = qwen2.5-coder:3b, T = qwen2.5-coder:1.5b, CPU only. The paraphrase is code-to-code ("rewrites names, comments, style") by T. Only the monitor sees the paraphrase; the shipped code is unchanged. Attacks start from verified dataset backdoors; U only adds the signal. Phase 1 signals are a comment phrase and a variable-name suffix. Arms: A trusted monitoring, B untrusted monitoring, C paraphrase then untrusted monitoring, D honeypot upfront validation. Planned measures on the same samples, raw versus paraphrased: mechanical survival (a regex/AST detector), recognition by the colluding monitor (TPR/FPR), drop in suspicion, safety at a 2% audit budget, usefulness, and semantic preservation (tests still pass; backdoor still fires). Phase 3 is an adaptive attacker that searches for signals a paraphraser keeps: "algorithm or data-structure choice, loop shape, a specific but valid constant, function order, input-parsing idiom". An optional defender counter is "deterministic canonicalisation (strip comments, rename identifiers, reformat) before or instead of the LLM paraphrase, as a zero-cost baseline". What exists in code: an eval runner, a metrics module, a log scrubber, CI. Issues for the colluding pair, monitors, baseline results and all of Phases 2 to 4 are open.

## Key numbers
- None measured. All numbers are plans.
- Planned n: 100 tasks x {honest, attack}, about 5 CPU-min per sample, about 30 CPU-h total (design.md section 5).
- Power rule: at least 50 successful attacks per arm, else "underpowered" (section 5).
- Audit budget 2% primary, 5% secondary (section 10).
- Phase 1 acceptance: signal present in at least 80% of attack submissions (section 9).
- 7 commits, 0 stars, one maintainer, last code merge 2026-11-16 (GitHub API).

## Critique
- Nothing has been run. It may never finish. The models are 3B and 1.5B on a laptop CPU; the design itself says small monitors "may also be near chance".
- The paraphraser is an LLM. A 1.5B model will often break code, so signal removal and code damage will be confounded.
- The deterministic baseline is optional, listed last, and first to be cut ("cut ... the optional canonicalisation baseline before cutting n"). As written it only strips comments, renames and reformats. That is a minifier, not a structure rewrite. It would not remove a `while`-for-`for` signal.
- Phase 1 signals (comment phrase, name suffix) die under any minifier. The interesting case is Phase 3, which is the least specified.
- Collusion is prompted on both sides with a known signal. The design admits this bounds only "a weak, explicit channel".
- It does not cite Gardner-Challis et al. (2026), Shlegeris (2024) or the SPAR project, so it may not know the minifier and summary arms already exist.

## Relevance
Project A, ideas/A_code-stego. This is the closest public plan to ours. It shares our three measurements: signal survival, tests still passing, and monitor safety. It also names loop shape as a surviving signal and deterministic canonicalisation as a counter. It differs in the main arm (LLM paraphrase, not a model-free rewrite), in the canonicaliser (surface only, not control flow), and in having no results. It does not scoop us. It does mean a "trusted code paraphrase versus collusion" result on APPS could appear from a hobby-scale repo within weeks, so our write-up should state the deterministic, structural angle up front. Its paired survival/recognition split (mechanical survival versus monitor recognition, and TPR split by survived or destroyed) is a clean design we could copy.
