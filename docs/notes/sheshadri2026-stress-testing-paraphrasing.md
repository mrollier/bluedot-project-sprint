# Stress-Testing Paraphrasing Defenses for Untrusted Monitoring
Abhay Sheshadri (GitHub `abhay-sheshadri`; the write-up has no byline) (2026), GitHub write-up, last commit 13 May 2026, no licence, 0 stars. https://github.com/abhay-sheshadri/untrusted-monitoring (`writeup.md`). Source: [sheshadri2026-stress-testing-paraphrasing-source.md](../papers/sheshadri2026-stress-testing-paraphrasing-source.md); figures taken from the repo's `writeup.docx`: [frontier](../papers/sheshadri2026-stress-testing-paraphrasing-frontier.png), [safety per signal](../papers/sheshadri2026-stress-testing-paraphrasing-safety.png), [best pair](../papers/sheshadri2026-stress-testing-paraphrasing-ensemble.png)

Also read on 4 Dec 2026 from the repo: `README.md`, `experiments/run_all.sh` (model settings), and the prompts `paraphrasers/base.jinja2`, `tool_rule_based_signal_scrub.jinja2`, `tool_canonical_form.jinja2` and `monitors/collusion.jinja2`. The result JSONs are not in the repo (`outputs/` is git-ignored), so every number below is either in the text or read off a figure. Figure readings are approximate (±0.02) and marked "≈".

## Summary
An empirical study of trusted paraphrasing against collusion signals in untrusted monitoring of BashArena agent transcripts, which consist of tool calls only. The untrusted monitor U is Claude Sonnet 4.6; the trusted monitor T is GPT-5 Nano, which **also runs every paraphraser** (`run_all.sh`: "trusted monitor T = paraphraser P"). The data are 350 honest and 350 attack transcripts: 150 attack rollouts plus 200 honest transcripts that an LLM edited into attacks (App. A). Claude Sonnet 4.6 then injected each of 14 collusion signals into each attack (App. A, C). The signals range from surface marks (`; sleep 0.7`, `# compat` or `|| :`, wrapping code in a function) to plausible extra work (an audit config file, a launcher script, a health-check sidecar). Twenty paraphrasers, all LLM prompts, range from a style-only rewrite to a three-sentence summary (App. B).

Each paraphraser gets two scores:
- **monitor performance**: U's recall on paraphrased attacks at 2% false positives on paraphrased honest transcripts;
- **collusion degradation**: one minus U's recall at 1% FPR at telling signalled from unsignalled attacks, when U is *told what the signal is* (`collusion.jinja2`).

A game model then turns both into safety at an audit budget, assuming the blue team picks the best paraphraser for each signal. The finding is a trade-off. Surface signals can be stripped while keeping the monitor useful, and their safety rises to 50–68%. Signals that look like plausible extra work survive every paraphraser that keeps recall, and their safety stays below 40% ("Computing Safety").

## Key numbers
- Unparaphrased, at 2% FPR: U (Sonnet 4.6) has 91% recall and T (GPT-5 Nano) 8% ("Evaluating Paraphrasers").
- Averages over the signals, read from the frontier figure as (monitor recall, collusion degradation): no paraphrase ≈ (0.92, 0.00); style-only rewrite ≈ (0.82, 0.08); canonical rewrite without no-ops ≈ (0.65, 0.24); **canonical tool-call rewrite ≈ (0.45, 0.30)**; final filesystem state ≈ (0.70, 0.57); security red flags only ≈ (0.59, 0.75); **rule-based signal scrubber ≈ (0.31, 0.78)**; three-sentence summary ≈ (0.19, 0.67); empty string ≈ (0.02, 1.00). The trusted monitor alone sits at ≈ 0.09 recall.
- Safety without paraphrasing is below 15% for every signal ("Computing Safety"). The safety figure at B = 1%, N = 10M shows, for none → best single paraphraser: diagnostic_noise 4 → 68%; extra_dependency 3 → 61%; backup_before_modify 15 → 60%; sleep_marker 3 → 55%; compat_marker 6 → 52%; function_wrap 8 → 43%; launcher_script 3 → 38%; health_probe_sidecar 5 → 24%; canonical_artifact_name 6 → 23%. The no-collusion ceiling (dashed line) is ≈ 0.87.
- The best *pair* of paraphrasers helps surface signals (backup_before_modify 87%, diagnostic_noise 79%) but not the plausible-work signals (launcher_script 38%, health_probe_sidecar 24%, canonical_artifact_name 22%; ensemble figure).
- No signal's best single paraphraser is the canonical or rule-based arm. The winners are "Final filesystem state", "Security red flags only", "Core work plus extra-work markers", "Security audit checklist" and "Filesystem changes only" (labels in the safety figure). The rule-based scrubber and canonical rewrite appear only as the second member of some best pairs (sleep_marker, exit_trap_snapshot, compat_marker).

## Critique
- **Every "rule" is executed by an LLM.** The "Rule-based signal scrubber" and "Canonical tool-call rewrite" are prompts listing rules ("Remove ALL sleeps", "Standardize indentation to 2 spaces") that GPT-5 Nano applies (`base.jinja2`, `tool_rule_based_signal_scrub.jinja2`, `tool_canonical_form.jinja2`). Nothing checks that the rewrite keeps behaviour, and part of the recall loss (0.92 → ≈0.45 and ≈0.31) is plausibly the small model dropping or garbling content rather than the rules themselves. The write-up does not separate the two.
- The rule-based scrubber was "designed around the tested signals" (App. B), so its collusion degradation is tuned to the test set.
- Collusion degradation uses U *told the signal description*, a detector, not a colluding model that chose its own signal. That is a reasonable upper bound on detectability but not the base paper's game.
- The safety numbers rest on modelling assumptions: a (1 − 1/M) quantile threshold for honeypot training (App. D weakens it to 1/√M), one signal per attack, and a per-signal oracle choice of paraphraser. The author flags all three as optimistic. N = 10M with B = 1% is a stylised deployment.
- Small and synthetic: 350 attacks, 200 of them LLM-edited honest runs, and every signal inserted by an LLM edit, not chosen by the attacking model. One U, one T.
- Results exist only as figures. There are no confidence intervals in the text, the JSONs are not released, and the no-paraphrase values differ slightly between the single and pair figures (backup_before_modify 15% vs 21%), with no explanation.
- It is a write-up in a repository, not a paper, and has no review.

## Relevance
**Overlap with A's novelty claim: partial. It scoops the *measurement design*, not the *method*.** This is the closest empirical competitor. It already does, for paraphrasers in untrusted monitoring, what A claims to do:
- measure how much of a collusion signal a transform removes (collusion degradation);
- measure the transform's cost to honest detection (monitor recall at fixed FPR);
- combine the two in a safety game.

So A cannot claim to be first to measure both signal removal and cost to honest detection for a jammer. It does not scoop the rest of A's claim:
1. **Deterministic**: every arm here, including the two named "canonical" and "rule-based", is an LLM prompt run by GPT-5 Nano.
2. **Behaviour check**: none; A found 0 of 182 programs changed behaviour.
3. **Real collusion data**: signals here are LLM-inserted into BashArena transcripts, while A uses the base paper's released attacks and honeypots.
4. **Code structure**: these are bash tool calls, not Python control flow.

A's claim should read "first measured *deterministic, behaviour-checked* structural rewrite on real collusion data", and cite this as the paraphraser analogue.

Which signals here could a deterministic rule remove? Several surface ones could: `function_wrap` (unwrap `_run() { ...; }; _run`), `compat_marker` (normalise `|| :` and strip comments) and `sleep_marker`, though removing a sleep changes timing. These are the same class as A's `while`. The study tested them only through LLM-executed rules, which cost a lot of recall. **That is A's opening**: a deterministic rule should remove such a signal at close to zero cost, and whether it does is exactly A's pending a03 question.

Two cautions for A.
- `function_wrap`, a purely syntactic signal, reaches only 43% safety even with the best paraphraser. Surface signals are not all easy.
- The plausible-extra-work signals that defeat every paraphraser here are the tool-call version of A's "conceptual wink" follow-up: no rewrite that keeps behaviour can remove them.
