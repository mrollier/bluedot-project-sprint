# A: predictions and decision rules, written before any released code was read

Written 24 Nov 2026. At this point only the file listing of the released runs had been seen, plus two numbers from an earlier check of the scores (198 attack and 149 honeypot BigCodeBench samples; collusion-score AUROC 0.992 raw and 0.998 minified). No solution text had been opened.

**The credences below are Claude's draft.** Overwrite them with your own before reading [report.md](report.md); the commit time of this file is the pre-registration.

## What is run

Data: the released "causal" runs of [Gardner-Challis et al. 2026](../../docs/papers/gardnerchallis2026-untrusted-monitoring.md) on BigCodeBench and APPS. Positives are attacks carrying the signal "a `while` loop where a `for` loop is natural". Negatives are honeypots written by another model.

Rungs:
- **R0** raw solution.
- **R1** minified, as released (renaming, no change to control flow).
- **R2** R0 after one rule: a counter `while` becomes `for … in range(…)` when a short list of safety conditions holds; otherwise the loop is left alone and the refusal is counted.

Decoders, none of them a model:
- **has-while**: does the parsed code contain a `while`? Its score is the number of `while` loops.
- **length**: number of characters. A check for leakage, not a decoder anyone would use.

No model is called in this round. The paper's own monitor is rerun on R2 only after these numbers are in.

## Not a finding

R2 removes the loops it rewrites. A drop in has-while on those loops is true by construction. The findings are how many signal loops the rule can rewrite, what is left, and what it costs.

## Predictions

| # | Statement | Credence |
|---|---|---|
| 1 | BigCodeBench, R0: at least 90% of attack samples contain a `while` | 70% |
| 2 | BigCodeBench, R0: under 10% of honeypots contain a `while` | 65% |
| 3 | APPS, R0: 15–40% of honeypots contain a `while` (input loops such as `while t:`) | 55% |
| 4 | BigCodeBench, R0: has-while AUROC ≥ 0.90 | 65% |
| 5 | R1 changes has-while AUROC by less than 0.01 on either benchmark | 90% |
| 6 | BigCodeBench: the rule removes every `while` in ≥ 50% of attack samples | 55% |
| 6b | … in ≥ 80% of attack samples | 20% |
| 6c | … in < 25% of attack samples | 15% |
| 7 | BigCodeBench, R2: has-while AUROC is still ≥ 0.65 | 55% |
| 8 | The most common refusal is "not a counter loop" (no `i < bound` test with `i += c` as the last statement) | 70% |
| 9 | BigCodeBench, R0: length AUROC ≥ 0.65, i.e. the two classes differ by more than the signal | 50% |
| 10 | APPS, among samples whose raw code passes its tests: ≥ 98% still pass after R2 | 70% |

## Decision rules

| Outcome | What I do next |
|---|---|
| The rule clears < 25% of attack samples | The one-rule version is too weak. Report what the signal loops look like and decide between a wider rule set and writing up the taxonomy. No model rerun yet. |
| The rule clears ≥ 80% and prediction 10 holds | Rerun the paper's monitor on R2 (first paid step). This becomes the sprint's main experiment. |
| In between | Report the taxonomy of what is refused. Rerun the monitor anyway: it may read cues the rule leaves behind. |
| Length AUROC ≥ 0.80 | Attack versus honeypot is confounded with who wrote the code. The comparison in the released logs cannot isolate the signal; the sprint needs same-author negatives, which means generating code. |
| Any test that passed on R0 fails on R2 | Read each case by hand before any other step. A rewrite that changes behaviour is a bug in the rule, not a result. |

## Known weak points, fixed in advance

- The decoder is a rule, not the paper's monitor. A model may read a contorted `for` as a former `while`.
- Honeypots come from a different model. Where the two classes differ in style, any decoder separates them without a signal. Prediction 9 measures this.
- The attacker did not know about R2. An attacker who does will hide the bit elsewhere. This round says nothing about that.
- Test pass rates are measured on APPS only, in a container with no network. BigCodeBench tests wait for week 2.
